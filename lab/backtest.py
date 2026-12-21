"""Paired 5m retrospective comparison. No model selection on the session."""

import csv
import json
from datetime import datetime
from statistics import mean

import numpy as np

if __package__:
    from . import b3
else:
    import b3


def timestamp(s):
    stamp = datetime.fromisoformat(s)
    if stamp.tzinfo is None:
        raise ValueError("Session times must include a UTC offset")
    return int(stamp.timestamp() * 1000)


def evaluate():
    bars = np.loadtxt(b3.HERE / "bars.csv", skiprows=1, delimiter=",")
    b3.check(bars)
    session = json.loads((b3.HERE / "session.json").read_text(encoding="utf-8-sig"))
    return pair(bars, session)


def pair(bars, session):
    if len(session) != 42:
        raise ValueError("Expected 42 five-minute windows")
    rows = []
    for i, row in enumerate(session):
        t = b3.START + i * 5 * b3.MIN
        end = t + 5 * b3.MIN
        if not (timestamp(row["start"]) == t and timestamp(row["target"]) == end):
            raise ValueError("Unexpected window time")
        j = int(np.searchsorted(bars[:, 0], t))
        if j < 121 or j + 4 >= len(bars) or bars[j - 1, 0] + b3.MIN != t:
            raise ValueError("Missing history or target candle")
        if not (
            bars[j - 1, 4] == row["anchor"] and bars[j + 4, 4] == row["target_close"]
        ):
            raise ValueError("Candle mismatch")
        a = row["price"]
        if (
            not all(
                np.isfinite(v) and v > 0 for v in [a, row["exit"], row["quartiles"][1]]
            )
            or not 0 <= row["up_pct"] <= 100
        ):
            raise ValueError("Invalid quote or B2 forecast")
        if row["mode"] == "LIVE":
            if not (
                t <= timestamp(row["received"]) <= timestamp(row["recorded"]) < end
            ):
                raise ValueError("LIVE entry timestamp outside window")
            if not (timestamp(row["exit_received"]) >= end):
                raise ValueError("LIVE exit precedes target")
        else:
            if not (
                row["mode"] == "REPLAY"
                and a == row["anchor"]
                and row["exit"] == row["target_close"]
            ):
                raise ValueError("Expected REPLAY candle prices")
        prediction = b3.forecast(bars[j - 121 : j], price=a)
        for model, prob, target in [
            ("B2", row["up_pct"], row["quartiles"][1]),
            ("B3", prediction["up_pct"], prediction["expected_price"]),
        ]:
            side = 1 if prob >= 50 else -1
            action, projected = b3.decision(prob, target, a)
            actual = int(row["target_close"] > row["anchor"])
            result = round(b3.net(a, row["exit"], side), 4)
            rows.append(
                {
                    "mode": row["mode"],
                    "start": row["start"],
                    "model": model,
                    "anchor": row["anchor"],
                    "ticker": a,
                    "up_pct": prob,
                    "projected_price": target,
                    "forced": "LONG" if side == 1 else "SHORT",
                    "projected_net": projected,
                    "filtered": action,
                    "target_close": row["target_close"],
                    "exit_price": row["exit"],
                    "up": actual,
                    "correct": int((prob >= 50) == actual),
                    "brier": (prob / 100 - actual) ** 2,
                    "forced_net": result,
                    "filtered_net": 0 if action == "WAIT" else result,
                }
            )
    return rows


def summarize(rows):
    for mode, windows in [("LIVE", 34), ("REPLAY", 8)]:
        for model in ["B2", "B3"]:
            sample = [r for r in rows if r["mode"] == mode and r["model"] == model]
            if not (len(sample) == windows):
                raise ValueError("Unexpected LIVE or REPLAY count")
            for rule in ["forced", "filtered"]:
                deals = [r for r in sample if r[rule] != "WAIT"]
                wins = sum(r[rule + "_net"] > 0 for r in deals)
                yield {
                    "mode": mode,
                    "model": model,
                    "rule": rule,
                    "windows": windows,
                    "correct": sum(r["correct"] for r in sample),
                    "brier": round(mean(r["brier"] for r in sample), 6),
                    "longs": sum(r[rule] == "LONG" for r in deals),
                    "shorts": sum(r[rule] == "SHORT" for r in deals),
                    "wait": windows - len(deals),
                    "wins": wins,
                    "win_pct": round(wins * 100 / len(deals), 3) if deals else "N/A",
                    "net_usdt": round(sum(r[rule + "_net"] for r in deals), 4),
                }


def write(file, rows):
    with (b3.HERE / file).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    results = evaluate()
    write("comparison.csv", results)
    summary = list(summarize(results))
    write("summary.csv", summary)
    print((b3.HERE / "summary.csv").read_text(encoding="utf-8-sig"))
    for mode in ("LIVE", "REPLAY"):
        part = [r for r in results if r["mode"] == mode and r["model"] == "B3"]
        ps = [r["up_pct"] for r in part]
        print(mode, min(ps), max(ps), max(r["projected_net"] for r in part))
