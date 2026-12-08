# ADR-0062: B5 Paper Derivatives Boundary

- **Status:** Accepted for local paper implementation
- **Date:** 2026-12-07
- **Scope:** BTCUSDT USDT-margined perpetual simulator; isolated margin; long and short

## Context

The existing B4 implementation deliberately supports synthetic BTCUSDT Spot
and long-only inventory. It has no leverage, margin, funding, liquidation, or
short position semantics. The project now needs a crypto-investor research
surface that can test both directions and bounded leverage while preserving the
paper-only boundary.

The existing Spot contract must stay stable. A derivative simulator needs its
own accounting, event identities, ledger, risk model, and recovery evidence.
The requirements called out in `JEV_PROCESSING.md` include mark/index prices,
funding, initial and maintenance margin, isolated/cross mode, liquidation and
bankruptcy, fees/slippage, position mode, short inventory, oracle outages,
leverage caps, margin-call timing, and a dedicated paper ledger.

## Decision

1. Add B5 as a separate `market-os.b5-derivatives@v1` paper contract. Do not
   widen B4 Spot schemas or make the existing virtual Spot venue accept short
   or leveraged orders.
2. Start with one synthetic BTCUSDT USDT-margined perpetual and isolated
   margin. Cross margin, portfolio margin, dated expiry, options, and multiple
   collateral assets remain out of scope.
3. Cap leverage at `5x` in the baseline policy. Require explicit maximum
   notional, maintenance-margin rate, fees, slippage, precision, and
   non-negative cash accounting. Loss/drawdown windows remain a future policy
   extension until their measurement window and enforcement point are pinned.
4. Represent one-way positions as signed quantities. Positive is long and
   negative is short. `reduce_only` may reduce or close but cannot increase or
   create exposure. A non-reduce order may flip only under the pinned policy.
5. Require synthetic mark, index, bid, ask, last, funding rate, and funding
   timestamps. Validate positive prices, bounded basis, monotonic event time,
   and duplicate funding rejection before accounting.
6. Use Decimal accounting, adverse slippage, explicit fees, deterministic
   funding, maintenance-margin checks, terminal liquidation, and explicit
   bankruptcy outcome. Do not model ADL, insurance funds, or socialized loss.
7. Persist an append-only B5 ledger and checkpoint with canonical fingerprints.
   Recovery and replay must verify the complete chain before mutation. The
   demonstration wallet is `1,000 USDT` paper notional only.
8. Keep hosted Jev connectivity-only. Jev may be recorded as advisory evidence,
   but it cannot approve, size, leverage, open, close, or liquidate a position;
   no BTC packet or order context may leave the local store.

## Consequences

- Researchers can exercise long, short, funding, leverage, and liquidation
  scenarios without touching an exchange or altering the Spot experiment.
- B5 evidence is comparable and replayable because all oracle and funding
  inputs are explicit synthetic events.
- The simulator does not claim exchange matching, oracle quality, liquidation
  fairness, or real-market profitability. Any future connected or production
  path requires a new contract, provider boundary, authentication, and review.
- Existing B4 Spot tests and artifacts retain their original semantics. A B5
  test failure cannot be hidden by weakening a Spot invariant.

## References

- [B5 paper derivatives contract](../B5-PAPER-DERIVATIVES-CONTRACT.md)
- [B4.1 Spot portfolio contract](../B4.1-PAPER-PORTFOLIO-VIRTUAL-BROKER-CONTRACT.md)
- [B4 local slice closeout](../B4-LOCAL-SLICE-CLOSEOUT-REPORT.md)
- [ADR-0022: B3.1 Spot-only freeze](ADR-0022-b3-1-decision-freeze.md)
- [ADR-0058: Jev connectivity-only](ADR-0058-btc-jev-connectivity-only-local-assessor.md)
