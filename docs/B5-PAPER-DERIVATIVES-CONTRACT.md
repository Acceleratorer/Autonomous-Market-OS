# B5 Paper Derivatives Contract

**Status:** Implementation baseline for the local paper-only derivatives slice
**Date:** 2026-12-07
**Scope:** BTCUSDT USDT-margined perpetual, isolated margin, long and short

## 1. Purpose and boundary

B5 adds a separate paper derivatives boundary beside the existing B4 Spot
portfolio. It is a deterministic local simulator for research and paper
experiments. It is not an exchange adapter, broker connection, or execution
claim.

- Instrument: one synthetic `BTCUSDT` USDT-margined perpetual contract.
- Position mode: one-way signed position; positive quantity is long and
  negative quantity is short.
- Margin mode: isolated margin only. Cross margin, portfolio margin, and
  multi-asset collateral are out of scope.
- Leverage: an explicit integer cap, at most `5x` for the B5 baseline.
- Wallet: USDT cash only, with an explicit initial balance. The reference
  demonstration uses `1,000 USDT`.
- Inputs: bounded synthetic market events. No provider transport, credentials,
  exchange account, or live order route is permitted.
- Outputs: local orders, fills, position snapshots, funding records, risk
  outcomes, liquidation outcomes, append-only ledger, checkpoint, and replay
  evidence.

B4 remains the approved BTCUSDT Spot, long-only boundary. B5 does not change
B4 schemas or make the existing Spot venue accept derivatives.

## 2. Contract identities

The following identities are internal Market OS schemas and are not exchange
wire schemas:

| Artifact | Identity | Meaning |
|---|---|---|
| Contract | `market-os.b5-derivatives@v1` | Versioned paper derivatives policy and identity |
| Event | `market-os.b5-derivatives@v1.market-event` | One ordered market, funding, order, risk, or liquidation fact |
| Order | `market-os.b5-derivatives@v1.order` | Synthetic market command |
| Fill | `market-os.b5-derivatives@v1.fill` | Deterministic simulated execution |
| Position | `market-os.b5-derivatives@v1.position` | Signed quantity, entry, margin, and PnL |
| Snapshot | `market-os.b5-derivatives@v1.snapshot` | Reduced state and replay cursor |

Every persisted artifact carries a canonical fingerprint. The ledger is
append-only and chained by sequence, previous event fingerprint, and resulting
snapshot fingerprint.

## 3. Market and oracle event

Each event has a synthetic-only source identity, strictly increasing event time,
and:

- bid, ask, and last prices;
- index price and mark price;
- funding rate and funding timestamp, when a funding event is due;
- a bounded basis between mark and index; and
- an event fingerprint.

All prices must be finite and positive. The simulator rejects a missing,
non-monotonic, or out-of-bound index/mark event. A stale or duplicated funding
timestamp cannot charge or credit funding twice. Mark and index inputs are
fixtures, not a claim that the simulator reproduces an exchange oracle.

## 4. Accounting

All accounting uses `Decimal` with a pinned price and quantity precision.

For contract multiplier `M` and signed quantity `q`:

- notional is `abs(q) * price * M`;
- wallet balance is initial cash plus realized PnL minus fees plus funding;
- unrealized PnL is `q * (mark - entry) * M`;
- equity is wallet balance plus unrealized PnL;
- initial margin is `notional / leverage`; and
- maintenance margin is `notional_at_mark * maintenance_margin_rate`.

Opening and reducing orders use adverse slippage and configured maker/taker
fees. A reducing order realizes PnL against the existing entry. A non-reduce
order may close and then flip the signed position only when the policy allows
it. `reduce_only` commands cannot increase exposure or create a position.

## 5. Funding

Funding is applied at the explicit event timestamp. The baseline convention is

`funding_payment = -signed_quantity * index_price * M * funding_rate`.

Thus a positive funding rate debits longs and credits shorts. Each funding
record contains the rate, index, timestamp, position quantity, payment, and
fingerprint. Replaying the same funding event is idempotent and produces no
second payment.

## 6. Risk, margin, and liquidation

Initial margin is derived from notional and leverage. The policy sets numeric
values for maintenance margin, maximum leverage, maximum notional, maximum
position, fees, slippage, price precision, quantity precision, and
non-negative cash accounting. Loss and drawdown windows are not part of this
B5 baseline and remain a follow-up risk-policy extension.

Before acceptance and again at fill/mark time, Market OS checks:

1. synthetic identity, schema, timestamp, precision, and price validity;
2. order identity/idempotency and exact command fingerprints;
3. projected notional and leverage cap;
4. available isolated margin and non-negative cash;
5. position limits; and
6. liquidation state after funding, fills, and mark updates.

The standalone B5 venue has no network mutation surface. Owner approval can be
added at a future local command boundary; it is not inferred from Jev output or
from a paper order itself.

When equity is at or below maintenance margin, the position enters a terminal
liquidation path. The simulator records the mark, maintenance requirement,
equity, liquidation fee, remaining wallet balance, and any bankruptcy outcome.
Liquidation is deterministic and fail-closed. B5 has no auto-deleveraging,
insurance fund, socialized loss, or cross-account transfer model.

## 7. Persistence and replay

The B5 store is local-only and contains genesis, policy, append-only JSONL
ledger, checkpoint, and evidence report. Recovery validates schema versions,
sequence continuity, event ordering, idempotency uniqueness, all fingerprints,
position/margin invariants, and checkpoint equivalence before enabling mutation.

Replay uses only the selected store and ordered synthetic events. It never
consults a network, provider, wall clock, mutable external file, or model.
Repeated replay of the same inputs and policy must produce identical snapshot
and replay fingerprints.

## 8. Jev and strategy relationship

Hosted Jev remains connectivity-only under [ADR-0058](decisions/ADR-0058-btc-jev-connectivity-only-local-assessor.md).
No BTC packet, position context, order, or ledger is sent to Jev. A Jev result
may be recorded as advisory evidence for a paper experiment, but it cannot
approve, size, leverage, open, close, or liquidate a position. Market OS owns
math, probability, calibration, stability, signal fusion, risk, margin, and
paper execution.

## 9. Acceptance matrix

The B5 implementation is not complete until focused evidence covers:

- $1,000 wallet with bounded 1x-5x leverage;
- long open/close and short open/close;
- reduce-only behavior and controlled position flips;
- notional, margin, non-negative cash, and inventory rejection;
- fees, slippage, mark/index basis validation, and funding debit/credit;
- duplicate funding and command idempotency;
- maintenance-margin breach, deterministic liquidation, and bankruptcy;
- monotonic event time, malformed/tampered ledger, recovery, and replay;
- no provider, credential, network, live-order, or Jev packet egress fields;
- a persisted $1,000 paper demonstration with a report and fingerprints.

## 10. Non-goals

B5 does not provide real trading, exchange connectivity, account balances,
withdrawals, cross margin, portfolio margin, options, dated futures expiry,
loss or drawdown windows, ADL, insurance funds, socialized losses, production
deployment, or a claim that synthetic fills match a venue.

## References

- [B5 venue implementation](../market_os/derivatives_paper_venue.py)
- [B5 paper demonstration](../scripts/run_b5_paper_demo.py)
- [B5 demo evidence](evidence/b5-paper-demo-2026-12-08.json)
- [B4.1 Spot portfolio contract](B4.1-PAPER-PORTFOLIO-VIRTUAL-BROKER-CONTRACT.md)
- [B4 local slice closeout](B4-LOCAL-SLICE-CLOSEOUT-REPORT.md)
- [JEV processing and derivatives requirements](../JEV_PROCESSING.md#13-spot-first-policy-and-separate-perpetual-requirements)
- [ADR-0058: Jev connectivity-only](decisions/ADR-0058-btc-jev-connectivity-only-local-assessor.md)
- [ADR-0062: B5 paper derivatives boundary](decisions/ADR-0062-b5-paper-derivatives-boundary.md)
