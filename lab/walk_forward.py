"""Rolling five-minute direction comparison before the afternoon demo session."""

import json
from datetime import datetime, timedelta, timezone

import numpy as np

from . import b3

STEP = 10_000
FOLDS = 15
H = 5
WINDOW = 160_000 - 211  # exclude the session and the minute closing at its start


def local(ms):
    return datetime.fromtimestamp(ms / 1000, timezone(timedelta(hours=7))).isoformat()


def evaluate_window(bars, fold):
    x = b3.features(bars)
    c = bars[b3.WARM :, 4]
    ts = bars[b3.WARM :, 0] + b3.MIN
    center, scale, avg, coef, base, _, n, br = b3.fit_window(x, c, H)
    ids = np.arange(n + H, len(c) - H)
    if len(ids) != STEP or ts[n - 1 + H] >= ts[ids[0]] or ts[ids[-1] + H] >= b3.START:
        raise ValueError("Invalid training or validation boundary")
    z = np.clip((x[ids] - center) / scale, -5, 5) - avg
    prob = np.clip((z @ coef + base)[:, 0], 0, 1)
    y = c[H:] > c[:-H]
    actual = y[ids]
    # Refit B2 on exactly the same rows. Fall back to the training rate for unseen signs.
    sign = np.sign(x[:, 0])
    p2 = np.full(len(ids), y[:n].mean())
    for direction in (-1, 0, 1):
        group = y[:n][sign[:n] == direction]
        if group.size:
            p2[sign[ids] == direction] = group.mean()
    return {
        "fold": fold,
        "train": n,
        "validation": len(ids),
        "first": local(ts[ids[0]]),
        "last": local(ts[ids[-1]]),
        "brier": float(br),
        "correct": int(np.sum((prob >= 0.5) == actual)),
        "positive": int(actual.sum()),
        "b2": int(np.sum((p2 >= 0.5) == actual)),
        "brier2": float(np.mean((p2 - actual) ** 2)),
    }


def evaluate(data):
    b3.check(data)
    if len(data) != 300_000 or data[-1, 0] + b3.MIN != b3.START + 210 * b3.MIN:
        raise ValueError("Expected the fixed 300,000 BTCUSDT candles")
    return [
        evaluate_window(data[i * STEP : i * STEP + WINDOW], i + 1) for i in range(FOLDS)
    ]


if __name__ == "__main__":
    data = np.vstack(
        [
            np.loadtxt(b3.HERE / f, delimiter=",", skiprows=1)
            for f in ("earlier.csv", "bars.csv")
        ]
    )
    print(json.dumps(evaluate(data), indent=2))
