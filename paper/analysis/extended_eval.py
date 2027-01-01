"""Phân tích bổ sung trên đúng dữ liệu và mã B3 của nhóm (chỉ đọc Evidence/B3).

Chạy: python extended_eval.py <thư mục Evidence/B3> <file json kết quả>
Tập kiểm định, cách chia cửa sổ và mô hình giữ nguyên như walk_forward.py.
"""
import json
import sys
from pathlib import Path

import numpy as np

ev, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
sys.path.insert(0, str(ev))
import b3  # noqa: E402
import walk_forward as wf  # noqa: E402

H, STEP, WINDOW, FOLDS = wf.H, wf.STEP, wf.WINDOW, wf.FOLDS
data = np.vstack([np.loadtxt(ev / f, delimiter=",", skiprows=1) for f in ("earlier.csv", "bars.csv")])
b3.check(data)

GROUPS = {
    "Động lượng (1, 5, 15 phút)": [0, 1, 2],
    "Độ lệch SMA5, SMA20, EMA12": [3, 4, 5],
    "RSI14": [6],
    "Biến động (30, 120, tỷ số)": [7, 8, 9],
    "Khối lượng tương đối": [10],
    "Hai biến tương tác": [11, 12],
}


def folds():
    for i in range(FOLDS):
        bars = data[i * STEP : i * STEP + WINDOW]
        yield i, b3.features(bars), bars[b3.WARM :, 4], bars[b3.WARM :, 0]


def predict(x, c, cols=None):
    if cols is not None:
        x = x[:, cols]
    center, scale, avg, coef, base, q, n, _ = b3.fit_window(x, c, H)
    ids = np.arange(n + H, len(c) - H)
    z = np.clip((x[ids] - center) / scale, -5, 5) - avg
    raw = z @ coef + base
    return ids, n, np.clip(raw[:, 0], 0, 1), raw[:, 1], q


acc = {k: [] for k in ("p3", "ret3", "p2", "y", "chg", "cover", "fold", "maj", "close", "ts")}
abl = {g: [[], []] for g in GROUPS}
only = {g: [[], []] for g in GROUPS}
b2_all_down = []
for i, x, c, ts in folds():
    ids, n, p, r, q = predict(x, c)
    chg = c[H:] / c[:-H] - 1
    y = chg > 0
    sign = np.sign(x[:, 0])
    p2 = np.full(len(ids), y[:n].mean())
    for d in (-1, 0, 1):
        g = y[:n][sign[:n] == d]
        if g.size:
            p2[sign[ids] == d] = g.mean()
    b2_all_down.append(bool((p2 < 0.5).all()))
    res = chg[ids] - r
    for k, v in dict(p3=p, ret3=r, p2=p2, y=y[ids], chg=chg[ids], cover=(res >= q[0]) & (res <= q[1]),
                     fold=np.full(len(ids), i), maj=np.full(len(ids), y[:n].mean() >= 0.5), close=c[ids], ts=ts[ids]).items():
        acc[k].append(v)
    for g, cols in GROUPS.items():
        keep = [j for j in range(x.shape[1]) if j not in cols]
        for store, use in ((abl, keep), (only, cols)):
            _, _, pa, _, _ = predict(x, c, use)
            store[g][0].append((pa >= 0.5) == y[ids])
            store[g][1].append((pa - y[ids]) ** 2)
A = {k: np.concatenate(v) for k, v in acc.items()}
y = A["y"].astype(bool)
N = len(y)
ok3, ok2, okd, okm = (A["p3"] >= 0.5) == y, (A["p2"] >= 0.5) == y, ~y, A["maj"] == y
br3, br2 = (A["p3"] - y) ** 2, (A["p2"] - y) ** 2
R = {"n": N, "acc_b3": ok3.mean(), "correct_b3": int(ok3.sum()), "acc_b2": ok2.mean(), "correct_b2": int(ok2.sum()),
     "acc_always_down": okd.mean(), "correct_always_down": int(okd.sum()), "acc_train_majority": okm.mean(),
     "brier_b3": br3.mean(), "brier_b2": br2.mean(), "ties": float((A["chg"] == 0).mean()),
     "b2_all_down_folds": int(sum(b2_all_down)), "b2_all_down": b2_all_down,
     "b3_long_share": float((A["p3"] >= 0.5).mean())}
R["folds"] = [{"fold": f + 1, "b3": float(ok3[A["fold"] == f].mean()), "b2": float(ok2[A["fold"] == f].mean()),
               "down": float(okd[A["fold"] == f].mean())} for f in range(FOLDS)]

# Bootstrap theo khối một ngày và một tuần để giữ phụ thuộc chuỗi thời gian.
rng = np.random.default_rng(311)
R["bootstrap"] = {}
for L, name in ((1440, "1 ngày"), (10000, "1 đợt")):
    m = N // L
    def blocks(v):
        return v[: m * L].reshape(m, L).mean(1)
    pick = rng.integers(0, m, (20000, m))
    d = {}
    for k, v in {"acc_b3": ok3, "acc_b2": ok2, "b3-b2": ok3.astype(float) - ok2, "b3-down": ok3.astype(float) - okd,
                 "b3-50": ok3 - 0.5, "brier b3-b2": br3 - br2, "brier b3-0.25": br3 - 0.25}.items():
        s = blocks(v.astype(float))[pick].mean(1)
        d[k] = [float(np.asarray(v, float).mean()), *map(float, np.quantile(s, [0.025, 0.975]))]
    R["bootstrap"][name] = {"blocks": m, **d}

R["every5"] = [{"offset": o, "n": len(y[o::5]), "b3": float(ok3[o::5].mean()), "b2": float(ok2[o::5].mean()),
                "down": float(okd[o::5].mean())} for o in range(5)]

# Hiệu chỉnh: 10 nhóm bằng nhau theo xác suất dự báo.
def rel(p):
    o = np.argsort(p, kind="stable")
    return [{"p": float(p[j].mean()), "f": float(y[j].mean()), "n": len(j)} for j in np.array_split(o, 10)]
R["reliability"] = rel(A["p3"])
R["ece"] = sum(b["n"] * abs(b["p"] - b["f"]) for b in R["reliability"]) / N
R["p3_quantiles"] = [float(v) for v in np.quantile(A["p3"], [0, 0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 1])]
R["coverage"] = {"all": float(A["cover"].mean()), "folds": [float(A["cover"][A["fold"] == f].mean()) for f in range(FOLDS)]}

# Chọn lọc theo độ tự tin |p - 0,5| và so biên với chi phí.
side = np.where(A["p3"] >= 0.5, 1, -1)
gross = side * A["chg"] * 1e4
R["selective"] = [{"q": q, "thr": float(t), "n": int(k.sum()), "acc": float(ok3[k].mean()), "gross_bp": float(gross[k].mean())}
                  for q in (0, 0.5, 0.8, 0.9, 0.95, 0.99) for t in [np.quantile(np.abs(A["p3"] - 0.5), q)]
                  for k in [np.abs(A["p3"] - 0.5) >= t]]
sel = slice(None, None, 5)  # lệnh không chồng lấn
def net(entry, ex, s):
    buy, sell = entry * (1 + s * 1e-4), ex * (1 - s * 1e-4)
    return 100 / buy * (s * (sell - buy) - 1e-3 * (buy + sell))
real = net(A["close"], A["close"] * (1 + A["chg"]), side)
proj = net(A["close"], A["close"] * (1 + A["ret3"]), side)
R["trading"] = {"n": len(y[sel]), "gross_bp_mean": float(gross[sel].mean()), "abs_move_bp_median": float(np.median(np.abs(A["chg"][sel])) * 1e4),
                "abs_move_bp_mean": float(np.abs(A["chg"][sel]).mean() * 1e4), "move_gt_22bp": float((np.abs(A["chg"][sel]) * 1e4 > 22).mean()),
                "forced_net_mean": float(real[sel].mean()), "forced_net_sum": float(real[sel].sum()), "forced_win": float((real[sel] > 0).mean()),
                "pred_abs_bp_max": float(np.abs(A["ret3"]).max() * 1e4), "pred_abs_bp_p99": float(np.quantile(np.abs(A["ret3"]), 0.99) * 1e4),
                "filter_trades_all": int((proj > 0).sum()), "filter_trades_5min": int((proj[sel] > 0).sum()),
                "filter_net_all": float(real[proj > 0].sum()), "filter_win_all": float((real[proj > 0] > 0).mean()) if (proj > 0).any() else None}

def boot_diff(v):
    m = N // 1440
    b = v[: m * 1440].reshape(m, 1440).mean(1)
    return [float(v.mean()), *map(float, np.quantile(b[rng.integers(0, m, (20000, m))].mean(1), [0.025, 0.975]))]
def table(store):
    o = {}
    for g, (a, b) in store.items():
        a, b = np.concatenate(a), np.concatenate(b)
        o[g] = {"acc": float(a.mean()), "brier": float(b.mean()), "d_acc": boot_diff(a.astype(float) - ok3), "d_brier": boot_diff(b - br3)}
    return o
R["ablation_drop"], R["ablation_only"] = table(abl), table(only)
out.write_text(json.dumps(R, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
