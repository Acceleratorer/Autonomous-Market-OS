"""E2: can volatility-scaled residual quantiles repair interval coverage?"""
import numpy as np
from common import Boot, b3, candles, folds, save, split

RECENT = 10_080  # one week of one-minute residuals
LEVELS = {"50": (0.25, 0.75), "80": (0.10, 0.90)}
METHODS = ("static", "recent", "scaled")


def pinball(y, q, tau):
    d = y - q
    return np.maximum(tau * d, (tau - 1) * d)


result = {}
bars = candles()
for h in (5, 15, 60):
    keep = {(m, l): [] for m in METHODS for l in LEVELS}
    fold_all = []
    for i, x, c, ts in folds(bars):
        center, scale, avg, coef, base, _, n, _ = b3.fit_window(x, c, h)
        ids = split(c, ts, n, h)
        z = np.clip((x - center) / scale, -5, 5) - avg
        move = z @ coef[:, 1] + base[1]
        res = c[h:n + h] / c[:n] - 1 - move[:n]
        sig = np.maximum(x[:, 7], 1e-5) * np.sqrt(h)  # trailing 30-minute volatility
        y = c[ids + h] / c[ids] - 1
        fold_all.append(np.full(len(ids), i))
        for level, taus in LEVELS.items():
            q = {"static": np.quantile(res, taus)[:, None],
                 "recent": np.quantile(res[-RECENT:], taus)[:, None],
                 "scaled": np.quantile(res / sig[:n], taus)[:, None] * sig[ids]}
            for m in METHODS:
                lo, hi = move[ids] + q[m][0], move[ids] + q[m][1]
                keep[m, level].append(np.stack([
                    (y >= lo) & (y <= hi), (hi - lo) * 1e4,
                    (pinball(y, lo, taus[0]) + pinball(y, hi, taus[1])) * 1e4 / 2]))
    fold = np.concatenate(fold_all)
    boot = Boot(np.arange(len(fold)))
    out = {}
    for level in LEVELS:
        base_loss = np.concatenate([k[2] for k in keep["static", level]])
        for m in METHODS:
            cov, width, loss = np.concatenate(keep[m, level], axis=1)
            per = [float(cov[fold == i].mean()) for i in range(15)]
            out[f"{m}{level}"] = dict(
                coverage=boot.mean(cov), folds=per, width=float(width.mean()),
                loss=float(loss.mean()), loss_vs_static=boot.mean(loss - base_loss),
                mean_abs_gap=float(np.mean(np.abs(np.array(per) - int(level) / 100))))
            print(f"h={h:2d} {m:6s} {level}% cov={cov.mean():.3f} folds=[{min(per):.3f},{max(per):.3f}] "
                  f"width={width.mean():.2f} loss={loss.mean():.4f}")
    result[str(h)] = out
save("intervals", result)
