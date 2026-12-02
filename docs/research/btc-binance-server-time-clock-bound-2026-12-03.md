# Binance server time is not a BTC receipt-time qualification

**Checked:** 2026-12-03  
**Scope:** prospective BTCUSDT receipt timing under ADR-0057

The Binance Spot REST documentation exposes a public `GET /api/v3/time`
endpoint. A request/response bracket could estimate the offset between the
local wall clock and the timestamp returned by Binance. That estimate would
still be a diagnostic only:

- it does not establish the UTC accuracy of Binance's server clock;
- it does not measure or bound asymmetric request and response delay;
- it does not provide a continuous holdover, freshness, suspend/resume, or
  clock-step invalidation rule for later candle receipts; and
- it cannot turn a single remote timestamp into the end-to-end UTC bound
  required by ADR-0057.

The Market OS connector therefore keeps `/api/v3/time` outside its allowlist,
and the realtime capture path continues to record `clock_error_bound_ms: null`
unless a separately qualified local time source supplies a defensible bound.
No Binance request, BTC capture, Jev request, or configuration mutation was
made for this review.

Reference: [Binance Spot REST general information](https://developers.binance.com/en/docs/products/spot/rest-api).
