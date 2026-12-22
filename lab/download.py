"""Explicitly fetch the fixed public BTCUSDT training window. No credentials."""

import argparse
import csv
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import sleep
from urllib.request import urlopen

import numpy as np

from .b3 import HERE, MIN, START, check

COUNT = 160_000
END = START + 210 * MIN
HOSTS = ("data-api.binance.vision", "api.binance.com")


def page(start):
    for attempt in range(4):
        host = HOSTS[attempt % len(HOSTS)]
        url = f"https://{host}/api/v3/klines?symbol=BTCUSDT&interval=1m&limit=1000&startTime={start}"
        try:
            with urlopen(url, timeout=15) as response:
                rows = json.load(response)
            if (
                not isinstance(rows, list)
                or len(rows) != 1000
                or any(
                    r[0] != start + i * MIN or r[6] != r[0] + MIN - 1
                    for i, r in enumerate(rows)
                )
            ):
                raise ValueError("Incomplete BTCUSDT page")
            return [r[:6] for r in rows]
        except (OSError, ValueError, IndexError, TypeError):
            if attempt == 3:
                raise
            sleep(2**attempt)


def download(path, *, earlier=False):
    count = 140_000 if earlier else COUNT
    end = END - COUNT * MIN if earlier else END
    if path.exists():
        raise FileExistsError(f"{path} exists. Move it aside before downloading again.")
    with NamedTemporaryFile(
        mode="w", newline="", dir=path.parent, suffix=".tmp", delete=False
    ) as f:
        temp = Path(f.name)
    try:
        with temp.open("w", newline="", encoding="utf8") as f:
            out = csv.writer(f)
            out.writerow(["time", "open", "high", "low", "close", "volume"])
            for start in range(end - count * MIN, end, 1000 * MIN):
                out.writerows(page(start))
        bars = np.loadtxt(temp, delimiter=",", skiprows=1)
        check(bars)
        if len(bars) != count or bars[-1, 0] + MIN != end:
            raise ValueError("Wrong training interval")
        os.link(temp, path)
        print(f"Saved {count:,} BTCUSDT candles in {path}")
    finally:
        temp.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--earlier",
        action="store_true",
        help="Fetch the preceding 140,000 candles for walk-forward validation",
    )
    args = parser.parse_args()
    download(
        HERE / ("earlier.csv" if args.earlier else "bars.csv"), earlier=args.earlier
    )
