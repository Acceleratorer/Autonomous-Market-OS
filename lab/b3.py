"""B3. Train only on BTCUSDT 1m candles strictly before the afternoon session.

Two ridge regressions estimate P(up) via bounded linear probability and expected
return. Q25/Q75 add empirical training residuals, not confidence intervals.
Input features are trailing only. Session outcomes are never used for fitting.
"""

from datetime import datetime
from functools import lru_cache
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
START = int(datetime.fromisoformat("2026-12-21T13:30:00+07:00").timestamp()) * 1000
MIN = 60_000
WARM = 120
VALID = 10_000


def check(bars):
    if bars.ndim != 2 or bars.shape[1] != 6 or len(bars) <= WARM:
        raise ValueError("Need at least 121 closed 1m OHLCV candles")
    if (
        not np.isfinite(bars).all()
        or np.any(bars[:, 0] % MIN)
        or np.any(np.diff(bars[:, 0]) != MIN)
    ):
        raise ValueError("Invalid, missing or unordered 1m candles")
    _, op, hi, lo, close, vol = bars.T
    if (
        (lo <= 0).any()
        or (vol < 0).any()
        or (lo > np.minimum(op, close)).any()
        or (hi < np.maximum(op, close)).any()
    ):
        raise ValueError("Invalid OHLCV data")


def mean(a, n):
    return np.convolve(a, np.full(n, 1 / n), mode="full")[: len(a)]


def features(bars):
    """Discard WARM rows to eliminate partial windows at the left edge."""
    close, vol = bars[:, 4], bars[:, 5]
    log = np.log(close)
    mom = [log - np.pad(log[:-n], (n, 0), mode="edge") for n in (1, 5, 15)]
    r = mom[0]
    sma = [close / mean(close, n) - 1 for n in (5, 20)]
    # Normalized, finite EMA12 weights for identical offline and live windows.
    w = (1 - 2 / 13) ** np.arange(60)
    ema = close / np.convolve(close, w / w.sum(), mode="full")[: len(close)] - 1
    rsi = mean(np.maximum(r, 0), 14) / np.maximum(mean(np.abs(r), 14), 1e-12)

    def sigma(n):
        return np.sqrt(np.maximum(0, mean(r * r, n) - mean(r, n) ** 2))

    short, long = sigma(30), sigma(120)
    regime = short / np.maximum(long, 1e-8)
    activity = np.log1p(vol / np.maximum(mean(vol, 30), 1e-8))
    return np.column_stack(
        [
            *mom,
            *sma,
            ema,
            rsi,
            short,
            long,
            regime,
            activity,
            mom[1] * regime,
            mom[0] * activity,
        ]
    )[WARM:]


def net(entry, exit_price, side):
    """100 USDT notional, 10 bp fee and 1 bp adverse slippage per fill."""
    buy = entry * (1 + side * 0.0001)
    sell = exit_price * (1 - side * 0.0001)
    return 100 / buy * (side * (sell - buy) - 0.001 * (buy + sell))


def decision(up_pct, target, price):
    side = 1 if up_pct >= 50 else -1
    gain = net(price, target, side)
    return (("LONG" if side == 1 else "SHORT") if gain > 0 else "WAIT"), gain


@lru_cache(maxsize=1)
def history():
    bars = np.loadtxt(HERE / "bars.csv", delimiter=",", skiprows=1)
    check(bars)
    bars = bars[bars[:, 0] + MIN < START]
    # Exclude the 210-minute evaluation session and the candle closing at its start.
    if len(bars) != 160_000 - 210 - 1 or bars[-1, 0] + 2 * MIN != START:
        raise ValueError("Incomplete B3 training history")
    return features(bars), bars[WARM:, 4]


@lru_cache(maxsize=60)
def fit(h):
    return fit_window(*history(), h)


def fit_window(x, c, h):
    """Fit using one chronological window and score its held-out tail."""
    changes = c[h:] / c[:-h] - 1
    y = np.column_stack([changes > 0, changes])
    n = len(y) - VALID - h
    if n <= 100_000:
        raise ValueError("Need >100k training windows after validation and purge")
    center, scale = x[:n].mean(0), np.maximum(x[:n].std(0), 1e-10)
    z = np.clip((x[:-h] - center) / scale, -5, 5)
    avg = z[:n].mean(0)
    z -= avg
    base = y[:n].mean(0)
    train = z[:n]
    coef = np.linalg.solve(
        train.T @ train + n * 0.05 * np.eye(train.shape[1]), train.T @ (y[:n] - base)
    )
    predictions = z @ coef + base
    residual = changes[:n] - predictions[:n, 1]
    quartiles = np.quantile(residual, [0.25, 0.75])
    brier = np.mean((np.clip(predictions[-VALID:, 0], 0, 1) - y[-VALID:, 0]) ** 2)
    return center, scale, avg, coef, base, quartiles, n, float(brier)


def forecast(candles, minutes=5, price=None):
    if type(minutes) is not int or not 1 <= minutes <= 1440:
        raise ValueError("Horizon must be 1..1440 whole minutes")
    bars = np.asarray(candles, dtype=float)[-WARM - 1 :]
    check(bars)
    if bars[-1, 0] + MIN < START:
        raise ValueError("Forecast would precede frozen model cutoff")
    close = float(bars[-1, 4])
    price = close if price is None else float(price)
    if not np.isfinite(price) or price <= 0:
        raise ValueError("Invalid quote")
    center, scale, avg, coef, base, q, n, brier = fit(minutes)
    z = np.clip((features(bars)[-1] - center) / scale, -5, 5) - avg
    p, move = (z @ coef + base).tolist()
    up = min(100.0, max(0.0, p * 100))
    expected = close * (1 + move)
    action, gain = decision(up, expected, price)
    return {
        "minutes": minutes,
        "up_pct": up,
        "expected_pct": move * 100,
        "expected_price": expected,
        "q25": expected + close * float(q[0]),
        "q75": expected + close * float(q[1]),
        "action": action,
        "net": gain,
        "train_size": n,
        "validation_size": VALID,
        "brier": brier,
    }
