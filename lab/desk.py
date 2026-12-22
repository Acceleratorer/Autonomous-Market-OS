"""Live B3. Only the lab Rust MCP contacts Binance. No order API."""

import http.client
import math
import re
import shutil
import time
from datetime import UTC, datetime, timedelta, timezone

from . import chart

VN = timezone(timedelta(hours=7))


def fetch(tools, limit):
    for attempt in range(2):
        try:
            return _read(tools, limit)
        except ValueError:
            if attempt:
                raise
            time.sleep(0.3)


def _read(tools, limit):
    try:
        data = tools.call("btc_candles", limit=limit)
        ts = data["received_ms"]
        bars = data["candles"]
        price = data["price"]
        if not (
            math.isfinite(price)
            and price > 0
            and len(bars) == limit
            and -20 <= time.time() * 1000 - ts < 15000
            and 0 <= ts - bars[-1][0] - 60000 < 75000
        ):
            raise ValueError("Invalid or stale Binance snapshot")
        return data
    except (OSError, ValueError, KeyError, TypeError, IndexError, RuntimeError) as exc:
        tools.close()
        raise ValueError("MCP Binance unavailable") from exc


def predict(tools, minutes):
    from . import b3

    if not (b3.HERE / "bars.csv").is_file():
        raise FileNotFoundError("Run python -m lab.download from the checkout")
    data = fetch(tools, 150)
    bars = data["candles"]
    s = b3.forecast(bars, minutes, data["price"])
    close_ms = bars[-1][0] + 60000
    start = datetime.fromtimestamp(close_ms / 1000, VN)
    end = start + timedelta(minutes=minutes)
    s.update(close=bars[-1][4], as_of=start.isoformat(), target=end.isoformat())
    side = "LONG" if s["up_pct"] >= 50 else "SHORT"
    # Each point is a direct forecast from the same closed history.
    width = shutil.get_terminal_size().columns - 1
    count = min(minutes, 15, max(1, (width - 14) // 4))
    estimates = []
    for i in range(1, count + 1):
        h = (minutes * i + count - 1) // count
        point = s if h == minutes else b3.forecast(bars, h, data["price"])
        estimates.append((h, point["expected_price"], point["q25"], point["q75"]))
    trace_path = [
        {"minutes": h, "close": c, "q25": lo, "q75": hi} for h, c, lo, hi in estimates
    ]
    display = chart.forecast(
        data,
        minutes,
        s["expected_price"],
        estimates=estimates,
        low=s["q25"],
        high=s["q75"],
        width=width,
    )
    summary = (
        f"B3  ·  {start:%d/%m %H:%M} → {end:%d/%m %H:%M} VN  ·  +{minutes} phút\n"
        f"Nến đóng {s['close']:,.2f}  ·  P(tăng) {s['up_pct']:.2f}%  ·  giá dự báo {s['expected_price']:,.2f} USDT\n"
        f"Khoảng theo sai số Q25–Q75  {s['q25']:,.2f} – {s['q75']:,.2f}  ·  huấn luyện {s['train_size']:,} mẫu\n"
        f"{s['action']}  ·  {side} thử từ ticker {data['price']:,.2f}  ·  ròng dự kiến {s['net']:+.4f} USDT / 100 USDT\n"
        "Chỉ mô phỏng  ·  phí 0,10% + trượt giá 0,01% mỗi chiều  ·  dự báo không tự mở lệnh"
    )
    trace = {
        "stats": s,
        "projections": trace_path,
        "ticker": data["price"],
        "received_ms": data["received_ms"],
        "paper_only": True,
        "live_order_submitted": False,
        "mcp": ["btc_candles"],
        "sources": [
            "Binance Spot BTCUSDT · Rust MCP btc_candles · 1m + ticker",
            "B3 · lab/b3.py · lab/bars.csv · train trước 21/12/2026 13:30 VN",
        ],
    }
    return display, summary, trace


def explain(request, tools, trace, answer):
    s = trace["stats"]
    note = (
        "Chênh lệch dự kiến theo hướng đã chọn không bù được chi phí nên mô hình đứng ngoài."
        if s["action"] == "WAIT"
        else "Lãi dự kiến sau chi phí dương theo mô hình. Đây chỉ là kịch bản mô phỏng."
    )
    try:
        # Retrieve background on paper risk, never substitute a B2 figure for B3.
        docs = tools.call(
            "search_market_research", query="Phí và rủi ro khi mô phỏng vị thế BTC?"
        )
        trace["mcp"].append("search_market_research")
        trace["sources"].extend(h["path"] for h in docs["hits"])
        for k in ("retrieval", "router", "decision"):
            if k in docs:
                trace[k] = docs[k]
        print(
            "MCP Rust ·",
            docs.get("router", "Cục bộ"),
            docs.get("decision", ""),
            "·",
            docs.get("retrieval", "Keyword"),
            "· /sources",
            flush=True,
        )
        question = "Hãy nói đúng một câu ngắn bằng tiếng Việt rằng phí và trượt giá áp dụng lúc mở lẫn lúc đóng. Không định nghĩa chi phí, không nhắc tới tín hiệu hoặc số liệu, không khuyên mua bán."
        context = {
            "B3": note,
            "tài liệu": [h["snippet"][:200] for h in docs["hits"][:2]],
        }
        text = answer(request, [], question, context)
        if (
            "trượt giá" in text.lower()
            and "phí" in text.lower()
            and not re.search(r"\d|nên (mua|bán|long|short)|chắc chắn", text.lower())
        ):
            trace["generator"] = "Qwen3-4B"
            return note + " " + text
    except (
        OSError,
        ValueError,
        KeyError,
        IndexError,
        TypeError,
        RuntimeError,
        http.client.HTTPException,
    ):
        tools.close()
    trace["explanation_fallback"] = True
    return note


class Quote:
    """Bridge the same MCP ticker to the existing paper ledger."""

    def __init__(self, tools):
        self.tools = tools

    def ticker(self, max_attempts=1):
        from types import SimpleNamespace

        data = fetch(self.tools, 2)
        stamp = datetime.fromtimestamp(data["received_ms"] / 1000, UTC)
        return SimpleNamespace(
            symbol="BTCUSDT", price=data["price"], received_at=stamp.isoformat()
        ), None


def paper_view(home, chat):
    """Read the paper position for this chat. Viewing never changes the ledger."""
    import json

    from market_os.cli_live import calculate

    ledger = home / "paper-live" / (chat + ".json")

    def status(data):
        try:
            current = (
                json.loads(ledger.read_text(encoding="utf8"))["open"]
                if ledger.exists()
                else None
            )
            if not current:
                return (
                    "PAPER  ·  Chưa mở vị thế  ·  Q rồi /paper long hoặc /paper short"
                )
            pnl = calculate(current, data["price"])["pnl"]
            return (
                f"PAPER {current['side'].upper()}  ·  vào {current['price']:,.2f}"
                f"  ·  PnL sau phí {pnl:+.4f} USDT"
            )
        except (OSError, ValueError, KeyError, TypeError, ArithmeticError):
            return "PAPER  ·  Không đọc được vị thế"

    return status
