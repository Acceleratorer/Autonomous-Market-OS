"""Deterministic, paper-only BTCUSDT perpetual venue.

This B5 surface is intentionally separate from the B4 Spot broker. It models
one-way signed long/short positions with isolated USDT margin, bounded
leverage, funding, mark/index validation, deterministic liquidation, and
local replay. It has no provider, network, credential, or live-order path.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
import hashlib
import json
from pathlib import Path
import re
from typing import Any, Mapping, Sequence


SCHEMA = "market-os.b5-derivatives@v1"
SYMBOL = "BTCUSDT"
CONTRACT = "BTCUSDT-PERP"
LONG = "long"
SHORT = "short"
OPEN = "open"
CLOSE = "close"
MARKET = "market"
SIDES = frozenset({LONG, SHORT})
ACTIONS = frozenset({OPEN, CLOSE})
_FORBIDDEN = ("http://", "https://", "\\", "binance", "provider", "credential", "typesafe", "openai", "jev")


class DerivativesError(ValueError):
    """Base error for fail-closed derivative validation."""


class InvalidMarketEvent(DerivativesError):
    pass


class InvalidOrder(DerivativesError):
    pass


class OrderRejected(DerivativesError):
    pass


def _decimal(value: Any, field: str, *, positive: bool = False, nonnegative: bool = False) -> Decimal:
    if isinstance(value, bool):
        raise DerivativesError(f"{field} must be a decimal")
    try:
        result = value if isinstance(value, Decimal) else Decimal(str(value))
    except Exception as exc:
        raise DerivativesError(f"{field} must be a decimal") from exc
    if not result.is_finite():
        raise DerivativesError(f"{field} must be finite")
    if positive and result <= 0:
        raise DerivativesError(f"{field} must be positive")
    if nonnegative and result < 0:
        raise DerivativesError(f"{field} must be non-negative")
    return result


def _q(value: Decimal, quantum: Decimal) -> Decimal:
    return value.quantize(quantum, rounding=ROUND_HALF_UP)


def _timestamp(value: Any, field: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise DerivativesError(f"{field} must be a non-negative integer")
    return value


def _safe_text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip() or len(value) > 160:
        raise DerivativesError(f"{field} must be a bounded non-empty string")
    lowered = value.lower()
    if any(token in lowered for token in _FORBIDDEN) or re.search(r"[\x00-\x1f]", value):
        raise DerivativesError(f"{field} contains a non-synthetic identity")
    return value


def _synthetic_source(value: Any, field: str) -> str:
    result = _safe_text(value, field)
    if not (result.startswith("synthetic-") or re.fullmatch(r"[0-9a-f]{64}", result)):
        raise DerivativesError(f"{field} must be a synthetic reference or SHA-256 fingerprint")
    return result


def _plain(value: Any) -> Any:
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, Mapping):
        return {str(key): _plain(value[key]) for key in sorted(value, key=str)}
    if isinstance(value, (list, tuple, set, frozenset)):
        return [_plain(item) for item in value]
    return value


def _canonical(value: Any) -> str:
    return json.dumps(_plain(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)


def _fingerprint(value: Any) -> str:
    return hashlib.sha256(_canonical(value).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class DerivativesVenueConfig:
    initial_cash_usdt: Decimal = Decimal("1000")
    fee_bps_per_side: Decimal = Decimal("5")
    slippage_bps_per_side: Decimal = Decimal("1")
    max_leverage: Decimal = Decimal("5")
    maintenance_margin_ratio: Decimal = Decimal("0.005")
    liquidation_fee_ratio: Decimal = Decimal("0.005")
    max_notional_usdt: Decimal = Decimal("5000")
    max_position_quantity: Decimal = Decimal("1")
    max_funding_rate: Decimal = Decimal("0.01")
    max_mark_index_basis_ratio: Decimal = Decimal("0.05")
    contract_multiplier: Decimal = Decimal("1")
    price_quantum: Decimal = Decimal("0.01")
    quantity_step: Decimal = Decimal("0.000001")
    minimum_notional_usdt: Decimal = Decimal("10")
    synthetic_only: bool = True
    policy_version: str = "b5-paper-derivatives-v1"

    def __post_init__(self) -> None:
        for name in (
            "initial_cash_usdt", "fee_bps_per_side", "slippage_bps_per_side",
            "max_leverage", "maintenance_margin_ratio", "liquidation_fee_ratio",
            "max_notional_usdt", "max_position_quantity", "max_funding_rate",
            "max_mark_index_basis_ratio", "contract_multiplier", "price_quantum",
            "quantity_step", "minimum_notional_usdt",
        ):
            object.__setattr__(self, name, _decimal(getattr(self, name), name, nonnegative=True))
        if self.initial_cash_usdt <= 0 or not Decimal("1") <= self.max_leverage <= Decimal("5"):
            raise DerivativesError("initial cash or leverage cap is invalid")
        if self.max_notional_usdt <= 0 or self.max_position_quantity <= 0 or self.contract_multiplier <= 0:
            raise DerivativesError("exposure policy values must be positive")
        if not Decimal("0") < self.maintenance_margin_ratio < Decimal("1"):
            raise DerivativesError("maintenance_margin_ratio must be between zero and one")
        if not Decimal("0") <= self.liquidation_fee_ratio < Decimal("1"):
            raise DerivativesError("liquidation_fee_ratio must be between zero and one")
        if not Decimal("0") < self.max_funding_rate < Decimal("1"):
            raise DerivativesError("max_funding_rate must be between zero and one")
        if not Decimal("0") <= self.max_mark_index_basis_ratio < Decimal("1"):
            raise DerivativesError("max_mark_index_basis_ratio must be between zero and one")
        if self.price_quantum <= 0 or self.quantity_step <= 0 or self.minimum_notional_usdt <= 0:
            raise DerivativesError("precision and minimum-notional values must be positive")
        if self.synthetic_only is not True:
            raise DerivativesError("derivatives venue is synthetic-only")

    def to_dict(self) -> dict[str, Any]:
        return {"schema": SCHEMA + ".config", **{name: getattr(self, name) for name in self.__dataclass_fields__}}

    @property
    def fingerprint(self) -> str:
        return _fingerprint(self.to_dict())


@dataclass(frozen=True)
class SyntheticDerivativeMarketEvent:
    event_id: str
    event_time_ms: int
    index_price: Decimal
    mark_price: Decimal
    bid: Decimal
    ask: Decimal
    funding_rate: Decimal
    source_fingerprint: str
    synthetic_only: bool = True
    funding_time_ms: int | None = None
    last_price: Decimal | None = None
    event_fingerprint: str = ""

    def __post_init__(self) -> None:
        try:
            _safe_text(self.event_id, "event_id")
            _synthetic_source(self.source_fingerprint, "source_fingerprint")
        except DerivativesError as exc:
            raise InvalidMarketEvent(str(exc)) from exc
        _timestamp(self.event_time_ms, "event_time_ms")
        for name in ("index_price", "mark_price", "bid", "ask"):
            object.__setattr__(self, name, _decimal(getattr(self, name), name, positive=True))
        funding = _decimal(self.funding_rate, "funding_rate")
        object.__setattr__(self, "funding_rate", funding)
        if self.last_price is None:
            object.__setattr__(self, "last_price", self.mark_price)
        else:
            object.__setattr__(self, "last_price", _decimal(self.last_price, "last_price", positive=True))
        if self.funding_time_ms is None:
            object.__setattr__(self, "funding_time_ms", self.event_time_ms if funding != 0 else None)
        elif self.funding_time_ms < 0 or not isinstance(self.funding_time_ms, int):
            raise InvalidMarketEvent("funding_time_ms must be a non-negative integer")
        if self.ask < self.bid or self.synthetic_only is not True:
            raise InvalidMarketEvent("invalid synthetic market event")
        projection = self.to_dict(include_fingerprint=False)
        expected = _fingerprint(projection)
        if self.event_fingerprint and self.event_fingerprint != expected:
            raise InvalidMarketEvent("event fingerprint mismatch")
        if not self.event_fingerprint:
            object.__setattr__(self, "event_fingerprint", expected)

    def to_dict(self, *, include_fingerprint: bool = True) -> dict[str, Any]:
        result = {
            "schema": SCHEMA + ".market-event", "event_id": self.event_id,
            "event_time_ms": self.event_time_ms, "index_price": self.index_price,
            "mark_price": self.mark_price, "last_price": self.last_price,
            "bid": self.bid, "ask": self.ask, "funding_rate": self.funding_rate,
            "funding_time_ms": self.funding_time_ms, "source_fingerprint": self.source_fingerprint,
            "synthetic_only": self.synthetic_only,
        }
        if include_fingerprint:
            result["event_fingerprint"] = self.event_fingerprint
        return result


@dataclass(frozen=True)
class DerivativeOrder:
    order_id: str
    position_side: str
    action: str
    quantity: Decimal
    leverage: Decimal
    submitted_at_ms: int
    client_reference: str
    order_type: str = MARKET
    synthetic_only: bool = True
    order_fingerprint: str = ""
    reduce_only: bool = False

    def __post_init__(self) -> None:
        try:
            _safe_text(self.order_id, "order_id")
            _safe_text(self.client_reference, "client_reference")
        except DerivativesError as exc:
            raise InvalidOrder(str(exc)) from exc
        if self.position_side not in SIDES or self.action not in ACTIONS:
            raise InvalidOrder("position_side must be long/short and action must be open/close")
        if self.order_type != MARKET or self.synthetic_only is not True:
            raise InvalidOrder("only synthetic market orders are supported")
        if not isinstance(self.reduce_only, bool):
            raise InvalidOrder("reduce_only must be boolean")
        if self.reduce_only and self.action != CLOSE:
            raise InvalidOrder("reduce_only orders must close exposure")
        object.__setattr__(self, "quantity", _decimal(self.quantity, "quantity", positive=True))
        object.__setattr__(self, "leverage", _decimal(self.leverage, "leverage", positive=True))
        if self.leverage < Decimal("1"):
            raise InvalidOrder("leverage must be at least 1x")
        _timestamp(self.submitted_at_ms, "submitted_at_ms")
        expected = _fingerprint(self.to_dict(include_fingerprint=False))
        if self.order_fingerprint and self.order_fingerprint != expected:
            raise InvalidOrder("order fingerprint mismatch")
        if not self.order_fingerprint:
            object.__setattr__(self, "order_fingerprint", expected)

    def to_dict(self, *, include_fingerprint: bool = True) -> dict[str, Any]:
        result = {
            "schema": SCHEMA + ".order", "order_id": self.order_id,
            "position_side": self.position_side, "action": self.action,
            "quantity": self.quantity, "leverage": self.leverage,
            "submitted_at_ms": self.submitted_at_ms, "client_reference": self.client_reference,
            "order_type": self.order_type, "synthetic_only": self.synthetic_only,
            "reduce_only": self.reduce_only,
        }
        if include_fingerprint:
            result["order_fingerprint"] = self.order_fingerprint
        return result


@dataclass(frozen=True)
class IsolatedPosition:
    quantity: Decimal
    entry_price: Decimal
    leverage: Decimal
    margin_usdt: Decimal
    opened_at_ms: int

    def __post_init__(self) -> None:
        object.__setattr__(self, "quantity", _decimal(self.quantity, "quantity"))
        if self.quantity == 0:
            raise DerivativesError("position quantity cannot be zero")
        for name in ("entry_price", "leverage", "margin_usdt"):
            object.__setattr__(self, name, _decimal(getattr(self, name), name, positive=True))
        _timestamp(self.opened_at_ms, "opened_at_ms")

    @property
    def position_side(self) -> str:
        return LONG if self.quantity > 0 else SHORT

    @property
    def absolute_quantity(self) -> Decimal:
        return abs(self.quantity)

    def unrealized_pnl(self, mark_price: Decimal, multiplier: Decimal = Decimal("1")) -> Decimal:
        return self.quantity * (mark_price - self.entry_price) * multiplier

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema": SCHEMA + ".position", "position_side": self.position_side,
            "quantity": self.quantity, "entry_price": self.entry_price,
            "leverage": self.leverage, "margin_usdt": self.margin_usdt,
            "opened_at_ms": self.opened_at_ms,
        }


class DerivativesPaperVenue:
    """One-way isolated-margin BTCUSDT perpetual paper matcher."""

    def __init__(self, config: DerivativesVenueConfig | None = None, *, storage_root: str | Path | None = None) -> None:
        self.config = config or DerivativesVenueConfig()
        self.storage_root = Path(storage_root).resolve() if storage_root is not None else None
        if self.storage_root is not None:
            self.storage_root.mkdir(parents=True, exist_ok=True)
            policy_path = self.storage_root / "policy.json"
            if policy_path.exists() and json.loads(policy_path.read_text(encoding="utf-8"))["fingerprint"] != self.config.fingerprint:
                raise DerivativesError("stored derivatives policy identity conflict")
            policy_path.write_text(json.dumps({**_plain(self.config.to_dict()), "fingerprint": self.config.fingerprint}, sort_keys=True) + "\n", encoding="utf-8")
        self._cash = self.config.initial_cash_usdt
        self._position: IsolatedPosition | None = None
        self._orders: list[dict[str, Any]] = []
        self._fills: list[dict[str, Any]] = []
        self._funding: list[dict[str, Any]] = []
        self._liquidations: list[dict[str, Any]] = []
        self._ledger: list[dict[str, Any]] = []
        self._cursor: list[str] = []
        self._order_ids: set[str] = set()
        self._event_ids: set[str] = set()
        self._funding_times: set[int] = set()
        self._realized = Decimal("0")
        self._fees = Decimal("0")
        self._funding_total = Decimal("0")
        self._mark = Decimal("0")
        self._index = Decimal("0")
        self._last_event_time_ms: int | None = None
        self._bankrupt = False
        self._last_result: dict[str, Any] | None = None

    @property
    def cash_usdt(self) -> Decimal:
        return self._cash

    @property
    def positions(self) -> tuple[IsolatedPosition, ...]:
        return (self._position,) if self._position is not None else ()

    @property
    def ledger(self) -> tuple[dict[str, Any], ...]:
        return tuple(deepcopy(self._ledger))

    @property
    def last_result(self) -> dict[str, Any] | None:
        """The latest event outcome, including risk rejections."""
        return deepcopy(self._last_result)

    def submit_order(self, order: DerivativeOrder) -> dict[str, Any]:
        if not isinstance(order, DerivativeOrder):
            raise InvalidOrder("submit_order requires DerivativeOrder")
        if self._bankrupt:
            return self._reject(order, "risk.bankrupt", "portfolio is terminal after bankruptcy")
        existing = next((row for row in self._orders if row["order_id"] == order.order_id), None)
        if existing is not None:
            if existing["order"]["order_fingerprint"] == order.order_fingerprint:
                return {"order_id": order.order_id, "state": existing["state"], "order_fingerprint": order.order_fingerprint}
            raise InvalidOrder("duplicate order_id with a different command")
        if self._last_event_time_ms is not None and order.submitted_at_ms <= self._last_event_time_ms:
            raise OrderRejected("order timestamp would backdate into a processed event")
        if order.leverage > self.config.max_leverage:
            return self._reject(order, "risk.leverage_limit", "order leverage exceeds policy cap")
        if order.quantity % self.config.quantity_step != 0:
            return self._reject(order, "order.quantity_step", "quantity is off quantity_step")
        if order.reduce_only and (self._position is None or (self._position.quantity > 0) != (order.position_side == LONG)):
            return self._reject(order, "risk.reduce_only", "reduce_only order cannot increase or create exposure")
        self._order_ids.add(order.order_id)
        row = {"order": order.to_dict(), "order_id": order.order_id, "state": "open"}
        self._orders.append(row)
        self._append_ledger("order.accepted", row)
        return {"order_id": order.order_id, "state": "open", "order_fingerprint": order.order_fingerprint}

    def process_event(self, event: SyntheticDerivativeMarketEvent) -> dict[str, Any]:
        if not isinstance(event, SyntheticDerivativeMarketEvent):
            raise InvalidMarketEvent("process_event requires SyntheticDerivativeMarketEvent")
        if event.event_id in self._event_ids:
            raise InvalidMarketEvent("duplicate event_id")
        if self._last_event_time_ms is not None and event.event_time_ms <= self._last_event_time_ms:
            raise InvalidMarketEvent("events must be strictly increasing")
        if abs(event.funding_rate) > self.config.max_funding_rate:
            raise InvalidMarketEvent("funding_rate exceeds policy cap")
        if self._funding_times and event.funding_time_ms is not None and event.funding_time_ms < max(self._funding_times):
            raise InvalidMarketEvent("funding timestamps must be monotonic")
        basis = abs(event.mark_price - event.index_price) / event.index_price
        if basis > self.config.max_mark_index_basis_ratio:
            raise InvalidMarketEvent("mark/index basis exceeds policy cap")
        before = self._state()
        try:
            self._mark = _q(event.mark_price, self.config.price_quantum)
            self._index = _q(event.index_price, self.config.price_quantum)
            funding = self._apply_funding(event)
            fills: list[dict[str, Any]] = []
            risk_rejections: list[dict[str, Any]] = []
            for row in self._orders:
                if row["state"] != "open" or row["order"]["submitted_at_ms"] > event.event_time_ms:
                    continue
                order = self._order_from_dict(row["order"])
                try:
                    fill = self._execute(order, event)
                except OrderRejected as exc:
                    row["state"] = "rejected"
                    row["reason_code"] = str(exc)
                    risk_rejections.append({"order_id": order.order_id, "reason_code": str(exc)})
                    self._append_ledger("order.rejected", {"order": order.to_dict(), "reason": str(exc)})
                else:
                    row["state"] = "filled"
                    fills.append(fill)
            liquidations = self._liquidate_if_needed(event)
            self._event_ids.add(event.event_id)
            self._cursor.append(event.event_id)
            self._last_event_time_ms = event.event_time_ms
            result = {"event_id": event.event_id, "fills": fills, "funding": funding, "liquidations": liquidations, "risk_rejections": risk_rejections}
            self._last_result = deepcopy(result)
            self._append_ledger("market.processed", {"market_event": event.to_dict(), "result": result})
            return self.snapshot()
        except Exception:
            self._restore(before)
            raise

    def snapshot(self) -> dict[str, Any]:
        position = self._position.to_dict() if self._position else None
        unrealized = self._position.unrealized_pnl(self._mark, self.config.contract_multiplier) if self._position else Decimal("0")
        locked_margin = self._position.margin_usdt if self._position else Decimal("0")
        wallet = self._cash + locked_margin
        equity = wallet + unrealized
        result = {
            "schema": SCHEMA + ".snapshot", "contract": CONTRACT,
            "cash_usdt": self._cash, "wallet_balance_usdt": wallet,
            "equity_usdt": equity, "unrealized_pnl_usdt": unrealized,
            "position": position, "positions": [position] if position else [],
            "orders": deepcopy(self._orders), "fills": deepcopy(self._fills),
            "funding": deepcopy(self._funding), "liquidations": deepcopy(self._liquidations),
            "event_cursor": list(self._cursor), "mark_price": self._mark,
            "index_price": self._index, "realized_pnl_usdt": self._realized,
            "total_fees_usdt": self._fees, "total_funding_usdt": self._funding_total,
            "bankrupt": self._bankrupt,
        }
        result["snapshot_fingerprint"] = _fingerprint(result)
        result["ledger"] = deepcopy(self._ledger)
        return result

    @property
    def snapshot_fingerprint(self) -> str:
        return str(self.snapshot()["snapshot_fingerprint"])

    def storage_state(self) -> dict[str, Any]:
        if self.storage_root is None:
            return {"storage": "in_memory"}
        files: dict[str, Any] = {}
        for path in (self.storage_root / "policy.json", self.storage_root / "ledger.jsonl", self.storage_root / "checkpoint.json"):
            if path.exists():
                files[path.name] = {"bytes": path.stat().st_size, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
            else:
                files[path.name] = {"present": False}
        return {"storage": "local", "root": str(self.storage_root), "files": files}

    def _execute(self, order: DerivativeOrder, event: SyntheticDerivativeMarketEvent) -> dict[str, Any]:
        opening = order.action == OPEN
        base = event.ask if ((order.position_side == LONG) == opening) else event.bid
        slip = base * self.config.slippage_bps_per_side / Decimal("10000")
        fill_price = _q(base + slip if ((order.position_side == LONG) == opening) else base - slip, self.config.price_quantum)
        notional = _q(fill_price * order.quantity * self.config.contract_multiplier, self.config.price_quantum)
        fee_total = _q(notional * self.config.fee_bps_per_side / Decimal("10000"), self.config.price_quantum)
        if not self.config.minimum_notional_usdt <= notional <= self.config.max_notional_usdt:
            raise OrderRejected("risk.notional_limit")
        if opening and order.reduce_only:
            raise OrderRejected("risk.reduce_only")
        signed_target = order.quantity if order.position_side == LONG else -order.quantity
        if not opening:
            signed_target = -order.quantity if order.position_side == LONG else order.quantity
        current = self._position
        if current is None and not opening:
            raise OrderRejected("risk.insufficient_position")
        if not opening and current is not None and ((current.quantity > 0) != (order.position_side == LONG)):
            raise OrderRejected("risk.position_side_mismatch")
        if opening and current is not None and current.quantity * signed_target < 0:
            close_qty = min(abs(current.quantity), abs(signed_target))
            close_fee = _q(fee_total * close_qty / order.quantity, self.config.price_quantum)
            close_pnl = self._close_quantity(current, close_qty, fill_price, close_fee)
            residual = signed_target + (close_qty if current.quantity > 0 else -close_qty)
            if residual == 0:
                return self._record_fill(order, event, fill_price, notional, fee_total, close_qty, close_pnl)
            current = self._position
            signed_target = residual
        elif not opening and current is not None:
            close_pnl = self._close_quantity(current, order.quantity, fill_price, fee_total)
            return self._record_fill(order, event, fill_price, notional, fee_total, order.quantity, close_pnl)
        residual_notional = _q(fill_price * abs(signed_target) * self.config.contract_multiplier, self.config.price_quantum)
        projected_quantity = abs(signed_target)
        if current is not None and current.quantity * signed_target > 0:
            projected_quantity += current.absolute_quantity
        projected_notional = _q(fill_price * projected_quantity * self.config.contract_multiplier, self.config.price_quantum)
        if projected_notional > self.config.max_notional_usdt:
            raise OrderRejected("risk.notional_limit")
        open_fee = _q(residual_notional * self.config.fee_bps_per_side / Decimal("10000"), self.config.price_quantum)
        margin = _q(residual_notional / order.leverage, self.config.price_quantum)
        if self._cash < margin + open_fee:
            raise OrderRejected("risk.insufficient_margin")
        if current is not None and current.quantity * signed_target > 0:
            if current.leverage != order.leverage:
                raise OrderRejected("risk.leverage_mismatch")
            old_qty = abs(current.quantity)
            new_qty = old_qty + abs(signed_target)
            if new_qty > self.config.max_position_quantity:
                raise OrderRejected("risk.position_limit")
            avg = _q((current.entry_price * old_qty + fill_price * abs(signed_target)) / new_qty, self.config.price_quantum)
            self._position = IsolatedPosition(current.quantity + signed_target, avg, current.leverage, current.margin_usdt + margin, current.opened_at_ms)
        else:
            if abs(signed_target) > self.config.max_position_quantity:
                raise OrderRejected("risk.position_limit")
            self._position = IsolatedPosition(signed_target, fill_price, order.leverage, margin, event.event_time_ms)
        self._cash -= margin + open_fee
        self._fees += open_fee
        return self._record_fill(order, event, fill_price, notional, fee_total, order.quantity, Decimal("0"), margin=margin)

    def _close_quantity(self, position: IsolatedPosition, quantity: Decimal, price: Decimal, fee: Decimal) -> Decimal:
        if quantity > position.absolute_quantity:
            raise OrderRejected("risk.insufficient_position")
        released = _q(position.margin_usdt * quantity / position.absolute_quantity, self.config.price_quantum)
        pnl = _q(position.quantity / position.absolute_quantity * (price - position.entry_price) * quantity * self.config.contract_multiplier, self.config.price_quantum)
        if released + pnl < 0:
            raise OrderRejected("risk.position_bankruptcy")
        resulting_cash = self._cash + released + pnl - fee
        if resulting_cash < 0:
            raise OrderRejected("risk.cash_floor")
        self._cash = resulting_cash
        self._realized += pnl
        self._fees += fee
        remaining = position.absolute_quantity - quantity
        if remaining == 0:
            self._position = None
        else:
            signed_remaining = remaining if position.quantity > 0 else -remaining
            self._position = IsolatedPosition(signed_remaining, position.entry_price, position.leverage, position.margin_usdt - released, position.opened_at_ms)
        return pnl

    def _record_fill(self, order: DerivativeOrder, event: SyntheticDerivativeMarketEvent, price: Decimal, notional: Decimal, fee: Decimal, quantity: Decimal, realized: Decimal, *, margin: Decimal = Decimal("0")) -> dict[str, Any]:
        fill = {"fill_id": _fingerprint({"order_id": order.order_id, "event_id": event.event_id})[:24], "order_id": order.order_id, "event_id": event.event_id, "position_side": order.position_side, "action": order.action, "quantity": quantity, "price": price, "notional": notional, "margin": margin, "fee": fee, "realized_pnl": realized}
        self._fills.append(fill)
        return fill

    def _apply_funding(self, event: SyntheticDerivativeMarketEvent) -> list[dict[str, Any]]:
        if self._position is None or event.funding_rate == 0 or event.funding_time_ms is None or event.funding_time_ms in self._funding_times:
            return []
        index_price = _q(event.index_price, self.config.price_quantum)
        payment = _q(-self._position.quantity * index_price * self.config.contract_multiplier * event.funding_rate, self.config.price_quantum)
        self._cash += payment
        self._funding_total += payment
        self._funding_times.add(event.funding_time_ms)
        row = {"event_id": event.event_id, "funding_time_ms": event.funding_time_ms, "position_quantity": self._position.quantity, "index_price": index_price, "rate": event.funding_rate, "payment_usdt": payment}
        self._funding.append(row)
        return [row]

    def _liquidate_if_needed(self, event: SyntheticDerivativeMarketEvent) -> list[dict[str, Any]]:
        position = self._position
        if position is None:
            return []
        pnl = position.unrealized_pnl(event.mark_price, self.config.contract_multiplier)
        equity = self._cash + position.margin_usdt + pnl
        maintenance = _q(abs(position.quantity) * event.mark_price * self.config.contract_multiplier * self.config.maintenance_margin_ratio, self.config.price_quantum)
        if equity > maintenance:
            return []
        liquidation_fee = _q(max(equity, Decimal("0")) * self.config.liquidation_fee_ratio, self.config.price_quantum)
        remaining = max(position.margin_usdt + pnl - liquidation_fee, Decimal("0"))
        self._cash += remaining
        self._realized += max(pnl, -position.margin_usdt)
        self._fees += liquidation_fee
        bankrupt = self._cash + remaining <= 0
        row = {"event_id": event.event_id, "position_quantity": position.quantity, "mark_price": event.mark_price, "maintenance_margin": maintenance, "equity": equity, "liquidation_fee": liquidation_fee, "bankrupt": bankrupt}
        self._liquidations.append(row)
        self._position = None
        self._bankrupt = bankrupt
        return [row]

    def _reject(self, order: DerivativeOrder, code: str, reason: str) -> dict[str, Any]:
        self._order_ids.add(order.order_id)
        row = {"order": order.to_dict(), "order_id": order.order_id, "state": "rejected", "reason_code": code, "reason": reason}
        self._orders.append(row)
        self._append_ledger("order.rejected", row)
        return {"order_id": order.order_id, "state": "rejected", "reason_code": code}

    def _append_ledger(self, kind: str, payload: Mapping[str, Any]) -> None:
        previous = self._ledger[-1]["event_fingerprint"] if self._ledger else "0" * 64
        body = {"schema": SCHEMA + ".ledger-event", "sequence": len(self._ledger) + 1, "kind": kind, "payload": _plain(payload), "previous_event_fingerprint": previous, "snapshot_fingerprint": self._snapshot_fingerprint_without_ledger()}
        body["event_fingerprint"] = _fingerprint(body)
        self._ledger.append(body)
        if self.storage_root is not None:
            with (self.storage_root / "ledger.jsonl").open("a", encoding="utf-8") as handle:
                handle.write(_canonical(body) + "\n")
            checkpoint = {"schema": SCHEMA + ".checkpoint", "snapshot": _plain(self.snapshot_without_ledger()), "state": _plain(self._persisted_state()), "ledger_head": body["event_fingerprint"]}
            (self.storage_root / "checkpoint.json").write_text(_canonical(checkpoint) + "\n", encoding="utf-8")

    def snapshot_without_ledger(self) -> dict[str, Any]:
        snap = self.snapshot()
        snap.pop("ledger", None)
        return snap

    def _snapshot_fingerprint_without_ledger(self) -> str:
        snap = self.snapshot_without_ledger()
        snap.pop("snapshot_fingerprint", None)
        return _fingerprint(snap)

    def _state(self) -> dict[str, Any]:
        return {"cash": self._cash, "position": self._position, "orders": deepcopy(self._orders), "fills": deepcopy(self._fills), "funding": deepcopy(self._funding), "liquidations": deepcopy(self._liquidations), "ledger": deepcopy(self._ledger), "cursor": list(self._cursor), "order_ids": set(self._order_ids), "event_ids": set(self._event_ids), "funding_times": set(self._funding_times), "realized": self._realized, "fees": self._fees, "funding_total": self._funding_total, "mark": self._mark, "index": self._index, "last_event": self._last_event_time_ms, "bankrupt": self._bankrupt, "last_result": deepcopy(self._last_result)}

    def _persisted_state(self) -> dict[str, Any]:
        return {
            "cash": self._cash, "position": self._position.to_dict() if self._position else None,
            "orders": self._orders, "fills": self._fills, "funding": self._funding,
            "liquidations": self._liquidations, "cursor": self._cursor,
            "order_ids": sorted(self._order_ids), "event_ids": sorted(self._event_ids),
            "funding_times": sorted(self._funding_times), "realized": self._realized,
            "fees": self._fees, "funding_total": self._funding_total,
            "mark": self._mark, "index": self._index,
            "last_event": self._last_event_time_ms, "bankrupt": self._bankrupt,
            "last_result": self._last_result,
        }

    def _restore_persisted_state(self, state: Mapping[str, Any]) -> None:
        raw_position = state.get("position")
        self._cash = _decimal(state["cash"], "cash", nonnegative=True)
        self._position = None if raw_position is None else IsolatedPosition(
            _decimal(raw_position["quantity"], "quantity"),
            _decimal(raw_position["entry_price"], "entry_price", positive=True),
            _decimal(raw_position["leverage"], "leverage", positive=True),
            _decimal(raw_position["margin_usdt"], "margin_usdt", positive=True),
            int(raw_position["opened_at_ms"]),
        )
        self._orders = []
        for raw_row in state.get("orders", []):
            row = deepcopy(raw_row)
            row["order"] = self._order_from_dict(row["order"]).to_dict()
            self._orders.append(row)
        self._fills = []
        for raw_fill in state.get("fills", []):
            fill = deepcopy(raw_fill)
            for name in ("quantity", "price", "notional", "margin", "fee", "realized_pnl"):
                if name in fill:
                    fill[name] = _decimal(fill[name], name)
            self._fills.append(fill)
        self._funding, self._liquidations = deepcopy(list(state.get("funding", []))), deepcopy(list(state.get("liquidations", [])))
        for row in self._funding:
            for name in ("position_quantity", "index_price", "rate", "payment_usdt"):
                if name in row:
                    row[name] = _decimal(row[name], name)
        for row in self._liquidations:
            for name in ("position_quantity", "mark_price", "maintenance_margin", "equity", "liquidation_fee"):
                if name in row:
                    row[name] = _decimal(row[name], name)
        self._cursor = list(state.get("cursor", []))
        self._order_ids, self._event_ids = set(state.get("order_ids", [])), set(state.get("event_ids", []))
        self._funding_times = {int(value) for value in state.get("funding_times", [])}
        self._realized = _decimal(state.get("realized", "0"), "realized")
        self._fees = _decimal(state.get("fees", "0"), "fees", nonnegative=True)
        self._funding_total = _decimal(state.get("funding_total", "0"), "funding_total")
        self._mark = _decimal(state.get("mark", "0"), "mark", nonnegative=True)
        self._index = _decimal(state.get("index", "0"), "index", nonnegative=True)
        self._last_event_time_ms = state.get("last_event")
        self._bankrupt = bool(state.get("bankrupt", False))
        self._last_result = deepcopy(state.get("last_result"))
        self._validate_restored_state()

    def _restore(self, state: Mapping[str, Any]) -> None:
        self._cash, self._position = state["cash"], state["position"]
        self._orders, self._fills, self._funding, self._liquidations, self._ledger = deepcopy(state["orders"]), deepcopy(state["fills"]), deepcopy(state["funding"]), deepcopy(state["liquidations"]), deepcopy(state["ledger"])
        self._cursor, self._order_ids, self._event_ids, self._funding_times = list(state["cursor"]), set(state["order_ids"]), set(state["event_ids"]), set(state["funding_times"])
        self._realized, self._fees, self._funding_total, self._mark, self._index, self._last_event_time_ms, self._bankrupt, self._last_result = state["realized"], state["fees"], state["funding_total"], state["mark"], state["index"], state["last_event"], state["bankrupt"], deepcopy(state["last_result"])

    def _validate_restored_state(self) -> None:
        if self._cash < 0 or self._fees < 0:
            raise DerivativesError("restored cash or fees are invalid")
        if any(not isinstance(row, Mapping) for row in self._orders):
            raise DerivativesError("restored order row is invalid")
        if len(self._orders) != len(self._order_ids) or {row.get("order_id") for row in self._orders} != self._order_ids:
            raise DerivativesError("restored order identity set is invalid")
        allowed_states = {"open", "filled", "rejected"}
        for row in self._orders:
            if not isinstance(row, Mapping) or row.get("state") not in allowed_states:
                raise DerivativesError("restored order state is invalid")
            order_payload = row.get("order")
            if not isinstance(order_payload, Mapping) or row.get("order_id") != order_payload.get("order_id"):
                raise DerivativesError("restored order identity is invalid")
        if len(self._cursor) != len(self._event_ids) or set(self._cursor) != self._event_ids:
            raise DerivativesError("restored event cursor is invalid")
        if any(not isinstance(item, str) or not item for item in self._cursor):
            raise DerivativesError("restored event cursor contains an invalid id")
        if any(not isinstance(item, int) or item < 0 for item in self._funding_times):
            raise DerivativesError("restored funding timestamp is invalid")
        if self._position is not None:
            if self._position.absolute_quantity > self.config.max_position_quantity:
                raise DerivativesError("restored position exceeds quantity policy")
            if not Decimal("1") <= self._position.leverage <= self.config.max_leverage:
                raise DerivativesError("restored position leverage is invalid")
            if self._position.margin_usdt <= 0:
                raise DerivativesError("restored position margin is invalid")
        if self._bankrupt and self._position is not None:
            raise DerivativesError("bankrupt state cannot retain a position")
        if self._last_event_time_ms is not None and (not isinstance(self._last_event_time_ms, int) or self._last_event_time_ms < 0):
            raise DerivativesError("restored last event time is invalid")

    @staticmethod
    def _order_from_dict(payload: Mapping[str, Any]) -> DerivativeOrder:
        return DerivativeOrder(payload["order_id"], payload["position_side"], payload["action"], _decimal(payload["quantity"], "quantity", positive=True), _decimal(payload["leverage"], "leverage", positive=True), int(payload["submitted_at_ms"]), payload["client_reference"], payload.get("order_type", MARKET), bool(payload.get("synthetic_only", True)), payload.get("order_fingerprint", ""), bool(payload.get("reduce_only", False)))

    @classmethod
    def recover(cls, storage_root: str | Path, config: DerivativesVenueConfig | None = None) -> "DerivativesPaperVenue":
        venue = cls(config, storage_root=storage_root)
        ledger_path = venue.storage_root / "ledger.jsonl"  # type: ignore[union-attr]
        if not ledger_path.exists():
            return venue
        records = [json.loads(line) for line in ledger_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        previous = "0" * 64
        for index, record in enumerate(records, 1):
            if (
                not isinstance(record, Mapping)
                or record.get("schema") != SCHEMA + ".ledger-event"
                or not isinstance(record.get("kind"), str)
                or record.get("kind") not in {"order.accepted", "order.rejected", "market.processed"}
                or not isinstance(record.get("payload"), Mapping)
                or not isinstance(record.get("snapshot_fingerprint"), str)
                or not isinstance(record.get("previous_event_fingerprint"), str)
                or not isinstance(record.get("event_fingerprint"), str)
                or isinstance(record.get("sequence"), bool)
                or not isinstance(record.get("sequence"), int)
                or record.get("sequence") != index
                or record.get("previous_event_fingerprint") != previous
            ):
                raise DerivativesError("derivatives ledger fingerprint chain is invalid")
            expected = _fingerprint({key: record[key] for key in record if key != "event_fingerprint"})
            if record.get("event_fingerprint") != expected:
                raise DerivativesError("derivatives ledger fingerprint chain is invalid")
            previous = record["event_fingerprint"]
        venue._ledger = records
        checkpoint_path = venue.storage_root / "checkpoint.json"  # type: ignore[union-attr]
        if not checkpoint_path.exists():
            raise DerivativesError("derivatives checkpoint is missing")
        checkpoint = json.loads(checkpoint_path.read_text(encoding="utf-8"))
        if not isinstance(checkpoint, Mapping) or checkpoint.get("schema") != SCHEMA + ".checkpoint" or checkpoint.get("ledger_head") != previous:
            raise DerivativesError("derivatives checkpoint is stale")
        snapshot = checkpoint.get("snapshot")
        state = checkpoint.get("state")
        required_state = {"cash", "position", "orders", "fills", "funding", "liquidations", "cursor", "order_ids", "event_ids", "funding_times", "realized", "fees", "funding_total", "mark", "index", "last_event", "bankrupt", "last_result"}
        if (
            not isinstance(snapshot, Mapping)
            or snapshot.get("schema") != SCHEMA + ".snapshot"
            or not isinstance(state, Mapping)
            or not required_state.issubset(state)
        ):
            raise DerivativesError("derivatives checkpoint snapshot is malformed")
        expected_snapshot = snapshot.get("snapshot_fingerprint")
        actual_snapshot = dict(snapshot)
        actual_snapshot.pop("snapshot_fingerprint", None)
        actual_snapshot.pop("ledger", None)
        if expected_snapshot != _fingerprint(actual_snapshot):
            raise DerivativesError("derivatives checkpoint snapshot fingerprint is invalid")
            if records and snapshot.get("snapshot_fingerprint") != records[-1].get("snapshot_fingerprint"):
                raise DerivativesError("derivatives checkpoint snapshot is not the ledger result")
        venue._restore_persisted_state(state)
        if _canonical(venue.snapshot_without_ledger()) != _canonical(snapshot):
            raise DerivativesError("derivatives checkpoint state does not match snapshot")
        return venue


def replay_derivatives(config: DerivativesVenueConfig, events: Sequence[SyntheticDerivativeMarketEvent], orders: Sequence[DerivativeOrder]) -> dict[str, Any]:
    venue = DerivativesPaperVenue(config)
    ordered_orders = sorted(orders, key=lambda item: (item.submitted_at_ms, item.order_id))
    index = 0
    for event in events:
        while index < len(ordered_orders) and ordered_orders[index].submitted_at_ms <= event.event_time_ms:
            venue.submit_order(ordered_orders[index])
            index += 1
        venue.process_event(event)
    while index < len(ordered_orders):
        venue.submit_order(ordered_orders[index])
        index += 1
    return venue.snapshot()


def verify_deterministic_replay(first: Mapping[str, Any], second: Mapping[str, Any]) -> bool:
    return _canonical(first) == _canonical(second)


__all__ = [
    "SCHEMA", "SYMBOL", "CONTRACT", "LONG", "SHORT", "OPEN", "CLOSE", "MARKET",
    "DerivativesError", "InvalidMarketEvent", "InvalidOrder", "OrderRejected",
    "DerivativesVenueConfig", "SyntheticDerivativeMarketEvent", "DerivativeOrder",
    "IsolatedPosition", "DerivativesPaperVenue", "replay_derivatives", "verify_deterministic_replay",
]
