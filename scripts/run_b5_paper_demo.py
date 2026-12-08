"""Run the bounded B5 long/short perpetual paper demonstration."""
from __future__ import annotations

from decimal import Decimal
import json
from pathlib import Path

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


def event(event_id: str, time_ms: int, price: str, funding: str = "0", funding_time_ms: int | None = None) -> SyntheticDerivativeMarketEvent:
    value = Decimal(price)
    return SyntheticDerivativeMarketEvent(
        event_id,
        time_ms,
        value,
        value,
        value - Decimal("0.01"),
        value + Decimal("0.01"),
        Decimal(funding),
        "synthetic-b5-demo-2026-12-08",
        funding_time_ms=funding_time_ms,
    )


def order(order_id: str, side: str, action: str, submitted_at_ms: int, quantity: str = "0.010000", reduce_only: bool = False) -> DerivativeOrder:
    return DerivativeOrder(
        order_id,
        side,
        action,
        Decimal(quantity),
        Decimal("5"),
        submitted_at_ms,
        "b5-paper-demo",
        reduce_only=reduce_only,
    )


def main() -> int:
    root = Path(".market_os/b5-paper-demo-2026-12-08").resolve()
    if root.exists():
        report_path = root / "report.json"
        if report_path.is_file():
            print(report_path.read_text(encoding="utf-8"), end="")
            return 0
        raise SystemExit(f"refusing to overwrite incomplete demo store: {root}")
    venue = DerivativesPaperVenue(
        DerivativesVenueConfig(initial_cash_usdt=Decimal("1000")),
        storage_root=root,
    )
    events = [
        event("b5-open-long", 1_000, "50000"),
        event("b5-long-funding", 2_000, "50200", "0.001", 2_000),
        event("b5-flip-short", 3_000, "49900"),
        event("b5-short-funding", 4_000, "49500", "0.001", 4_000),
        event("b5-close-short", 5_000, "49000"),
    ]
    venue.submit_order(order("b5-long-open", LONG, OPEN, 900))
    venue.process_event(events[0])
    venue.process_event(events[1])
    venue.submit_order(order("b5-flip-short", SHORT, OPEN, 2_100, quantity="0.020000"))
    venue.process_event(events[2])
    venue.process_event(events[3])
    venue.submit_order(order("b5-short-close", SHORT, CLOSE, 4_100, reduce_only=True))
    venue.process_event(events[4])
    recovered = DerivativesPaperVenue.recover(root, venue.config)
    report = {
        "schema": "market-os.b5-paper-demo-report@v1",
        "paper_only": True,
        "live_order_submitted": False,
        "real_funds_touched": False,
        "initial_cash_usdt": "1000",
        "contract": "BTCUSDT-PERP",
        "events": [item.to_dict() for item in events],
        "snapshot": venue.snapshot(),
        "storage": venue.storage_state(),
        "recovery": {
            "snapshot_equal": recovered.snapshot_without_ledger() == venue.snapshot_without_ledger(),
            "ledger_count": len(recovered.ledger),
        },
    }
    report_path = root / "report.json"
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
    print(json.dumps({
        "report_path": str(report_path),
        "paper_only": report["paper_only"],
        "position": report["snapshot"]["position"],
        "cash_usdt": report["snapshot"]["cash_usdt"],
        "equity_usdt": report["snapshot"]["equity_usdt"],
        "realized_pnl_usdt": report["snapshot"]["realized_pnl_usdt"],
        "fills": len(report["snapshot"]["fills"]),
        "funding_records": len(report["snapshot"]["funding"]),
        "recovery": report["recovery"],
    }, indent=2, sort_keys=True, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
