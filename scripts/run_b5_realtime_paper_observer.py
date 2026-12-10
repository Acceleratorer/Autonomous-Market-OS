"""Run a bounded realtime BTCUSDT paper observation.

The observer reads only public Binance Spot ticker/closed 1m candles.  It
creates synthetic B5 market events locally, applies a small math-only
momentum/volatility rule, and persists observations plus the paper ledger.
It has no order endpoint, credentials, Jev packet egress, or live execution
path.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import statistics
import time
from typing import Any

from market_os.btc_connectivity import BinancePublicAdapter
from market_os.derivatives_paper_venue import (
    CLOSE,
    LONG,
    OPEN,
    SHORT,
    DerivativeOrder,
    DerivativesPaperVenue,
    DerivativesVenueConfig,
    SyntheticDerivativeMarketEvent,
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def _fingerprint(value: Any) -> str:
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), default=str).encode()
    return hashlib.sha256(raw).hexdigest()


def _timestamp_ms(value: str) -> int:
    return int(datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp() * 1000)


def _signal(closes: list[float]) -> tuple[str, float, float, float]:
    """Return side, momentum, volatility and a bounded z-like score."""
    if len(closes) < 6:
        return "flat", 0.0, 0.0, 0.0
    returns = [closes[index] / closes[index - 1] - 1.0 for index in range(1, len(closes))]
    window = returns[-12:]
    momentum = closes[-1] / closes[-6] - 1.0
    volatility = statistics.pstdev(window) if len(window) > 1 else 0.0
    score = (statistics.fmean(window) / volatility) if volatility > 1e-12 else 0.0
    # The threshold is deliberately small: this is an observation harness,
    # not a claim of predictive edge.  Flat is the default whenever the sign
    # is not stable across both the return window and recent momentum.
    if score >= 0.25 and momentum > 0:
        return LONG, momentum, volatility, score
    if score <= -0.25 and momentum < 0:
        return SHORT, momentum, volatility, score
    return "flat", momentum, volatility, score


def _event(event_number: int, observed_at: str, price: Decimal, source_fingerprint: str) -> SyntheticDerivativeMarketEvent:
    event_time_ms = _timestamp_ms(observed_at)
    spread = price * Decimal("0.0001")
    return SyntheticDerivativeMarketEvent(
        f"realtime-{event_number:05d}",
        event_time_ms,
        price,
        price,
        price - spread,
        price + spread,
        Decimal("0"),
        source_fingerprint,
    )


def _submit_for_signal(venue: DerivativesPaperVenue, desired: str, event: SyntheticDerivativeMarketEvent, sequence: int) -> dict[str, Any] | None:
    position = venue.positions[0] if venue.positions else None
    current = position.position_side if position else "flat"
    if desired == current:
        return None
    if desired == "flat" and position:
        order = DerivativeOrder(
            f"observer-close-{sequence:05d}",
            current,
            CLOSE,
            position.absolute_quantity,
            position.leverage,
            event.event_time_ms - 1,
            "realtime-momentum-observer",
            reduce_only=True,
        )
    else:
        quantity = Decimal("0.010000") if position and desired in (LONG, SHORT) else Decimal("0.005000")
        order = DerivativeOrder(
            f"observer-{desired}-open-{sequence:05d}",
            desired,
            OPEN,
            quantity,
            Decimal("2"),
            event.event_time_ms - 1,
            "realtime-momentum-observer",
        )
    return venue.submit_order(order)


def run(*, duration_seconds: int, interval_seconds: int, root: Path, jev_probe_path: str) -> dict[str, Any]:
    root.mkdir(parents=True, exist_ok=True)
    venue_root = root / "venue"
    venue = DerivativesPaperVenue(
        DerivativesVenueConfig(initial_cash_usdt=Decimal("1000")),
        storage_root=venue_root,
    )
    adapter = BinancePublicAdapter()
    started_at = _utc_now()
    started_monotonic = time.monotonic()
    observations: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    signal_history: list[str] = []
    event_number = 0
    next_poll = started_monotonic

    while time.monotonic() - started_monotonic < duration_seconds:
        event_number += 1
        observed_at = _utc_now()
        try:
            ticker, ticker_attempts = adapter.ticker(max_attempts=1)
            klines, kline_attempts = adapter.klines(limit=30, max_attempts=1)
            closed = list(klines.candles)
            closes = [float(candle.close) for candle in closed]
            desired, momentum, volatility, score = _signal(closes)
            price = Decimal(ticker.price)
            source_fingerprint = _fingerprint({
                "ticker": ticker.response_fingerprint,
                "klines": klines.response_fingerprint,
                "observed_at": observed_at,
            })
            event = _event(event_number, observed_at, price, source_fingerprint)
            order_result = _submit_for_signal(venue, desired, event, event_number)
            snapshot = venue.process_event(event)
            signal_history.append(desired)
            observations.append({
                "observed_at": observed_at,
                "ticker_price": ticker.price,
                "ticker_received_at": ticker.received_at,
                "ticker_response_fingerprint": ticker.response_fingerprint,
                "kline_received_at": klines.received_at,
                "kline_response_fingerprint": klines.response_fingerprint,
                "closed_candles": len(closed),
                "excluded_open_candles": klines.excluded_open_candles,
                "momentum": momentum,
                "volatility": volatility,
                "score": score,
                "signal": desired,
                "order_result": order_result,
                "event_id": event.event_id,
                "event_fingerprint": event.event_fingerprint,
                "position": snapshot["position"],
                "equity_usdt": snapshot["equity_usdt"],
                "unrealized_pnl_usdt": snapshot["unrealized_pnl_usdt"],
                "ticker_attempts": ticker_attempts,
                "kline_attempts": kline_attempts,
            })
        except Exception as exc:  # bounded observer records the failure and continues
            errors.append({"observed_at": observed_at, "type": type(exc).__name__, "message": str(exc)[:240]})
        next_poll += interval_seconds
        sleep_for = next_poll - time.monotonic()
        if sleep_for > 0:
            time.sleep(sleep_for)

    # Close any remaining synthetic position at a final local mark.  This
    # event is not a new network request and exists only to make the report
    # accounting flat and replayable.
    if venue.positions and observations:
        last_price = Decimal(str(observations[-1]["ticker_price"]))
        final_at = _utc_now()
        final_event = _event(event_number + 1, final_at, last_price, _fingerprint({"final": observations[-1]["event_fingerprint"]}))
        position = venue.positions[0]
        order = DerivativeOrder(
            "observer-final-close",
            position.position_side,
            CLOSE,
            position.absolute_quantity,
            position.leverage,
            final_event.event_time_ms - 1,
            "realtime-momentum-observer",
            reduce_only=True,
        )
        venue.submit_order(order)
        venue.process_event(final_event)

    recovered = DerivativesPaperVenue.recover(venue_root, venue.config)
    snapshot = venue.snapshot()
    report = {
        "schema": "market-os.b5-realtime-paper-observer@v1",
        "paper_only": True,
        "live_order_submitted": False,
        "real_funds_touched": False,
        "btc_data_sent_to_jev": False,
        "jev_probe_path": jev_probe_path,
        "symbol": "BTCUSDT",
        "source": "binance_public_spot_ticker_and_closed_1m_candles",
        "started_at": started_at,
        "finished_at": _utc_now(),
        "duration_seconds_requested": duration_seconds,
        "interval_seconds": interval_seconds,
        "observation_count": len(observations),
        "network_error_count": len(errors),
        "signals": {signal: signal_history.count(signal) for signal in (LONG, SHORT, "flat")},
        "observations": observations,
        "errors": errors,
        "snapshot": snapshot,
        "storage": venue.storage_state(),
        "recovery": {
            "snapshot_equal": recovered.snapshot_without_ledger() == venue.snapshot_without_ledger(),
            "ledger_count": len(recovered.ledger),
        },
    }
    (root / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--duration-seconds", type=int, default=1800)
    parser.add_argument("--interval-seconds", type=int, default=60)
    parser.add_argument("--root", type=Path)
    parser.add_argument("--jev-probe-path", default=".market_os/jev-30m-2026-12-09")
    args = parser.parse_args()
    if not 1 <= args.duration_seconds <= 1800:
        raise SystemExit("duration must be between 1 and 1800 seconds")
    if not 5 <= args.interval_seconds <= 300:
        raise SystemExit("interval must be between 5 and 300 seconds")
    root = args.root or Path(".market_os") / f"b5-realtime-paper-{datetime.now(timezone.utc).date().isoformat()}"
    report = run(
        duration_seconds=args.duration_seconds,
        interval_seconds=args.interval_seconds,
        root=root,
        jev_probe_path=args.jev_probe_path,
    )
    print(json.dumps({
        "report_path": str(root / "report.json"),
        "observation_count": report["observation_count"],
        "network_error_count": report["network_error_count"],
        "signals": report["signals"],
        "final_equity_usdt": report["snapshot"]["equity_usdt"],
        "realized_pnl_usdt": report["snapshot"]["realized_pnl_usdt"],
        "fees_usdt": report["snapshot"]["total_fees_usdt"],
        "funding_usdt": report["snapshot"]["total_funding_usdt"],
        "liquidations": len(report["snapshot"]["liquidations"]),
        "position_flat": report["snapshot"]["position"] is None,
        "recovery": report["recovery"],
    }, indent=2, sort_keys=True, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
