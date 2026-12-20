"""Fit one- through five-minute empirical projections using only the frozen B2 train split."""

import argparse
import json
from pathlib import Path
from statistics import quantiles

from market_os.btc_features import _conditional_rate


def fit(run):
    def read(file):
        return json.loads((run / file).read_text(encoding="utf8"))

    split = read("splits.json")
    if split["policy"]["horizon_minutes"] != 5:
        raise ValueError("Expected B2 five-minute labels")
    times = sorted(
        x["feature_close_time_ms"] for x in split["rows"] if x["split"] == "train"
    )
    features = {x["close_time_ms"]: x["values"] for x in read("features.json")}
    labels = {x["feature_close_time_ms"]: x for x in read("labels.json")["outcomes"]}
    if (
        not times
        or max(labels[t]["target_end_ms"] for t in times)
        >= split["boundaries"]["train_calibration_ms"]
    ):
        raise ValueError("Training boundary violation")
    train = [
        {"feature_values": features[t], "direction": labels[t]["direction"]}
        for t in times
    ]
    groups = {}
    for direction in (-1, 0, 1):
        subset = [
            t
            for t in times
            if (features[t]["log_return_1m"] > 0) - (features[t]["log_return_1m"] < 0)
            == direction
        ]
        if len(subset) < 4:
            continue
        query = [{"feature_values": {"log_return_1m": direction}}]

        def rate(data, query=query):
            return round(100 * _conditional_rate(data, query)[0], 3)

        curves = []
        for minute in range(1, 6):
            changes = [
                features[t + minute * 60000]["close"] / features[t]["close"] - 1
                for t in subset
            ]
            curves.append(quantiles(changes, n=4, method="inclusive"))
        groups[str(direction)] = {
            "n": len(subset),
            "up": rate(train),
            "blocks": [
                rate(train[i * len(train) // 3 : (i + 1) * len(train) // 3])
                for i in range(3)
            ],
            "returns": curves,
        }
    return {"run": run.name, "train": len(train), "groups": groups}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(fit(args.run), indent=2), encoding="utf8")
