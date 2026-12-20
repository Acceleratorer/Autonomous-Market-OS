"""Prepare an offline BTC replay from an existing B2 training split and closed minute candles."""

import argparse
import itertools
import json
import math
import statistics
from datetime import UTC, datetime
from pathlib import Path

from market_os.btc_features import _conditional_rate
from market_os.cli_live import calculate


def replay(rows, train):
    if len(rows) < 36 or any(b[0] - a[0] != 60000 for a, b in itertools.pairwise(rows)):
        raise ValueError("Need consecutive one-minute candles")
    prices = [float(row[4]) for row in rows]
    if not all(math.isfinite(p) and p > 0 for p in prices):
        raise ValueError("Invalid close")
    # Only the simulation below can see the five withheld candles.
    history = prices[:-5]
    returns = [math.log(b / a) for a, b in itertools.pairwise(history)]
    feature = {"feature_values": {"log_return_1m": returns[-1]}}
    if len(train) < 300:
        raise ValueError("Insufficient B2 training history")

    def rate(data):
        return _conditional_rate(data, [feature])[0]

    def sign_of(value):
        return (value > 0) - (value < 0)

    matched = [
        r["forward_return"]
        for r in train
        if sign_of(r["feature_values"]["log_return_1m"]) == sign_of(returns[-1])
    ]
    if not matched:
        raise ValueError("No historical analogues")
    blocks = [
        rate(train[i * len(train) // 3 : (i + 1) * len(train) // 3]) for i in range(3)
    ]
    price = history[-1]
    stats = {
        "as_of": datetime.fromtimestamp((rows[-6][0] + 60000) / 1000, UTC).isoformat(),
        "train_size": len(train),
        "close": price,
        "matched": len(matched),
        "median_close": round(price * (1 + statistics.median(matched)), 2),
        "up_pct": round(100 * rate(train), 2),
        "blocks_pct": [round(100 * x, 2) for x in blocks],
        "sma5": round(statistics.mean(history[-5:]), 2),
        "sma20": round(statistics.mean(history[-20:]), 2),
        "vol30_pct": round(100 * statistics.pstdev(returns[-30:]), 4),
    }
    # Constant 100 USDT notional, 10 bp per fill and 1 bp adverse execution each way.
    trades = {}
    for side in ("long", "short"):
        trades[side] = {
            "exit_close": prices[-1],
            **calculate({"price": price, "side": side}, prices[-1]),
        }
    return {"stats": stats, "paper": trades}


def prepare(run, candles):
    def read(name):
        return json.loads((run / name).read_text(encoding="utf8"))

    split = read("splits.json")
    if split["policy"]["horizon_minutes"] != 5:
        raise ValueError("Expected five-minute labels")
    times = [x["feature_close_time_ms"] for x in split["rows"] if x["split"] == "train"]
    features = {x["close_time_ms"]: x["values"] for x in read("features.json")}
    labels = {x["feature_close_time_ms"]: x for x in read("labels.json")["outcomes"]}
    bars = json.loads(candles.read_text(encoding="utf8"))
    if max(labels[t]["target_end_ms"] for t in times) >= bars[0][0]:
        raise ValueError("Training and replay overlap")
    train = [
        {
            "feature_values": features[t],
            "direction": labels[t]["direction"],
            "forward_return": features[labels[t]["target_end_ms"]]["close"]
            / features[t]["close"]
            - 1,
        }
        for t in sorted(times)
    ]
    if len(bars) < 36 or len(bars) > 1440:
        raise ValueError("Provide 36 to 1440 minute bars for one replay")
    frames = {}
    for end in range(36, len(bars) + 1):
        frame = replay(bars[end - 36 : end], train)
        frames[frame["stats"]["as_of"][11:16]] = frame
    return {"source": [run.name, candles.name], "frames": frames}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("candles", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = prepare(args.run, args.candles)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf8")
