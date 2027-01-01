"""E1: does any forecast horizon produce a gross edge that clears costs?"""
import numpy as np
from common import Boot, STEP, b3, candles, folds, save, split

H = [1, 5, 15, 30, 60, 240]
COST = 22.0  # round trip, basis points (10 bp fee + 1 bp slippage per fill)

parts = {h: [] for h in H}
for i, x, c, ts in folds(candles()):
    for h in H:
        center, scale, avg, coef, base, _, n, _ = b3.fit_window(x, c, h)
        ids = split(c, ts, n, h)
        pred = (np.clip((x[ids] - center) / scale, -5, 5) - avg) @ coef + base
        p, move = np.clip(pred[:, 0], 0, 1), pred[:, 1]
        ret = c[ids + h] / c[ids] - 1
        side = np.where(p >= 0.5, 1.0, -1.0)
        # same cost filter as the live system, entry at the last close
        entry, target = c[ids], c[ids] * (1 + move)
        expect = b3.net(entry, target, side)
        parts[h].append(dict(
            p=p, ret=ret, side=side, move=move, expect=expect,
            net=b3.net(entry, c[ids + h], side),
            majority=np.where(base[0] >= 0.5, 1.0, -1.0) * np.ones(STEP),
            reversal=np.where(c[ids] < c[ids - h], 1.0, -1.0),
            pos=i * STEP + np.arange(STEP),
            step=(np.arange(STEP) % h) == 0))

out = []
for h in H:
    a = {k: np.concatenate([f[k] for f in parts[h]]) for k in parts[h][0]}
    up = a["ret"] > 0
    hit = (a["side"] > 0) == up
    gross = a["side"] * a["ret"] * 1e4
    short = -a["ret"] * 1e4
    conf = np.abs(a["p"] - 0.5)
    top = conf >= np.quantile(conf, 0.99)
    taken = a["expect"] > 0
    day, week = Boot(a["pos"]), Boot(a["pos"], STEP)
    row = dict(
        h=h, n=len(up), non_overlap=int(a["step"].sum()),
        acc=day.mean(hit), acc_down=float((~up).mean()),
        acc_majority=float(((a["majority"] > 0) == up).mean()),
        acc_reversal=float(((a["reversal"] > 0) == up).mean()),
        acc_minus_down=day.mean(hit.astype(float) - (~up)),
        long_share=float((a["side"] > 0).mean()),
        gross=day.mean(gross), gross_week=week.mean(gross),
        gross_short=float(short.mean()), gross_excess=day.mean(gross - short),
        gross_excess_week=week.mean(gross - short),
        gross_reversal=float((a["reversal"] * a["ret"] * 1e4).mean()),
        gross_top1=float(gross[top].mean()), n_top1=int(top.sum()),
        top1_short=float(short[top].mean()),
        top1_excess=Boot(a["pos"][top]).mean((gross - short)[top]),
        abs_move=float(np.abs(a["ret"]).mean() * 1e4),
        over_cost=float((np.abs(a["ret"]) * 1e4 > COST).mean()),
        pred_max=float(np.abs(a["move"]).max() * 1e4),
        trades=int(taken.sum()),
        trades_non_overlap=int((taken & a["step"]).sum()),
        trade_net_usdt=float(a["net"][taken].mean()) if taken.any() else None,
        trade_win=float((a["net"][taken] > 0).mean()) if taken.any() else None,
        forced_net_usdt=float(a["net"][a["step"]].mean()),
    )
    out.append(row)
    print(f"h={h:3d} acc={row['acc'][0]:.4f} down={row['acc_down']:.4f} gross={row['gross'][0]:.3f}bp "
          f"excess={row['gross_excess'][0]:.3f} top1={row['gross_top1']:.2f} trades={row['trades']}")
save("horizons", out)
