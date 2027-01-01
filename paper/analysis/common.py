"""Shared walk-forward protocol: identical folds and features as lab/b3.py.

Set B3_DATA to the directory holding b3.py, earlier.csv and bars.csv.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

DATA = Path(os.environ.get("B3_DATA", "data")).resolve()
sys.path.insert(0, str(DATA))
import b3  # noqa: E402  (frozen model code of the system under study)

STEP, FOLDS, WINDOW = 10_000, 15, 160_000 - 211
OUT = Path(__file__).resolve().parents[1] / "results"


def candles():
    bars = np.vstack([np.loadtxt(DATA / f, delimiter=",", skiprows=1)
                      for f in ("earlier.csv", "bars.csv")])
    b3.check(bars)
    assert len(bars) == 300_000
    return bars


def folds(bars):
    """Yield (fold, x, close, close_time) for the 15 rolling windows."""
    for i in range(FOLDS):
        w = bars[i * STEP: i * STEP + WINDOW]
        yield i, b3.features(w), w[b3.WARM:, 4], w[b3.WARM:, 0] + b3.MIN


def split(c, ts, n, h):
    """Evaluation indices for horizon h, with the leakage boundary asserted."""
    ids = np.arange(n + h, len(c) - h)
    assert len(ids) == STEP and ts[n - 1 + h] < ts[ids[0]]
    return ids


class Boot:
    """Paired block bootstrap over consecutive blocks of `length` evaluation minutes.

    `pos` is each row's position in the 150,000 pooled evaluation minutes. A trailing
    partial block is left out of the resampling (the point estimate keeps it).
    """

    def __init__(self, pos, length=1440, total=FOLDS * STEP, reps=20_000, seed=311):
        k = total // length
        block = np.asarray(pos) // length
        self.keep = block < k
        self.inv = block[self.keep]
        size = np.bincount(self.inv, minlength=k).astype(float)
        self.pick = np.random.default_rng(seed).integers(0, k, (reps, k))
        self.den = size[self.pick].sum(1)
        self.k = k

    def mean(self, v):
        v = np.asarray(v, float)
        s = np.bincount(self.inv, weights=v[self.keep], minlength=self.k)
        lo, hi = np.quantile(s[self.pick].sum(1) / self.den, [0.025, 0.975])
        return [float(v.mean()), float(lo), float(hi)]


def save(name, obj):
    OUT.mkdir(exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(obj, indent=1), encoding="utf-8")
