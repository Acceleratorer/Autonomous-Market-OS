from decimal import Decimal
import json
from pathlib import Path

import pytest

from market_os.derivatives_paper_venue import (
    CLOSE,
    LONG,
    OPEN,
    SHORT,
    DerivativeOrder,
    DerivativesError,
    DerivativesPaperVenue,
    DerivativesVenueConfig,
    InvalidMarketEvent,
    InvalidOrder,
    SyntheticDerivativeMarketEvent,
    replay_derivatives,
    verify_deterministic_replay,
)
from market_os.derivatives_paper_venue import _fingerprint


def config(**overrides: object) -> DerivativesVenueConfig:
    values: dict[str, object] = {"initial_cash_usdt": Decimal("1000")}
    values.update(overrides)
    return DerivativesVenueConfig(**values)


def event(event_id: str, time_ms: int, price: str, funding: str = "0", *, funding_time_ms: int | None = None) -> SyntheticDerivativeMarketEvent:
    p = Decimal(price)
    return SyntheticDerivativeMarketEvent(
        event_id, time_ms, p, p, p - Decimal("0.01"), p + Decimal("0.01"), Decimal(funding),
        "synthetic-derivatives-fixture-v1", funding_time_ms=funding_time_ms,
    )


def order(order_id: str, side: str, action: str, quantity: str = "0.01", leverage: str = "2", submitted_at_ms: int = 900, *, reduce_only: bool = False) -> DerivativeOrder:
    return DerivativeOrder(order_id, side, action, Decimal(quantity), Decimal(leverage), submitted_at_ms, "paper-" + order_id, reduce_only=reduce_only)


def test_long_open_close_and_mark_to_market() -> None:
    venue = DerivativesPaperVenue(config())
    venue.submit_order(order("long-open", LONG, OPEN))
    opened = venue.process_event(event("event-open", 1000, "50000"))
    assert opened["position"]["position_side"] == LONG
    assert opened["position"]["quantity"] == Decimal("0.01")
    venue.submit_order(order("long-close", LONG, CLOSE, submitted_at_ms=1100, reduce_only=True))
    closed = venue.process_event(event("event-close", 2000, "50100"))
    assert closed["positions"] == []
    assert len(closed["fills"]) == 2
    assert Decimal(str(closed["fills"][1]["realized_pnl"])) > 0
    assert Decimal(str(closed["realized_pnl_usdt"])) > 0


def test_short_open_close_and_positive_funding_credit() -> None:
    venue = DerivativesPaperVenue(config())
    venue.submit_order(order("short-open", SHORT, OPEN, submitted_at_ms=900))
    venue.process_event(event("event-short-open", 1000, "50000", "0.001", funding_time_ms=1000))
    before = venue.cash_usdt
    venue.process_event(event("event-funding", 2000, "49900", "0.001", funding_time_ms=2000))
    assert venue.cash_usdt > before
    assert len(venue.snapshot()["funding"]) == 1
    assert venue.snapshot()["position"]["quantity"] == Decimal("-0.01")


def test_long_funding_debits_wallet() -> None:
    venue = DerivativesPaperVenue(config())
    venue.submit_order(order("funding-long", LONG, OPEN))
    venue.process_event(event("long-open", 1000, "50000"))
    before = venue.cash_usdt
    venue.process_event(event("long-funding", 2000, "50000", "0.001", funding_time_ms=2000))
    assert venue.cash_usdt < before


def test_duplicate_funding_timestamp_is_not_charged_twice() -> None:
    venue = DerivativesPaperVenue(config())
    venue.submit_order(order("funding-short", SHORT, OPEN))
    venue.process_event(event("funding-open", 1000, "50000", "0.001", funding_time_ms=1000))
    venue.process_event(event("funding-repeat", 2000, "50000", "0.001", funding_time_ms=1000))
    assert len(venue.snapshot()["funding"]) == 1


def test_one_way_flip_and_reduce_only_gate() -> None:
    venue = DerivativesPaperVenue(config())
    venue.submit_order(order("open-long", LONG, OPEN))
    venue.process_event(event("flip-open", 1000, "50000"))
    with pytest.raises(InvalidOrder, match="reduce_only"):
        order("bad-reduce", SHORT, OPEN, submitted_at_ms=1100, reduce_only=True)
    venue.submit_order(order("flip-short", SHORT, OPEN, quantity="0.02", submitted_at_ms=1100))
    flipped = venue.process_event(event("flip-event", 2000, "49900"))
    assert flipped["position"]["position_side"] == SHORT
    assert flipped["position"]["quantity"] == Decimal("-0.01")


def test_leverage_margin_and_position_limits_fail_closed() -> None:
    venue = DerivativesPaperVenue(config(max_position_quantity=Decimal("0.1")))
    assert venue.submit_order(order("too-levered", LONG, OPEN, leverage="6"))["state"] == "rejected"
    with pytest.raises(InvalidOrder, match="at least 1x"):
        order("under-levered", LONG, OPEN, leverage="0.5")
    venue2 = DerivativesPaperVenue(config(max_position_quantity=Decimal("0.1")))
    venue2.submit_order(order("too-large", LONG, OPEN, quantity="0.11", leverage="5"))
    venue2.process_event(event("limit-event", 1000, "50000"))
    assert venue2.snapshot()["orders"][0]["state"] == "rejected"
    assert venue2.snapshot()["orders"][0]["reason_code"] == "risk.notional_limit"


def test_aggregate_notional_limit_applies_when_adding_same_side() -> None:
    venue = DerivativesPaperVenue(config(max_notional_usdt=Decimal("750")))
    venue.submit_order(order("aggregate-open-a", LONG, OPEN, quantity="0.01"))
    venue.process_event(event("aggregate-event-a", 1000, "50000"))
    venue.submit_order(order("aggregate-open-b", LONG, OPEN, quantity="0.01", submitted_at_ms=1100))
    venue.process_event(event("aggregate-event-b", 2000, "50000"))
    row = next(item for item in venue.snapshot()["orders"] if item["order_id"] == "aggregate-open-b")
    assert row["state"] == "rejected"
    assert row["reason_code"] == "risk.notional_limit"


def test_last_result_exposes_event_risk_rejections() -> None:
    venue = DerivativesPaperVenue(config(max_position_quantity=Decimal("0.1")))
    venue.submit_order(order("too-large-result", LONG, OPEN, quantity="0.11", leverage="5"))
    venue.process_event(event("result-event", 1000, "50000"))
    assert venue.last_result is not None
    assert venue.last_result["risk_rejections"] == [{"order_id": "too-large-result", "reason_code": "risk.notional_limit"}]


def test_liquidation_and_bankruptcy_are_terminal() -> None:
    venue = DerivativesPaperVenue(config(initial_cash_usdt=Decimal("200.52"), max_leverage=Decimal("5")))
    venue.submit_order(order("levered-long", LONG, OPEN, quantity="0.02", leverage="5"))
    venue.process_event(event("high", 1000, "50000"))
    snapshot = venue.process_event(event("crash", 2000, "1"))
    assert snapshot["positions"] == []
    assert snapshot["liquidations"]
    assert snapshot["bankrupt"] is True
    assert Decimal(str(snapshot["cash_usdt"])) >= 0
    assert venue.submit_order(order("after-bankruptcy", LONG, OPEN))["reason_code"] == "risk.bankrupt"


def test_liquidation_respects_free_cash_without_marking_account_bankrupt() -> None:
    venue = DerivativesPaperVenue(config(max_leverage=Decimal("5")))
    venue.submit_order(order("free-cash-long", LONG, OPEN, quantity="0.02", leverage="5"))
    venue.process_event(event("free-cash-open", 1000, "50000"))
    snapshot = venue.process_event(event("free-cash-crash", 2000, "1"))
    assert snapshot["positions"] == []
    assert snapshot["liquidations"]
    assert snapshot["bankrupt"] is False
    assert Decimal(str(snapshot["cash_usdt"])) > 0


def test_mark_index_basis_and_identity_are_rejected() -> None:
    venue = DerivativesPaperVenue(config())
    with pytest.raises(InvalidMarketEvent, match="basis"):
        venue.process_event(SyntheticDerivativeMarketEvent("basis", 1000, Decimal("50000"), Decimal("60000"), Decimal("49999"), Decimal("50001"), Decimal("0"), "synthetic-derivatives-fixture-v1"))
    with pytest.raises(InvalidMarketEvent):
        SyntheticDerivativeMarketEvent("event-http", 1000, Decimal("1"), Decimal("1"), Decimal("1"), Decimal("1"), Decimal("0"), "https://example.test")
    with pytest.raises(InvalidOrder):
        DerivativeOrder("order-live", LONG, OPEN, Decimal("1"), Decimal("2"), 900, "typesafe-client")


def test_replay_and_local_recovery_are_deterministic(tmp_path: Path) -> None:
    events = [event("event-a", 1000, "50000"), event("event-b", 2000, "50200")]
    orders = [order("long-a", LONG, OPEN)]
    first = replay_derivatives(config(), events, orders)
    second = replay_derivatives(config(), events, orders)
    assert verify_deterministic_replay(first, second)
    root = tmp_path / "b5"
    venue = DerivativesPaperVenue(config(), storage_root=root)
    venue.submit_order(orders[0])
    venue.process_event(events[0])
    recovered = DerivativesPaperVenue.recover(root, config())
    assert recovered.ledger
    assert recovered.storage_state()["storage"] == "local"
    assert recovered.snapshot_without_ledger() == venue.snapshot_without_ledger()


def test_tampered_local_ledger_is_rejected(tmp_path: Path) -> None:
    root = tmp_path / "tampered"
    venue = DerivativesPaperVenue(config(), storage_root=root)
    venue.submit_order(order("tamper-order", LONG, OPEN))
    venue.process_event(event("tamper-event", 1000, "50000"))
    lines = (root / "ledger.jsonl").read_text(encoding="utf-8").splitlines()
    tampered = json.loads(lines[-1])
    tampered["event_fingerprint"] = "0" * 64
    lines[-1] = json.dumps(tampered, sort_keys=True)
    (root / "ledger.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
    with pytest.raises(DerivativesError, match="fingerprint chain"):
        DerivativesPaperVenue.recover(root, config())


def test_invalid_ledger_schema_is_rejected_even_with_matching_fingerprint(tmp_path: Path) -> None:
    root = tmp_path / "invalid-schema"
    venue = DerivativesPaperVenue(config(), storage_root=root)
    venue.submit_order(order("schema-order", LONG, OPEN))
    record = json.loads((root / "ledger.jsonl").read_text(encoding="utf-8").splitlines()[0])
    record["schema"] = "market-os.invalid-ledger@v1"
    record["event_fingerprint"] = _fingerprint({key: record[key] for key in record if key != "event_fingerprint"})
    (root / "ledger.jsonl").write_text(json.dumps(record, sort_keys=True) + "\n", encoding="utf-8")
    with pytest.raises(DerivativesError, match="fingerprint chain"):
        DerivativesPaperVenue.recover(root, config())


def test_tampered_checkpoint_state_is_rejected(tmp_path: Path) -> None:
    root = tmp_path / "checkpoint-state"
    venue = DerivativesPaperVenue(config(), storage_root=root)
    venue.submit_order(order("checkpoint-order", LONG, OPEN))
    venue.process_event(event("checkpoint-event", 1000, "50000"))
    checkpoint_path = root / "checkpoint.json"
    checkpoint = json.loads(checkpoint_path.read_text(encoding="utf-8"))
    checkpoint["state"]["cash"] = "999"
    checkpoint_path.write_text(json.dumps(checkpoint, sort_keys=True) + "\n", encoding="utf-8")
    with pytest.raises(DerivativesError, match="state does not match snapshot"):
        DerivativesPaperVenue.recover(root, config())


def test_non_monotonic_events_and_invalid_reduce_only_fail_closed() -> None:
    venue = DerivativesPaperVenue(config())
    with pytest.raises(InvalidOrder):
        order("invalid-reduce", LONG, OPEN, reduce_only=True)
    venue.process_event(event("first", 1000, "50000"))
    with pytest.raises(InvalidMarketEvent, match="increasing"):
        venue.process_event(event("older", 999, "50000"))
