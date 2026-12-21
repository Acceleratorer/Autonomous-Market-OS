"""Read-only Binance data and local paper scenarios for the conversational CLI."""

import json
import math
import os
import secrets
import shutil
import statistics
from datetime import UTC, datetime, timedelta
from itertools import pairwise

from .btc_connectivity import BinancePublicAdapter, TimeoutConfig


def now():
    return datetime.now(UTC)


def feed():
    return BinancePublicAdapter(
        timeout=TimeoutConfig(connect_seconds=3, read_seconds=5)
    )


def quote(adapter):
    ticker, _ = adapter.ticker(max_attempts=1)
    price = float(ticker.price)
    age = (now() - datetime.fromisoformat(ticker.received_at)).total_seconds()
    if (
        ticker.symbol != "BTCUSDT"
        or not math.isfinite(price)
        or price <= 0
        # Windows datetime.now can lag Rust SystemTime by a clock tick.
        or not -0.020 <= age < 10
    ):
        raise ValueError("Invalid ticker")
    return price, ticker.received_at


def forecast(candles, model, stamp):
    rows = candles[-31:]
    if len(rows) != 31 or any(b.open_time != a.close_time for a, b in pairwise(rows)):
        raise ValueError("Missing candles")
    if any(
        datetime.fromisoformat(c.close_time) - datetime.fromisoformat(c.open_time)
        != timedelta(minutes=1)
        for c in rows
    ):
        raise ValueError("Expected one-minute candles")
    end = datetime.fromisoformat(rows[-1].close_time)
    if not 0 <= (stamp - end).total_seconds() < 75:
        raise ValueError("Stale or unclosed candles")
    prices = [x.close for x in rows]
    if not all(math.isfinite(x) and x > 0 for x in prices):
        raise ValueError("Bad close")
    last = prices[-1]
    sign = (last > prices[-2]) - (last < prices[-2])
    group = model["groups"][str(sign)]
    if (
        group["n"] <= 0
        or len(group["blocks"]) != 3
        or not all(0 <= v <= 100 for v in [group["up"], *group["blocks"]])
    ):
        raise ValueError("Invalid empirical frequencies")
    points = [[round(last * (1 + r), 2) for r in triple] for triple in group["returns"]]
    if len(points) != 5 or not all(
        len(p) == 3 and p == sorted(p) and all(math.isfinite(x) and x > 0 for x in p)
        for p in points
    ):
        raise ValueError("Bad projections")
    return {
        "as_of": end.isoformat(),
        "target": (end + timedelta(minutes=5)).isoformat(),
        "matched": group["n"],
        "train_size": model["train"],
        "up_pct": group["up"],
        "blocks_pct": group["blocks"],
        "sma5": round(statistics.mean(prices[-5:]), 2),
        "sma20": round(statistics.mean(prices[-20:]), 2),
        "vol30_pct": round(
            100 * statistics.pstdev(math.log(b / a) for a, b in pairwise(prices)), 4
        ),
        "close": last,
        "history": prices[-20:],
        "points": points,
        "median_close": points[-1][1],
    }


def chart(stats):
    # Dots only at forecast horizons. A shared scale keeps small moves small.
    prices = stats["history"]
    points = stats["points"]
    all_y = prices + [v for row in points for v in row]
    lo, hi = min(all_y), max(all_y)
    height = 8
    span = max(hi - lo, 0.01)

    def level(v):
        return round((hi - v) / span * (height - 1))

    def render(i):
        left = "".join("● " if level(v) == i else "  " for v in prices)
        right = "".join(
            (
                "◆" if level(m) == i else "│" if level(h) <= i <= level(l) else " "
            ).center(6)
            for l, m, h in points
        )
        return f"{hi - i * span / (height - 1):>10.2f}  {left}│{right}"

    if shutil.get_terminal_size((100, 25)).columns < 86:
        return (
            "20 nến đã đóng  "
            + "".join("▁▂▃▄▅▆▇█"[7 - level(v)] for v in prices)
            + "\nTrung vị +1…+5  "
            + "".join("▁▂▃▄▅▆▇█"[7 - level(t[1])] for t in points)
            + f"\nCùng thang giá {lo:.2f} – {hi:.2f} USDT"
        )
    return "\n".join(
        [
            "            20 NẾN ĐÃ ĐÓNG · 1 PHÚT                 │   DỰ BÁO · TRUNG VỊ & Q25–Q75",
            *(render(i) for i in range(height)),
            "            −19 phút                         mốc 0  │  +1    +2    +3    +4    +5  ",
        ]
    )


def describe(stats):
    end = stats["as_of"][11:16]
    target = stats["target"][11:16]
    q1, mid, q3 = stats["points"][-1]
    blocks = stats["blocks_pct"]
    stability = "đổi phía 50%" if min(blocks) < 50 <= max(blocks) else "cùng phía 50%"
    return "\n".join(
        [
            f"Nến đóng {end} UTC · {stats['close']:,.2f} USDT  →  {target} UTC (+5 phút)",
            chart(stats),
            f"Trung vị +5 phút {mid:,.2f} USDT · 50% giữa của mẫu lịch sử {q1:,.2f} – {q3:,.2f}",
            f"B2 · P(tăng sau 5 phút) ≈ {stats['up_pct']:.2f}% trên {stats['matched']:,} mẫu cùng chiều nến",
            "Ba đoạn huấn luyện: "
            + " / ".join(f"{v:.2f}%" for v in blocks)
            + " · "
            + stability,
            f"SMA5 {stats['sma5']:,.2f} · SMA20 {stats['sma20']:,.2f} · biến động log 30 nến {stats['vol30_pct']}%",
        ]
    )


def calculate(position, price):
    sign = 1 if position["side"] == "long" else -1
    entry = position["price"] * (1 + sign * 0.0001)
    exit_price = price * (1 - sign * 0.0001)
    qty = 100 / entry
    fees = 0.001 * qty * (entry + exit_price)
    return {
        "fees": round(fees, 4),
        "pnl": round(sign * (exit_price - entry) * qty - fees, 4),
    }


def write(path, data):
    tmp = path.with_suffix("." + secrets.token_hex(6) + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf8")
    os.replace(tmp, path)


def run(home, chat, action, side=None, preview=False, adapter=None):
    adapter = adapter or feed()
    folder = home / "paper-live"
    folder.mkdir(exist_ok=True)
    file = folder / (chat + ".json")
    state = (
        json.loads(file.read_text(encoding="utf8"))
        if file.exists()
        else {"open": None, "closed": []}
    )
    current = state["open"]
    closed = state["closed"]
    realized = sum(t["pnl"] for t in closed)
    ledger = f"Đã đóng {len(closed)} lệnh · ròng {realized:+.4f} USDT"
    if action in ("pnl", "close") and not current:
        return (ledger + "\nChưa mở vị thế paper. /paper long hoặc /paper short để mở 100 USDT."
                " Hỏi “Thử long nhé” chỉ xem trước."), {}
    if side and current and not preview:
        return (
            "Đã có vị thế mô phỏng. Xem /pnl hoặc /close trước khi mở vị thế khác.",
            {},
        )
    if action == "forecast":
        bars, _ = adapter.klines(limit=33, max_attempts=1)
        model = json.loads((home / "btc-model.json").read_text(encoding="utf8"))
        stats = forecast(bars.candles, model, now())
    price, stamp = quote(adapter)
    trace = {
        "ticker": price,
        "received": stamp,
        "paper_only": True,
        "live_order_submitted": False,
        "sources": ["Binance Spot BTCUSDT · GET /api/v3/ticker/price"],
    }
    lines = [
        f"BINANCE SPOT · BTCUSDT {price:,.2f} USDT · nhận lúc {stamp[:19].replace('T', ' ')} UTC"
    ]
    if action == "forecast":
        trace["sources"] += ["Binance · GET /api/v3/klines 1m", model["run"]]
        trace["stats"] = stats
        lines.append(describe(stats))
    if side:
        position = {"side": side, "price": price, "at": stamp}
        if not preview:
            state["open"] = position
            write(file, state)
        trace["preview" if preview else "live_position"] = position
        lines.append(
            ("Xem thử" if preview else "Mở mô phỏng")
            + f" {side.upper()} · 100 USDT · giá tham chiếu {price:,.2f}."
        )
        lines.append(
            "Phí 0,1% + trượt giá 0,01% mỗi chiều. "
            + (
                "Gõ /paper " + side + " để mở."
                if preview
                else "/pnl để xem · /close để đóng."
            )
        )
    elif action in ("close", "pnl"):
        result = calculate(current, price)
        trace["valuation"] = {
            **current,
            **result,
            "exit": price,
            "closed": action == "close",
        }
        if action == "close":
            state["closed"].append({**trace["valuation"], "closed_at": stamp})
            state["open"] = None
            write(file, state)
        lines.append(
            ("Đã đóng" if action == "close" else "Nếu đóng ngay")
            + f" · {current['side'].upper()} từ {current['price']:,.2f} · phí hai chiều {result['fees']:.4f} · ròng {result['pnl']:+.4f} USDT"
        )
    if action == "pnl":
        lines.append(ledger + f" · tổng nếu đóng ngay {realized + result['pnl']:+.4f} USDT")
    if action == "close":
        lines.append(f"Tổng đã đóng {len(closed)} lệnh · ròng {realized + result['pnl']:+.4f} USDT")
    return "\n".join(lines), trace
