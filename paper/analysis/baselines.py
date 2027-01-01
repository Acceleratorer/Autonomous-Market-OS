"""E3: stronger and simpler baselines at h=5, plus ridge-penalty sensitivity."""
import numpy as np
from common import Boot, b3, candles, folds, save, split

H = 5
LAMBDAS = (0.005, 0.05, 0.5, 5.0)


def logistic(z, y, l2=1.0, steps=25):
    """L2-regularised logistic regression by Newton iterations."""
    a = np.column_stack([np.ones(len(z)), z])
    w = np.zeros(a.shape[1])
    pen = np.full(a.shape[1], l2)
    pen[0] = 0.0
    for _ in range(steps):
        p = 1 / (1 + np.exp(-np.clip(a @ w, -30, 30)))
        g = a.T @ (p - y) + pen * w
        hess = (a * (p * (1 - p))[:, None]).T @ a + np.diag(pen)
        delta = np.linalg.solve(hess, g)
        w -= delta
        if np.abs(delta).max() < 1e-9:
            return w
    raise RuntimeError("logistic regression did not converge")


keep, truth = {}, []
for i, x, c, ts in folds(candles()):
    center, scale, avg, coef, base, _, n, _ = b3.fit_window(x, c, H)
    ids = split(c, ts, n, H)
    z = np.clip((x - center) / scale, -5, 5) - avg
    y = (c[H:] > c[:-H]).astype(float)
    truth.append(y[ids])
    probs = {}
    w = logistic(z[:n], y[:n])
    probs["logistic"] = 1 / (1 + np.exp(-(w[0] + z[ids] @ w[1:])))
    gram, rhs = z[:n].T @ z[:n], z[:n].T @ (y[:n] - y[:n].mean())
    for lam in LAMBDAS:
        v = np.linalg.solve(gram + n * lam * np.eye(z.shape[1]), rhs)
        probs[f"ridge {lam}"] = np.clip(z[ids] @ v + y[:n].mean(), 0, 1)
    for k, lag in (("reversal 1m", 1), ("reversal 5m", 5)):
        rule = c[ids] < c[ids - lag]
        # probability = training frequency of "up" conditional on the rule's state
        state = np.r_[np.zeros(lag, bool), c[lag:n] < c[:n - lag]]
        probs[k] = np.where(rule, y[:n][state].mean(), y[:n][~state].mean())
        probs[k + " (rule)"] = rule.astype(float)
    for k, v in probs.items():
        keep.setdefault(k, []).append(v)

y = np.concatenate(truth)
boot = Boot(np.arange(len(y)))
main = np.concatenate(keep["ridge 0.05"])
assert int(((main >= 0.5) == y).sum()) == 77_752, "does not reproduce the frozen B3 count"
hit_main = ((main >= 0.5) == y).astype(float)
out = {}
for k, v in keep.items():
    p = np.concatenate(v)
    hit = ((p > 0.5) if k.endswith("(rule)") else (p >= 0.5)) == y
    out[k] = dict(acc=float(hit.mean()), correct=int(hit.sum()),
                  b3_minus=boot.mean(hit_main - hit),
                  brier=None if k.endswith("(rule)") else float(np.mean((p - y) ** 2)),
                  agree=float(((p >= 0.5) == (main >= 0.5)).mean()))
    print(f"{k:20s} acc={out[k]['acc']:.4f} brier={out[k]['brier']} B3-this={out[k]['b3_minus']}")
save("baselines", out)
