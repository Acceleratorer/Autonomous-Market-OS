# Goal prompt for the next implementation chat

Continue Autonomous-Market-OS from the live repository state. Read
`docs/PROJECT-CONTEXT.md`, `docs/NEXT-WORK-HANDOFF.md`, `STRUCTURE.md`,
`docs/ROADMAP.md`, `docs/PHASES.md`, the B2/B3/B3.1 contracts and evidence,
and `git status` before editing. Repository history and generated graph data
may lag the live worktree, so verify their checkpoints before relying on them.

## Product north star

Quantitative math and probability are the core. Market OS owns data quality,
stability, calibration, deterministic fusion, signal policy, risk, and paper
execution. Jev adds advisory evidence support, contradiction detection, and
abstention; Jev assessment probabilities are not BTC-return probabilities and
never grant execution or risk authority.

## Current baseline

- U6.4-D signed-artifact installer preflight and U6.4-E offline install
  simulation are complete. E publishes through a staging directory and one
  rename, resets mutable storage, and revalidates the copied artifact. Neither
  registers a service nor bundles Python.
- U7-A through U7-O evidence and evaluation products are complete.
- U8-A and U8-B readiness packs remain gated. U8-C records the owner's
  accepted permanent paper-only decision. Do not reopen connected or live
  work without a new explicit owner decision and complete U8 review.
- The product boundary remains local, private, paper-only, read-only, and
  offline. Synthetic fixtures cover product contracts; the approved BTC
  archive is limited to retrospective diagnostics. Credentials, BTC-packet
  egress, mutation routes, public listeners, and live execution remain
  disabled.
- The latest documented full-suite result is `659 passed, 0 failed, 7
  skipped` on U8-B commit `db8c8dd`. Do not describe that as a full-suite run
  on later commits. U6.4-D/E have their own local evidence and focused test
  coverage; inspect those artifacts before making verification claims.
- U6.4-F is now an accepted implementation scope: signed portable tar.gz,
  per-user/no-elevation installation, CI-frozen CPython 3.11.x, preserved
  mutable state, manual rollback, and no native service. Read
  `docs/NEXT-WORK-HANDOFF.md` and verify the local slice before extending CI.
- The English Understand graph is a committed shared artifact at
  `.ua/knowledge-graph.json`. Check its analyzed commit and project-scoped
  freshness before relying on it; refresh it after meaningful source,
  architecture, or contributor-facing documentation changes. See
  [COLLABORATION-WORKFLOW.md](COLLABORATION-WORKFLOW.md) and
  [UNDERSTAND-GRAPH.md](UNDERSTAND-GRAPH.md) for the team workflow.
- U6.4-F is merged under accepted ADR-0055: portable signed install,
  embedded-runtime identity, state preservation, rollback, uninstall retention,
  and evidence rendering. Hosted Windows/Linux evidence is complete and
  retained in `docs/evidence/u6-4-f-hosted-installation.json`.
- U7-P is complete and remains a local regression gate. It regenerates U7-N/J/K/L
  twice and compares the results with committed U7-O evidence.
- B2/B3 math-first contracts and the fixture-only B3.1 assessment
  contract/normalizer already exist. The synthetic B1 fixture still yields
  zero leakage-safe labeled samples, so its B2/B3 metrics remain unavailable.
  Separately, the approved archive has a verified retrospective B2 run with
  43,190 labeled rows, chronological train/calibration/test splits, three
  numerical baselines, and a six-day test diagnostic. These results do not
  establish point-in-time performance, stable edge, profitability, or Jev
  value. See `docs/B2-BTC-FEATURES-BASELINES-REPORT.md` and
  `docs/NEXT-WORK-HANDOFF.md`.
- The approved B1 Binance Vision archive is complete and stored locally: 30
  daily archives, 43,200 canonical candles, 60 HTTPS requests, and no gaps.
  Do not extend acquisition without new date-bound approval. Its retrospective
  receipt still cannot qualify evidence for the earlier B2 decisions.
- Jev is hosted-only in the public TypeSafe release; no official local Jev
  weights or runtime were found. TypeSafe Support confirmed on 2026-11-29 that
  Jev is currently available only through the hosted API and that no
  on-premises, VPC, or local package can run without calls to TypeSafe
  services. ADR-0058 keeps BTC packet content local with separately identified
  Qwen. The current public Master Customer Agreement raises a restriction on
  developing similar products using TypeSafe Services or outputs; check any
  account-specific agreement or obtain written clearance before expanding the
  local assessor. TypeSafeAI/Qyvos describes a separate Julia-1-based model
  trained on Open-Jev data; it is not Jev and does not establish Jev weights or
  local rights. Keep the vendor response in
  `docs/research/typesafe-jev-local-runtime-vendor-response-2026-11-29.md`.
  Do not use hosted Jev outputs to train, tune, or evaluate a substitute.
- The Windows CPython 3.11.18 runtime is installed locally. Historical health
  and denial probes from 2026-11-25 do not prove the current boundary: on
  2026-11-27, a direct TCP connection from the pinned Python to `1.1.1.1:443`
  completed even though ActiveStore metadata reported its outbound block rule as
  enforced. An initial PR draft repeated that probe at runtime; it was removed
  because a failed boundary could let the check itself send an outbound TCP
  handshake. The current branch fails closed with
  `active_store_policy_does_not_prove_runtime_egress_denial` and does not open a
  socket. The read-only WFP filter diagnostic still needs an accepted UAC
  prompt. `llama-server` behavior is not independently verified, and Linux
  target-host isolation remains unverified; WSL is not installed on the
  workstation.
- On 2026-11-30, the Windows AppContainer local assessor completed a synthetic
  end-to-end run after removing a redundant per-completion model rehash and
  fixing truncated `llama-cli` prompt framing. The typed Qwen result persisted
  and replayed with zero network/provider requests; details are in
  `docs/research/btc-local-assessor-production-fix-2026-11-30.md`. This closes
  the Windows synthetic backend check, but Linux isolation, real-market
  evidence, calibration, and deployment readiness remain open.
- On 2026-11-30, hosted Jev smoke #7 was run through the bounded synthetic
  connectivity seam using the saved `TYPESAFE_API_KEY`. The request was valid,
  paper-only, one request with zero retries, and replayed locally with zero
  network/provider requests. Evidence is in
  `docs/evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-7.json`.
  This is hosted connectivity evidence only; it does not qualify a BTC packet,
  establish local Jev, or relax the local-backend-before-deployment gate.
- On 2026-11-30, hosted Jev smoke #8 was run through the same bounded
  connectivity seam using the saved `TYPESAFE_API_KEY`. It was one valid
  `jev-1.14.0` request with zero retries, 544 ms latency, and the exact
  `$0.05` estimate guard; its immediate replay returned zero network and
  provider requests. Evidence is in
  `docs/evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-8.json`.
  This is hosted connectivity evidence only and does not establish local Jev,
  qualify a BTC packet, or relax the requirement to complete and verify the
  local backend before deployment.
- The deployment wrapper now makes the local-backend-before-deployment rule a
  runtime guard. Default `production` mode fails before child-process creation
  unless the committed gate reports authentic local Jev, a closed gate, and
  `deployment_ready: true`; bounded lifecycle probes use explicit `preflight`
  mode and remain non-production. Evidence is in
  `docs/evidence/btc-deployment-local-backend-gate-guard-2026-11-30.json`.
- A fresh pinned CPython 3.11.18 Windows rerun of the synthetic local assessor
  completed in 75.7 seconds. Health reported the local Qwen identity, zero
  AppContainer network capabilities, and enforced 25% CPU/6 GiB Job Object
  limits; the typed assessment abstained and remained ineligible for Market OS
  fusion and paper decisions. Replay verified zero network and inference calls.
  Evidence is in
  `docs/evidence/btc-local-assessor-current-synthetic-assessment-followup-2026-11-30.json`.
  This closes a current Windows synthetic rerun check only; Linux target
  isolation, real-market packets, calibration, authentic local Jev, and
  deployment readiness remain open.

- On 2026-11-30, the pinned CPython 3.11.18 Windows runtime was invoked
  correctly for a fresh synthetic local-assessor rerun. Health was `healthy`
  with zero AppContainer network capabilities and enforced 25% CPU/6 GiB Job
  Object limits. Run `e672c063c2409dedbf771310295b451c` completed in 69.2 s,
  returned typed support `unsupported`/`supported`, agreement
  `contradiction`/`agreement`, and packet-level `abstained`; replay verified
  zero network requests and zero inference calls. Evidence is in
  `docs/evidence/btc-local-assessor-current-synthetic-assessment-rerun-2026-11-30.json`.
  This is Windows synthetic evidence only; Qwen is not Jev and Linux target
  isolation, prospective packets, calibration, authentic local Jev, and
  deployment readiness remain open.

## Objective

Continue from the live `main` state; U6.4-F and U7-P are closed. Prioritize the
BTC quantitative line: B2 math/probability first, Market OS-owned stability,
calibration and risk, and Jev as an advisory evidence evaluator. The existing
archive run is retrospective. The next meaningful evaluation requires
prospective, time-aligned history with recorded receipt and a qualified UTC
error bound, plus eligible packets for B3.1. Until those gates are met, retain
the B2 results as retrospective diagnostics and leave the B3.1/Jev comparison
unrun. TypeSafe Support has now confirmed that the current offering is hosted
only, so the next implementation order is to finish and verify the local
backend completely before any deployment work. Owner-approved hosted API smoke
tests may run before that gate through the bounded synthetic paper-only
connectivity seam, but they are connectivity evidence only. The local gate
includes the pinned model/runtime identity, artifact checks, durable persistence
and replay, resource limits, health and egress checks, and typed
failure/abstention behavior. Hosted Jev does not receive BTC packets and does
not replace the local backend. Reopen local Jev only if TypeSafe later supplies
a new written local-use offer and a vendor-authenticated runtime/weight
manifest.

The current owner instruction adds an explicit sequencing gate: hosted Jev API
calls may be used now only for bounded synthetic connectivity tests through the
existing paper-only seam. The production path must still finish the local
backend completely before deployment. That local gate includes pinned
runtime/model identity, artifact integrity, durable persistence and replay,
bounded resources, health and egress checks, and typed failure/abstention
behavior. A hosted Jev response never qualifies a BTC packet and never
substitutes for the local backend.

The latest owner instruction makes this sequencing a completion requirement:
continue using hosted Jev only to test the bounded synthetic API seam, while
finishing the local backend end to end before treating the system as production
ready. The local gate must close with the pinned runtime/model identity,
artifact integrity, durable persistence and replay, resource limits, health and
egress checks, typed failure/abstention behavior, and a supported target-host
isolation result. Until every item is evidenced, keep deployment and hosted
BTC-packet assessment closed and keep Market OS authoritative for all
quantitative decisions.

- On 2026-11-30, hosted Jev smoke #9 was run through the same bounded
  synthetic connectivity seam using the saved `TYPESAFE_API_KEY`. It was one
  valid `jev-1.14.0` request with zero retries, 845 ms latency, and the exact
  `$0.05` estimate guard; its immediate replay returned zero network and
  provider requests. Evidence is in
  `docs/evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-9.json`.
  This remains hosted connectivity evidence only and does not establish local
  Jev, qualify a BTC packet, or relax the local-backend-before-deployment gate.
- On 2026-11-30, hosted Jev smoke #10 was run through the same bounded
  synthetic connectivity seam using the saved `TYPESAFE_API_KEY`. It was one
  valid `jev-1.14.0` request with zero retries and a valid response; its local
  replay returned zero network and provider requests. Evidence is in
  `docs/evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-10.json`.
  This remains hosted connectivity evidence only and does not establish local
  Jev, qualify a BTC packet, or relax the local-backend-before-deployment gate.
- On 2026-11-30, hosted Jev smoke #12 was attempted through the same bounded
  synthetic connectivity seam using the saved `TYPESAFE_API_KEY`. It used one
  request, zero retries, paper-only mode, and the exact `$0.05` estimate guard,
  but no provider response was received and the adapter recorded a typed
  `transport` failure. Its immutable local replay returned zero network and
  provider requests. Evidence is in
  `docs/evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-12.json`.
  This is a connectivity failure record only; it does not establish local Jev,
  qualify a BTC packet, or relax the local-backend-before-deployment gate.
- On 2026-11-30, hosted Jev smoke #13 retried the same bounded synthetic
  connectivity seam with the saved `TYPESAFE_API_KEY`. It used one request,
  zero retries, paper-only mode, and the exact `$0.05` estimate guard, but no
  provider response was received and the adapter again recorded a typed
  `transport` failure. Its immutable local replay returned zero network and
  provider requests. Evidence is in
  `docs/evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-13.json`.
  This is bounded connectivity-failure evidence only; it does not establish
  local Jev, qualify a BTC packet, or relax the local-backend-before-deployment
  gate.
- On 2026-11-30, hosted Jev smoke #14 succeeded when run through the system
  Python connectivity runtime. The pinned local-assessor CPython remains
  outbound-blocked by its Windows firewall rule and was not modified. The
  request used one call, zero retries, paper-only mode, and the exact `$0.05`
  estimate guard; TypeSafe returned a valid `jev-1.14.0` response after 433 ms.
  Local replay returned zero network and provider requests. Evidence is in
  `docs/evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-14.json`.
  This confirms hosted connectivity only; it does not establish local Jev,
  qualify a BTC packet, or relax the local-backend-before-deployment gate.
- On 2026-11-30, the owner-requested hosted Jev smoke #15 succeeded through
  the system Python 3.12 connectivity runtime. It used one synthetic
  `jev-1.14.0` request, zero retries, paper-only mode, and the exact `$0.05`
  estimate guard; TypeSafe returned a valid response after 465 ms. Local
  replay returned zero network and provider requests. Evidence is in
  `docs/evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-15.json`.
  This is hosted connectivity evidence only. It does not send BTC or MiniRAG
  context, establish local Jev, or relax the requirement to finish and verify
  the local backend completely before production deployment.
- On 2026-11-30, the pinned Windows local Qwen assessor completed a fresh
  synthetic B3.1 packet run. It returned typed support and contradiction labels
  plus packet abstention, remained advisory-only and ineligible for Market OS
  fusion or paper decisions, and replayed with zero network requests and zero
  inference calls. Evidence is in
  `docs/evidence/btc-local-assessor-current-synthetic-assessment-continuation-2026-11-30.json`.
  This verifies another Windows synthetic local-assessor run only; Qwen is not
  Jev, and Linux isolation, authentic local Jev, prospective market packets,
  calibration, and deployment readiness remain open.
- The shared service startup seam now carries the local-backend gate through
  `market_os.cli`, `apps.gateway`, and `market_os.api.serve`. Production is the
  default and fails before listener/process startup while the gate is open;
  deployment probes pass explicit `preflight` mode.
The current owner sequencing is a hard gate: hosted synthetic Jev API smoke may
be called now for bounded connectivity and replay evidence, while every
deployment step and hosted packet-assessment path stays closed until the local
backend is complete and verified end to end.
The local gate must cover pinned runtime/model identity, artifact integrity,
durable persistence and replay, bounded resources, health and egress checks,
and typed failure/abstention behavior. This order does not promote hosted Jev
to a BTC assessor or change the local Qwen identity.

## Execution rules

1. Inspect live Git state and the B1/B2/B3/B3.1 modules, contracts, evidence,
   `JEV_PROCESSING.md`, ADR-0015/0019/0022, and U8-C. Treat graph-backed
   context as stale if its project-scoped source checkpoint trails HEAD.
2. Keep B2 numerical forecasts and target definitions authoritative. Keep
   calibration, fusion, freshness/stability gates, risk, and paper execution
   inside Market OS. Preserve missing, stale, contradictory, and abstaining Jev
   outcomes explicitly; never substitute a neutral probability silently.
3. Preserve U8-C permanent paper-only mode. B1 is complete under its
   date-bound approval; do not repeat or extend it without new approval. The
   prospective Binance stream remains unapproved and requires a qualified
   continuous UTC error bound, a current source/region review, and separate
   date-bound approval. Hosted Jev stays at synthetic connectivity-only until
   the local backend gate closes; no BTC packet egress, connected provider
   runtime, mutation routes, or live trades.
4. Do not fabricate labels or infer predictive value from synthetic rows.
   Keep synthetic-fixture metrics unavailable; treat the real archive B2 run
   as retrospective only. Leave B3.1/Jev comparison unrun until exact
   time-aligned packets, recorded assessments, and matched controls are
   eligible. Follow ADR-0022's frozen target, split, calibration, and fusion
   rules.
5. Keep Python as the sole domain/accounting authority; web and Electron remain
   thin adapters. Preserve unrelated worktree files. Do not reset, clean,
   deploy, install software on the host, or expose secrets. Commit and push
   canonical documentation and graph updates when the active work requires
   them.

## Final report

State the quantitative gate, decisions made, files changed, checks and
evidence actually run, remaining data/provider boundaries, and the exact next
step. Distinguish local verification from hosted CI evidence.
