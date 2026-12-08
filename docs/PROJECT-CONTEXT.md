# Autonomous Market OS: Project Context

**Purpose:** This is the handoff file for continuing work in a new chat. Read it first, then follow the linked roadmap and milestone contract for the active task.

## Current position

- Repository: `D:\Code\Github\HKUDS\Autonomous-Market-OS`.
- **Continuation checkpoint (2026-11-16):** `main` is at merged commit
  `19367f4` after PR #37. U6.4-D/E/F are verified, including hosted
  Windows/Linux U6.4-F evidence; U7-A–U7-O are complete, and U8-C records the
  permanent paper-only decision. Start from
  [NEXT-WORK-HANDOFF.md](NEXT-WORK-HANDOFF.md) for the next scoped slice.
- The initial B3.10–B3.14, B4.11–B4.17, application-surface, and U5.2–U5.22 snapshot was reviewed and pushed in `d01f12b`; later work is on the current `main` and should be reviewed relative to that current branch tip.
- B3 remains offline, fixture-backed, recorded-response-only where applicable, and not promoted.
- B3.8–B3.14 form a local synthetic observability stack: session artifacts, loopback read-only API/dashboard, catalog and comparison, CLI inspection, and the cross-surface acceptance harness.
- The historical worktree audit preserved local scratch/probe data, Playwright fixtures, and the pre-existing `API.md`. The six top-level scratch/workspace files were moved, without deletion, to `D:\Code\Github\HKUDS\Autonomous-Market-OS-local-scratch-2026-11-02`; the live repository is now clean.
- U6 now has local-only read-only CLI projections for the BTC dataset catalog (`market-os btc-paper catalog`), bounded ingestion manifests (`manifests`, `manifest`, and `manifest-records`), B2/B3 research-run catalogs (`market-os btc-paper b2 catalog` / `b3 catalog`), and B2/B3 research details (`b2 detail` / `b3 detail`). U6.1 adds a parity-tested Next.js shell slice for gateway status, overview, and BTC dataset catalog. U6.2 selects Electron in [ADR-0053](decisions/ADR-0053-u6-native-platform-selection.md) for the first Windows/Linux desktop container. U6.3 verifies an isolated local Electron lifecycle/security shell slice that loads the existing Next.js renderer. U6.4-A verifies an unsigned artifact with a source Python sidecar, component hashes, and slot metadata. U6.4-B verifies external-key signing, hash-gated current/known-good promotion, failed-launch restoration, and rollback locally. U6.4-C adds target-native source-sidecar packaging on matching Windows/Linux CI runners, signed four-route smoke, and two-version promotion/rollback evidence. U6.4-F now adds a signed portable per-user install with target-native CPython 3.11.x, state preservation, manual rollback, and no native service; matching hosted Windows/Linux evidence is retained in `docs/evidence/u6-4-f-hosted-installation.json`. U7-G adds a stable deterministic quality-benchmark reviewer report, U7-H adds a synthetic-session accounting reviewer report, U7-I adds a fail-closed local evidence pack index over those products, U7-J adds a ClawWork-shaped synthetic economic observability report, and U7-K adds a typed CLI registry/sandbox audit; U7-L exports a hash-checked cited-research brief for Paper2Slides input; U7-M adds a fail-closed same-run Windows/Linux release evidence drift audit, U7-N joins the committed U7-I pack with hosted U7-M provenance in one deterministic register, and U7-O catalogs the U7-N/J/K/L evidence surface with normalized fingerprints and boundaries. U8-A adds a local fail-closed live-readiness decision pack and U8-B adds a local operational-readiness pack; both remain gated with a paper-only default while connected runtime, production operations, owner-VM promotion, credentials, providers, mutation routes, live execution, and mobile remain deferred. The shell reuses the versioned Python/API/CLI contracts, preserves bounded 1–100 paging, exclusive cursors, ordering, empty-store behavior, and invalid-input rejection, and remains local, synthetic, paper-only, and GET-only.
- The local U5 read-only operator is complete through U5.24, and the backend/recovery/CI local exit gate is closed. Local B1 outcome/gap/provenance details, the cross-domain operator overview, bounded candle visualization, bounded portfolio equity history, responsive operator navigation, and compact mobile gateway status are complete; U4/B4 remains synthetic and paper-only. The owner selected a private single-tenant future preview and the TypeScript/React/Node.js/Next.js/Tailwind CSS web stack. ADR-0046 selects DirectAdmin for the disconnected static preview only; the Next.js operator remains loopback-only until identity, authorization, isolation, and operations gates close.
- U5.5 scope and stack selection are recorded in [ADR-0045](decisions/ADR-0045-u5-5-private-single-tenant-preview.md) and ADR-0050. On 2026-10-30 the owner selected a private Linux VM with systemd, owner-only Tailscale Serve access, subject `owner-only`, portfolio `paper-main`, and storage root `/var/lib/autonomous-market-os/portfolios`. The contract and local promotion simulation are verified, but the runtime remains disabled; owner-VM promotion and rollback are pending. Evidence: [u5-5-promotion-evidence.json](evidence/u5-5-promotion-evidence.json).
- The static preview deploy pipeline is defined in `.github/workflows/deploy-market-os.yml` and `scripts/deploy_market_os_directadmin.sh`. It targets `/domains/accel.io.vn/public_html/market-os`, stages outside `public_html`, checks `/`, `/waifu/`, and `/wuwa-map/`, and retains/rolls back one prior Market OS release. A read-only recheck on 2026-11-01 confirmed `/market-os/` returns 200 with a SHA-256 matching `apps/web/public/index.html`; the preserved routes return 200 and `DEPLOYMENT.txt` returns 403. The workflow remains manual-only on `main`; the public static artifact contains no portfolio data, Python gateway, or private Next.js operator.
- The B4.1 slice now provides a persisted synthetic broker domain in `market_os/portfolio_broker.py`, focused tests, and read-only CLI/API inspection. B4.2 hardens ledger/checkpoint recovery integrity and limit-price enforcement; B4.3 hardens unique market-event identity; B4.4 hardens command idempotency scope; B4.5 makes malformed ledger records fail closed with a typed recovery error; B4.6 does the same for malformed persisted metadata; B4.7 does the same for malformed persisted order/fill snapshots; B4.8 validates snapshot scalar and cursor shapes; B4.9 records deterministic risk and approval rejection outcomes. None exposes mutation routes or provider paths.
- The 2026-10-28 B4.15 slice adds shared portfolio membership and portfolio-wide reservations for the synthetic, paper-only local Python broker. Shared genesis is immutable and versioned, strategy IDs are attributed to orders and reservations, stale writers still fail closed until reload, and recovery validates membership/reservation invariants while preserving append-only fingerprints. The first local U5 read-only dashboard remains documented in [U5-LOCAL-READONLY-DASHBOARD.md](U5-LOCAL-READONLY-DASHBOARD.md). Remaining U4/B4 deferrals are partial fills/expiry if lifecycle scope expands, retention deletion/pruning, authenticated external mutation, and distributed ownership. See [B4.15-SHARED-PORTFOLIO-CONTRACT.md](B4.15-SHARED-PORTFOLIO-CONTRACT.md). Keep the implementation paper-only local; do not treat U4 as a live or externally shared milestone.
- B4.18 versioned schema migration is implemented locally in `market_os/schema_migration.py`. It uses backup-first, copy-on-write transformation, stable portfolio identity, target-native v2 recovery, source-projection replay equivalence, target fingerprint checks, rollback archive evidence, interruption-safe staging, and idempotent retry/conflict handling. Retention deletion, authenticated mutation, connected web, and private DirectAdmin/runtime promotion remain separate gates; the disconnected static preview is already deployed and read-only verified.
- B4.19 local capability authorization is implemented in `market_os/local_mutation.py`. It uses an in-memory HMAC capability bound to subject, portfolio, operation, command fingerprint, idempotency key, and validity window. It preserves broker locking, stale-writer handling, reservations, append-only audit, checkpoints, replay, and idempotency while never persisting raw tokens or secrets. This is not human authentication and adds no HTTP or CLI mutation route; U5.5 remains the connected principal/runtime gate.
- B4.20 adds a read-only retention/archive preflight in `market_os/portfolio_backup.py`. It validates one recovered portfolio and an optional local backup without extraction, reports source fingerprints, checkpoint/ledger state, shared reservations, and zero-event ambiguity, and always keeps `deletion_eligible=false`. It does not change B4.17's indefinite retention policy or add deletion, pruning, HTTP, or CLI mutation routes. See [B4.20-RETENTION-ARCHIVE-PREFLIGHT-CONTRACT.md](B4.20-RETENTION-ARCHIVE-PREFLIGHT-CONTRACT.md), [ADR-0049](decisions/ADR-0049-b4-20-read-only-retention-archive-preflight.md), and [b4-20-retention-archive-preflight.json](evidence/b4-20-retention-archive-preflight.json).
- The current worktree baseline is recorded in [WORKTREE-BASELINE-REPORT.md](WORKTREE-BASELINE-REPORT.md) and the 2026-10-30 inventory in [WORKTREE-BASELINE-MANIFEST.json](WORKTREE-BASELINE-MANIFEST.json). That manifest preserves the historical audit counts while its current reconciliation records the fresh 0 tracked / 0 untracked state and the sibling archive move. The stack and deployment sequence is recorded in [NEXT-STACK-AND-DEPLOYMENT-PLAN.md](NEXT-STACK-AND-DEPLOYMENT-PLAN.md).
- The exact current path classification is recorded in [WORKTREE-BASELINE-MANIFEST.json](WORKTREE-BASELINE-MANIFEST.json). It is an inventory only; it does not stage, commit, delete, or deploy anything. The stack/runtime review is recorded in [STACK-AND-RUNTIME-REVIEW.md](STACK-AND-RUNTIME-REVIEW.md); connected identity, authorization, storage isolation, session, audit, rollback, and secrets remain U5.5 gates.
- The 2026-10-30 worktree manifest and 2026-11-01 20-path reconciliation are historical snapshots, not live status sources. A fresh read-only check of `main` at `849a4c2` found 0 tracked changes and 0 untracked paths. The six previously preserved top-level files were moved, without deletion, to `D:\Code\Github\HKUDS\Autonomous-Market-OS-local-scratch-2026-11-02`; no reset, deployment, or connected-runtime promotion was performed.
- The current 2026-11-02 verification pack final rerun passed 613 tests, 0 failed, and 7 skipped. One preceding full-suite attempt hit the known Windows socket flake; isolated synthetic-server loops and the subsequent full rerun passed. Evidence validation covered 63 JSON files; graph, M2.8, MLOps, secret scan, compileall, Next.js typecheck/build, TypeScript dashboard contract, static artifact parity, and `git diff --check` passed. The historical 2026-10-30 inventory remains 279 paths for audit context; live Git status is the source of truth.
- U5.5 runtime/identity contract v1 is recorded in [U5.5-AUTHENTICATED-CONNECTED-WEB-CONTRACT.md](U5.5-AUTHENTICATED-CONNECTED-WEB-CONTRACT.md) and [ADR-0050](decisions/ADR-0050-u5-5-runtime-identity-contract.md). Machine-readable evidence is recorded in [u5-5-stack-runtime-review.json](evidence/u5-5-stack-runtime-review.json) and the schema-validated [u5-5-promotion-evidence.json](evidence/u5-5-promotion-evidence.json); both record the selected Linux/systemd/Tailscale target, local verification, and the remaining owner-VM promotion gate. The DirectAdmin static preview is a separate deployed artifact and does not represent connected runtime promotion.
- The repository-grounded codebase and stack understanding report is recorded in [CODEBASE-AND-STACK-UNDERSTANDING-REPORT.md](CODEBASE-AND-STACK-UNDERSTANDING-REPORT.md) and [codebase-stack-understanding.json](evidence/codebase-stack-understanding.json). It confirms Python authority, thin gateway/CLI/Next.js surfaces, the disconnected static artifact, and the exact U5.5 owner decisions still required.
- The 2026-11-14 U8-B verification pack on commit `db8c8dd` passed `659 passed, 0 failed, 7 skipped`; evidence validation covered 83 JSON files, and compile, secret, MLOps, diff, and full CI checks passed. Hosted CI `43485964489`, DevSecOps `43485964548`, and Security/package checks `43485964375` passed. The hosted U8-B JSON and Markdown artifacts matched the committed evidence exactly; operations fingerprint `2c5b46000f88076f578bf9dfb4f2a75539db91c7f974737d29c2217d09f461a4`. Production operations, owner-VM access, connected reconciliation, credentials, and live execution remain gated.

## Completed local synthetic stack

| Milestone | Result | Evidence |
|---|---|---|
| B3.8 | Deterministic synthetic session artifacts | `market_os/synthetic_session.py` |
| B3.9 | Read-only local synthetic API and HTML session dashboard | `market_os/synthetic_session_api.py` |
| B3.10 | Loopback-only server with fixed-root, query-free, read-only routes | `market_os/synthetic_server.py` |
| B3.11 | Deterministic session catalog and right-minus-left comparison | `market_os/synthetic_catalog.py` |
| B3.12 | HTML catalog and comparison dashboard links | `market_os/synthetic_server.py` |
| B3.13 | CLI catalog and comparison inspection | `market_os/cli.py` |
| B3.14 | Cross-surface acceptance harness for CLI, HTTP, HTML, tamper, replay, and write boundaries | `market_os/tests/test_synthetic_acceptance.py` |

The B3.14 acceptance suite verifies that CLI JSON and HTTP JSON describe the same validated artifacts, HTML links resolve to the same sessions, inspection does not replay or mutate artifacts, tampering fails closed, query parameters and POST are rejected, path boundaries are enforced, and untrusted labels are escaped.

## Completed local milestone: U5 read-only web operator acceptance through U5.24

Read [B4.1-PAPER-PORTFOLIO-VIRTUAL-BROKER-CONTRACT.md](B4.1-PAPER-PORTFOLIO-VIRTUAL-BROKER-CONTRACT.md) before any B4 implementation. It defines the approved synthetic BTCUSDT Spot, long-only portfolio and virtual broker boundary. The owner-approved choices are recorded in the [B4.1 owner-decision worksheet](B4.1-OWNER-DECISION-WORKSHEET.md).

Human decisions recorded before B4 code:

1. Portfolio identity scope and initial synthetic wallet, including whether initial BTC inventory is allowed.
2. Fee, spread, slippage, mark-price, precision, rounding, quantity-step, and minimum-notional rules.
3. Market/limit matching, full versus partial fills, queue priority, cancellation, and expiry semantics.
4. Numeric order, inventory, cash, loss, and drawdown limits.
5. Approval scope, approver identity, expiry, revocation, and recovery behavior.
6. Append-only ledger, checkpoint, atomicity, retention, backup, and migration policy.
7. Portfolio sharing and concurrency scope across strategies or datasets.
8. Exact read-only CLI/API inspection resources.

The owner approved the recommended defaults for all eight items on 2026-10-26. Inventory, loss, drawdown, and enforcement-window values remain required explicit configuration; missing values fail closed. B4 implementation remains synthetic-only and paper-only.

The B4.2 slice is recorded in [B4.2-LEDGER-RECOVERY-INTEGRITY.md](B4.2-LEDGER-RECOVERY-INTEGRITY.md). It verifies persisted result-snapshot fingerprints, checkpoint metadata and canonical state, and adverse-slippage limit enforcement while preserving the B4.1 storage format and read-only surfaces.

The B4.3 slice is recorded in [B4.3-EVENT-IDENTITY-INVARIANTS.md](B4.3-EVENT-IDENTITY-INVARIANTS.md). It rejects duplicate synthetic market-event IDs before mutation and rejects duplicate IDs in recovered event cursors.

The B4.4 slice is recorded in [B4.4-IDEMPOTENCY-SCOPE-INVARIANTS.md](B4.4-IDEMPOTENCY-SCOPE-INVARIANTS.md). It scopes retry lookup and recovery uniqueness to command event kind while preserving same-type replay/conflict behavior.

The B4.5 slice is recorded in [B4.5-LEDGER-MALFORMED-TAIL.md](B4.5-LEDGER-MALFORMED-TAIL.md). It converts invalid UTF-8, invalid JSON, and non-object ledger records into a stable `BrokerRejected` recovery failure without repair or truncation.

The B4.6 slice is recorded in [B4.6-MALFORMED-PERSISTED-METADATA.md](B4.6-MALFORMED-PERSISTED-METADATA.md). It applies the same fail-closed typed handling to malformed genesis, policy, and checkpoint metadata.

The B4.7 slice is recorded in [B4.7-MALFORMED-SNAPSHOT-RECOVERY.md](B4.7-MALFORMED-SNAPSHOT-RECOVERY.md). It normalizes malformed persisted order and fill records during ledger snapshot restoration.

The B4.8 slice is recorded in [B4.8-SNAPSHOT-SCALAR-VALIDATION.md](B4.8-SNAPSHOT-SCALAR-VALIDATION.md). It validates persisted numeric fields, event time, equity history, revoked approvals, and event cursor shapes before restoration.

The B4.9 slice is recorded in [B4.9-RISK-AUDIT-OUTCOMES.md](B4.9-RISK-AUDIT-OUTCOMES.md). It records order risk and approval rejections with stable reason codes and idempotent replay.

The B4.11 slice is recorded in [B4.11-BACKUP-RESTORE.md](B4.11-BACKUP-RESTORE.md). It provides opt-in local ZIP backup/restore with schema checks, file fingerprints, broker validation, and no-overwrite promotion. B4.17 keeps retention indefinite and deletion disabled; B4.18 separately implements local copy-on-write schema migration.

The B4.12 slice is recorded in [B4.12-MIGRATION-PREFLIGHT.md](B4.12-MIGRATION-PREFLIGHT.md). It classifies a recoverable store as current without changing bytes and rejects unsupported schema/recovery states; B4.18 now adds the separate versioned transformer.

The B4.13 slice is recorded in [B4.13-CONCURRENCY-CONTRACT.md](B4.13-CONCURRENCY-CONTRACT.md). It verifies isolated portfolio identities, one-writer locking, monotonic ledger sequence, stale-writer rejection, and reload recovery without enabling shared membership.

The B4.14 slice is recorded in [B4.14-MUTATION-AUDIT-CONTRACT.md](B4.14-MUTATION-AUDIT-CONTRACT.md). It records typed rejection outcomes for local submit, cancel, and approval-revocation methods, idempotent replay, recovery equivalence, and conflict audit while keeping CLI/HTTP mutation disabled.

The B4.15 slice is recorded in [B4.15-SHARED-PORTFOLIO-CONTRACT.md](B4.15-SHARED-PORTFOLIO-CONTRACT.md) and [ADR-0023](decisions/ADR-0023-b4-15-shared-portfolio-concurrency.md). It defines immutable shared membership, stable strategy identity, portfolio-wide cash/inventory reservations, local ordering and stale-writer handling, idempotent retries/conflicts, recovery invariants, and reservation inspection without adding mutation routes.

The B4.16 slice is recorded in [B4.16-LIFECYCLE-CONTRACT.md](B4.16-LIFECYCLE-CONTRACT.md) and [ADR-0024](decisions/ADR-0024-b4-16-paper-order-lifecycle.md). It confirms the approved full-fill, accepted-order FIFO, expiry-disabled lifecycle, tests reservation release and recovery, and defers partial fills and expiry until a separately versioned contract defines their semantics.

The B4.17 slice is recorded in [B4.17-RETENTION-ARCHIVE-CONTRACT.md](B4.17-RETENTION-ARCHIVE-CONTRACT.md) and [ADR-0025](decisions/ADR-0025-b4-17-retention-archive.md). It keeps the full ledger indefinitely, treats validated local backup as non-destructive archive copy, preserves actual isolated/shared genesis schema identity in migration preflight, and rejects checkpoint-without-ledger stores.

The application-surface slice is recorded in [APP-SURFACES-CONTRACT.md](APP-SURFACES-CONTRACT.md) and [ADR-0026](decisions/ADR-0026-application-surfaces-and-naming.md). `apps/web`, `apps/cli`, and `apps/gateway` are thin compatibility-friendly surfaces; `apps/web/public` is the canonical static preview source, while the legacy hosting path remains checked for parity.

The U5.2 static deployment-readiness gate is recorded in [U5.2-STATIC-DEPLOYMENT-READINESS.md](U5.2-STATIC-DEPLOYMENT-READINESS.md), [ADR-0027](decisions/ADR-0027-web-stack-selection.md), and `docs/evidence/u5-2-static-deployment.json`. It validates the exact artifact file set, byte parity, deterministic packaging, and the no-script/no-network/no-credential boundary. It prepares a static artifact only; deployment and access policy remain separate decisions. The framework remains deferred until an approved interactive workflow justifies it.

The U5.3 deployment/access/observability contract is recorded in [U5.3-DEPLOYMENT-ACCESS-OBSERVABILITY-CONTRACT.md](U5.3-DEPLOYMENT-ACCESS-OBSERVABILITY-CONTRACT.md), [ADR-0028](decisions/ADR-0028-u5-3-deployment-access-observability.md), and `docs/evidence/u5-3-deployment-access-observability.json`. Static handoffs now have deterministic manifests and local gateway responses correlate safely with query-free audit records through `X-Request-ID`. Public authenticated deployment remains a separate gate.

The U5.4 local operator shell is recorded in [U5.4-LOCAL-OPERATOR-SHELL.md](U5.4-LOCAL-OPERATOR-SHELL.md) and `docs/evidence/u5-4-local-operator-shell.json`. It is a GET-only local browser consumer of the B4 summary contract; the public static artifact remains disconnected and script-free. Its canonical assets are `operator.js` and `operator.css`, with legacy asset URLs retained as compatibility aliases.

The U5.5 authenticated connected-web gate is recorded in [WEB-STACK-OPTIONS.md](WEB-STACK-OPTIONS.md), [U5.5-AUTHENTICATED-CONNECTED-WEB-CONTRACT.md](U5.5-AUTHENTICATED-CONNECTED-WEB-CONTRACT.md), [ADR-0029](decisions/ADR-0029-web-stack-and-auth-gate.md), and `docs/evidence/u5-5-web-stack-auth-gate.json`. That milestone kept plain HTML active, named Astro for a componentized read-only candidate, and deferred Next.js for connected use. ADR-0045 now supersedes that framework deferral for the private single-tenant preview; target, identity, authorization, and operations remain gated.

The U5.6 local portfolio inspection slice is recorded in [U5.6-LOCAL-PORTFOLIO-INSPECTION.md](U5.6-LOCAL-PORTFOLIO-INSPECTION.md), [ADR-0030](decisions/ADR-0030-local-portfolio-inspection-surface.md), and `docs/evidence/u5-6-local-portfolio-inspection.json`. The operator shell now lists validated local portfolios and reads summary, genesis, reservations, orders, and risk resources from the existing B4 contracts, preserving Python-owned accounting and audit semantics.

The U5.7 stack/deployment matrix is recorded in [U5.7-WEB-STACK-DEPLOYMENT-MATRIX.md](U5.7-WEB-STACK-DEPLOYMENT-MATRIX.md), [ADR-0031](decisions/ADR-0031-web-stack-and-deployment-selection-matrix.md), and `docs/evidence/u5-7-web-stack-deployment-matrix.json`. It separates framework choice from deployment choice. U5.8 selects Next.js for local-only inspection; ADR-0045 selects the same stack for the private preview, while its host, identity, and access boundary remain open. Public connected deployment remains unselected.

The U5.8 local Next.js operator is implemented in `apps/web/next-operator/` and documented in [U5.8-NEXT-LOCAL-OPERATOR-WEB.md](U5.8-NEXT-LOCAL-OPERATOR-WEB.md) and [ADR-0032](decisions/ADR-0032-local-next-operator-web.md). It uses the owner-selected TypeScript, React, Node.js, Next.js, and Tailwind CSS stack for loopback-only, server-rendered GET inspection. This local stack decision does not select a shared deployment target or identity provider.

The U5.10 bounded member/reservation inspection is recorded in [U5.10-BOUNDED-MEMBERS-RESERVATIONS.md](U5.10-BOUNDED-MEMBERS-RESERVATIONS.md), [ADR-0034](decisions/ADR-0034-u5-10-bounded-members-reservations.md), and `docs/evidence/u5-10-bounded-members-reservations.json`. Both local browser detail surfaces use v2 with independently paged members, reservations, orders, and risk. U5.11 then bounded the v1 aggregate, catalog, and legacy resource responses. Connected access remains deferred; B4.18 schema migration is implemented locally and retention deletion remains disabled.

The U5.11 bounded catalog and legacy resources are recorded in [U5.11-BOUNDED-CATALOG-LEGACY-RESOURCES.md](U5.11-BOUNDED-CATALOG-LEGACY-RESOURCES.md), [ADR-0035](decisions/ADR-0035-u5-11-bounded-catalog-legacy-resources.md), and `docs/evidence/u5-11-bounded-catalog-legacy-resources.json`. Catalog, members, reservations, orders, fills, risk, approvals, and ledger HTTP responses now page at 1–100 rows; the full HTTP snapshot export is rejected. Both local registries navigate pages, skip unrecoverable catalog entries, and announce skipped counts. Concurrent changes during catalog inspection return HTTP 409. Directory enumeration and per-portfolio recovery remain linear.

The U5.12 one-pass audit paging change is recorded in [U5.12-ONE-PASS-AUDIT-PAGING.md](U5.12-ONE-PASS-AUDIT-PAGING.md), [ADR-0036](decisions/ADR-0036-u5-12-one-pass-audit-paging.md), and `docs/evidence/u5-12-one-pass-audit-paging.json`. Risk and ledger page scans now compare their observed tail with the recovered head in the same scan, removing the duplicate full-file read. Full cold recovery remains unchanged; U5.14 reduces later-page sort work while full directory enumeration and per-candidate recovery remain.

The U5.13 streamed ledger-head change is recorded in [U5.13-STREAMED-LEDGER-HEAD.md](U5.13-STREAMED-LEDGER-HEAD.md), [ADR-0037](decisions/ADR-0037-u5-13-streamed-ledger-head.md), and `docs/evidence/u5-13-streamed-ledger-head.json`. Freshness checks decode the full file in chunks to preserve interior UTF-8 rejection while retaining the candidate final non-empty line for JSON parsing; permitted leading JSON whitespace may be dropped, and blank lines do not accumulate. Full cold replay remains intact. The read remains linear in time and memory scales with the largest non-empty line, not the whole ledger.

The U5.14 cursor-aware catalog sort is recorded in [U5.14-CURSOR-AWARE-CATALOG-SORT.md](U5.14-CURSOR-AWARE-CATALOG-SORT.md), [ADR-0038](decisions/ADR-0038-u5-14-cursor-aware-catalog-sort.md), and `docs/evidence/u5-14-cursor-aware-catalog-sort.json`. Later-page names are filtered before case-sensitive sorting; cursor paths are confined to the catalog root and symlink/reparse paths are rejected. Enumeration stays linear, and cursors and displayed portfolios still require full validated cold recovery. No cache or index is trusted without a separate integrity and invalidation contract.

The U5.15 Next.js local BTC dataset registry is recorded in [U5.15-NEXT-LOCAL-BTC-DATASET-REGISTRY.md](U5.15-NEXT-LOCAL-BTC-DATASET-REGISTRY.md), [ADR-0039](decisions/ADR-0039-u5-15-next-local-btc-dataset-registry.md), and `docs/evidence/u5-15-next-local-btc-dataset-registry.json`. `/datasets` server-renders a bounded, revision-ordered catalog from the configured local HistoryStore. The endpoint rejects caller-selected roots, returns empty without creating an absent store, opens an existing DuckDB catalog read-only, and returns metadata without file paths. Parquet verification remains a replay responsibility.

The U5.16 bounded BTC candle detail is recorded in [U5.16-NEXT-BOUNDED-BTC-CANDLE-DETAIL.md](U5.16-NEXT-BOUNDED-BTC-CANDLE-DETAIL.md), [ADR-0040](decisions/ADR-0040-u5-16-bounded-btc-candle-detail.md), and `docs/evidence/u5-16-next-bounded-btc-candle-detail.json`. `/datasets/<revision>` reads an exclusive-cursor page of at most 100 stored candles through a fixed-store read-only endpoint. Each page validates the canonical relative Parquet path, streams the stored file hash, and returns timestamps and bounded exact numeric strings without file paths or provenance. Full canonical replay remains required.

The U5.17 bounded ingestion-manifest views are recorded in [U5.17-NEXT-BOUNDED-BTC-INGESTION-MANIFESTS.md](U5.17-NEXT-BOUNDED-BTC-INGESTION-MANIFESTS.md), [ADR-0041](decisions/ADR-0041-u5-17-bounded-btc-manifest-inspection.md), and `docs/evidence/u5-17-next-bounded-btc-ingestion-manifests.json`. U5.18 added separately bounded B2/B3 experiment/report views. U5.19 closes local B1 detail with manifest-scoped outcome, gap, and provenance pages; see [U5.19-NEXT-BOUNDED-BTC-INGESTION-RECORDS.md](U5.19-NEXT-BOUNDED-BTC-INGESTION-RECORDS.md), [ADR-0043](decisions/ADR-0043-u5-19-bounded-btc-ingestion-records.md), and `docs/evidence/u5-19-next-bounded-btc-ingestion-records.json`.

The U5 local acceptance is recorded in [U5-LOCAL-ACCEPTANCE.md](U5-LOCAL-ACCEPTANCE.md) and `docs/evidence/u5-local-acceptance.json`. The loopback service, B4 HTML dashboard, JSON summary, health/readiness, write/query rejection boundaries, static contract, and browser smoke are covered without enabling deployment or shared access. U5.1 service boundary hardening is recorded in [U5.1-LOCAL-SERVICE-BOUNDARY.md](U5.1-LOCAL-SERVICE-BOUNDARY.md): loopback bind and Host checks, pre-listener recovery, and query-free audit paths.

## Product surface order

The product is built in this order:

```text
local deterministic engine
  -> local read-only API/dashboard
  -> web deployment
  -> CLI extension
  -> desktop/mobile app shell
  -> separate production/live-readiness review
```

All surfaces consume the same versioned backend contracts. UI, CLI, and app layers do not duplicate calculation, portfolio accounting, risk, policy, or execution logic. Production deployment and live trading are separate approval gates, not automatic consequences of local completion.

## Non-negotiable boundaries

- B3/B4 BTCUSDT Spot remains long-only with no leverage, margin, shorting,
  futures, perpetuals, funding, or liquidation. B5 derivatives are a separate
  synthetic paper-only contract with isolated margin and bounded leverage.
- Market OS owns validation, calibration, fusion, signal, sizing, risk, persistence, recovery, and paper execution.
- Jev and hosted models remain advisory or experimental typed inputs; they do not own policy or execution.
- No Binance, Jev/TypeSafe, OpenAI, credential, real-data acquisition, shadow-study, live-trading, or production request is implied by B3.8–B3.14.
- `approved-policy.json` must remain absent unless a future explicitly approved milestone requires it.
- `D:\Code\Github\HKUDS\company-projects` remains a separate workspace and is not modified.
- Preserve `.gitignore`, `README.md`, `API.md`, `.tmp-*`, and unrelated worktree changes.

## Verification snapshot

- B3.14 acceptance tests: 4 passed.
- B3.8–B3.14 focused/regression suite: 85 passed.
- B4.5 focused broker plus B3.2 venue tests: 36 passed.
- B4.10–B4.15 focused broker, backup, migration, concurrency, mutation, shared-portfolio, and B3.2 venue tests: 68 passed.
- U5 local acceptance group: 40 focused Python tests, 1 Node static-contract test, and 1 Playwright browser smoke passed. The added U5.1 service-boundary regression matrix now covers 13 cases.
- U5.5 web stack/auth gate: Next.js plus the Linux/systemd/Tailscale Serve runtime is selected; no credential, public listener, or deployment is enabled.
- U5.6 local portfolio inspection: the operator shell reads shared membership, reservations, attributed orders, and risk audit resources through GET-only contract paths.
- U5.7 web stack/deployment matrix: local loopback and static handoff remain active; U5.8 selects Next.js locally and U5.5 selects the owner Linux/systemd/Tailscale target. Owner-VM promotion remains pending.
- U5.8 local Next operator: the dependency audit reported 0 vulnerabilities; TypeScript check, optimized production build, desktop/mobile browser smoke, and CSP/loopback header checks passed. Browser console had 0 errors; screenshot is in `output/playwright/u5-8/`.
- U5.9 bounded local inspection: the aggregate GET endpoint pages orders (max 100) and risk outcomes independently, projects risk fields, replaces the full event cursor in the compact summary with a count, and rejects invalid cursors with HTTP 400. Focused Python regressions (37 passed), Next.js typecheck/build, production browser smoke (27 orders; 10 risk outcomes; independent cursors in Next.js and the HTML shell), 375px overflow check, and zero-console-error check passed. Screenshots are in `output/playwright/u5-9/`. Ledger recovery/risk scans remain linear; membership/reservation sets and the legacy full-history risk route remain local-only limits.
- U5.10 bounded member/reservation inspection: v2 limits all four page arrays to 100 and returns full membership/reservation totals separately. Focused Python tests (42 passed), TypeScript check, production build, and browser smoke with 30 members, 27 open reservations, 37 orders, and 10 risk outcomes passed. Both surfaces retained independent cursors, fit 375px without document overflow, and had zero console errors. Screenshots are in `output/playwright/u5-10/`. V1, catalog, legacy resources, linear recovery/risk scans, and the legacy full-history `/risk` route remain local-only limits.
- U5.11 bounded catalog and legacy resources: all B4 HTTP collection arrays are capped at 100 with resource-specific cursors; the summary omits the full market-event cursor and HTTP `/snapshot` is rejected. Unrecoverable catalog candidates are skipped, counted, and announced in both local registries; concurrent state changes return HTTP 409. The focused Python suite (50 passed), TypeScript check, production build, and production browser smoke with 28 valid portfolios plus an unreadable candidate passed. Next.js paged 25 then 3 rows; HTML paged 2 then 2; 375px document width matched the viewport and browser errors were zero. Screenshots are in `output/playwright/u5-11/`. Catalog directory enumeration, per-portfolio recovery, and ledger-page reads remain linear.
- U5.12 one-pass audit paging: risk and ledger page scans now combine stale-head validation with their existing selection scan, eliminating one redundant file read. The focused Python group (53 passed) passed; a 100-record synthetic ledger sample measured ledger-page median at 28.8 ms before and 20.6 ms after, and risk-page median at 26.4 ms before and 20.3 ms after. Cold recovery stayed approximately 408 ms. Full replay and hash-chain checks remain intact; catalog enumeration and per-candidate recovery are the next local performance gate.
- U5.13 streamed ledger-head validation: freshness checks decode the full file in 64 KiB chunks to retain fail-closed interior UTF-8 handling, then parse the last non-empty record. The focused Python group passed 60 tests, including interior corruption, raw-tab corruption at a chunk boundary, invalid Unicode whitespace prefixes, CRLF, multi-chunk records, and 1 MiB whitespace cases. With 100 synthetic records (3.48 MB), compact summary median moved from 5.47 ms to 4.44 ms; cold-recovery measurements varied between runs. Catalog sort work then moved to U5.14; enumeration and per-portfolio recovery remain linear.
- U5.14 cursor-aware catalog sorting: later-page names at or before the cursor are filtered before case-sensitive sorting; drive-qualified paths and pre-existing symlink/reparse directories, policies, and writer locks fail closed. The focused Python group (65 passed) preserves cursor order, skip counts, invalid-cursor responses, and stale-state conflicts. In temporary trees of 100, 1,000, and 10,000 directories, entries scanned stayed equal to N while middle-page sort inputs fell to N/2 and last-page sort inputs fell to 1. Timings are diagnostic and exclude portfolio recovery. Full enumeration and per-candidate cold replay remain; cache/index work needs a separate integrity contract. Hostile concurrent replacement by another same-user process is outside the local filesystem trust model.
- U5.15 Next.js BTC dataset registry: the bounded GET API returns revision-ordered catalog metadata, rejects caller-selected roots, does not initialize an absent HistoryStore, and opens existing DuckDB catalogs read-only. The initial focused Python group passed 66 tests; after two code-review fixes, the API/HistoryStore suite passed 37 tests, including malformed-store and JavaScript-date-range regressions. Next.js typecheck and production build passed after those fixes. Browser smoke covered populated-catalog paging at desktop and 375px mobile widths, with no document overflow or browser-console errors. Empty-store behavior is covered by the API regression, not by browser smoke. Screenshots are in `output/playwright/u5-15/`. The UI does not inspect Parquet contents; replay remains the integrity check.
- U5.15 Next.js BTC dataset registry: the bounded GET API returns revision-ordered catalog metadata, rejects caller-selected roots, does not initialize an absent HistoryStore, and opens existing DuckDB catalogs read-only. The initial focused Python group passed 66 tests; after two code-review fixes, the API/HistoryStore suite passed 37 tests, including malformed-store and JavaScript-date-range regressions. Next.js typecheck and production build passed after those fixes. Browser smoke covered populated-catalog paging at desktop and 375px mobile widths, with no document overflow or browser-console errors. Empty-store behavior is covered by the API regression, not by browser smoke. Screenshots are in `output/playwright/u5-15/`. The UI does not inspect Parquet contents; replay remains the integrity check.
- U5.16 Next.js bounded BTC candle detail: the fixed-store GET returns at most 100 candles in ascending open-time order with an exclusive stored-row cursor. It validates dataset metadata and canonical Parquet location, streams the Parquet hash before each page, normalizes symlink-loop resolution failures, and returns only timestamps and bounded numeric strings. The API/HistoryStore suite passed 39 tests; the Next.js production build passed. Browser smoke verified registry navigation, page navigation and valid empty cursor page, 375px mobile table scrolling with document width equal to viewport, the mobile boundary separator hidden, and zero console errors. Detail and page links disable background prefetch to avoid passive Parquet hashing. Screenshots are in `output/playwright/u5-16/`. Canonical replay remains necessary; hashing is linear in file bytes for each page.
- U5.17 Next.js bounded BTC ingestion manifests: the fixed-store endpoints page at most 100 validated run summaries and hash-check one manifest detail file capped at 8 MiB. The responses omit filesystem paths, raw-page/gap/parent arrays, and provenance payloads while exposing fixed scalar metadata and bounded counts. API/HistoryStore tests, a production build, and desktop/mobile browser smoke are recorded in `docs/evidence/u5-17-next-bounded-btc-ingestion-manifests.json`. U5.18 added B2/B3 experiment/report pages and U5.19 added bounded outcome/gap/provenance detail.
- U5.18 Next.js bounded BTC research inspection: configured-root B2/B3 run catalogs page at most 100 summaries, and details hash-check one metrics/report artifact capped at 256 KiB. Fixed responses omit artifact paths and raw feature, label, prediction, fixture, and response arrays; B3 retains its offline request and `not-promoted` boundaries. Focused API tests, a production build, and desktop/mobile smoke are recorded in `docs/evidence/u5-18-next-bounded-btc-research-inspection.json`.
- U5.19 Next.js bounded BTC ingestion records: manifest-scoped outcomes, gaps, and unique raw-provenance rows page at most 100 records. Outcome counts are checked against the verified manifest; gap records come from its hash-checked file; provenance verifies the complete source-row SHA-256 and returns only a 512-character preview for rows up to 256 KiB. Typecheck, production build, synthetic cursor smoke, and desktop/mobile browser smoke are recorded in `docs/evidence/u5-19-next-bounded-btc-ingestion-records.json`. Local bounded BTC detail is complete. The existing Next.js stack is TypeScript, React, Node.js, Next.js, and Tailwind CSS. U5.5 target, identity, isolation, and operations decisions remain the gate for connected deployment.
- U5.20 local operator overview: `/overview` loads bounded first-page summaries from the existing portfolio, BTC dataset, B2, and B3 catalogs independently, and links to the existing resource pages. It makes no new API contract or performance metric, preserves `/` as the portfolio registry, and shows the configured gateway address. Verification and review are recorded in `docs/evidence/u5-20-local-operator-overview.json`.
- U5.21 bounded BTC candle visualization: the dataset detail page renders a static SVG from only the current hash-checked page of up to 100 candles, states the USDT quote unit and exact page extrema, distinguishes rising/falling/flat candles with redundant encodings, and preserves the exact OHLCV table. It adds no route, request, dependency, client state, or motion. Verification and reviews are recorded in `docs/evidence/u5-21-bounded-btc-candle-visualization.json`.
- U5.22 bounded portfolio equity history: the local Next.js portfolio detail page reads the latest 100 exact broker-recorded samples through a v3 aggregate, displays a static SVG and exact timestamp/value table, and identifies when older risk-window samples are omitted. Python remains authoritative for equity and sample extrema; duplicate event timestamps remain valid. Python compileall, the focused API regression (1 passed), Next.js typecheck and optimized build, and production browser smoke at 375/1440 px passed. The browser pass verified 100 rows and SVG markers, empty history, and a synthetic single-sample response state with one exact row and no chart; it also checked no horizontal overflow, local-only browser requests, and zero console errors. All four screenshots were reviewed. Standards/spec/security reviews found no actionable issues. Evidence is in `docs/evidence/u5-22-bounded-portfolio-equity-history.json`.
- U5.23 responsive and keyboard navigation: links wrap below 900px and form a two-column grid below 560px, preserving 44px targets and DOM order. The page has no horizontal overflow at 320, 375, 768, 1024, or 1440px; the skip link focuses `main#main-content`, and keyboard focus is visible on table-scroll regions. Next.js typecheck/build and Playwright shell checks passed; evidence is in `docs/evidence/u5-23-responsive-operator-navigation.json`, with screenshots in `output/playwright/u5-23/`. CI run 40850161313 exposed a stale U5.11 v1 aggregate assertion; commit `c6030a9` aligns it with the documented 25-row page and totals, and the corrected CI run passed. U5.23 closeout commit `a10d594` is pushed; its offline test and security/package workflows passed. The static preview was later deployed and revalidated separately; the private operator remains unpromoted.
- Recorded U5.22 full suite with `TYPESAFE_API_KEY=''`: 498 passed, 0 failed, and 7 skipped. The CI-compatible `-m "not integration"` run at that milestone was green with optional integration tests deselected.
- Compileall, secret scan, and `git diff --check`: passed.
- `approved-policy.json`: absent.
- `company-projects`: absent at the last read-only inspection.
- No provider, network, credential, real-data, trading, commit, or push operation occurred for the local B4.17/application-surface work.

## How to resume

1. Read this file, [ROADMAP.md](ROADMAP.md), [PHASES.md](PHASES.md), and the active milestone contract.
2. Inspect `git status --short` and preserve pre-existing worktree entries.
3. The initial B3.10–B3.14, B4.11–B4.17, application-surface, and U5.2–U5.22 snapshot was reviewed and pushed in `d01f12b`; later milestones are on `main`. Start from the current `main` tip and review only subsequent changes.
4. Read [U5-LOCAL-READONLY-DASHBOARD.md](U5-LOCAL-READONLY-DASHBOARD.md), [U5.2-STATIC-DEPLOYMENT-READINESS.md](U5.2-STATIC-DEPLOYMENT-READINESS.md), [U5.3-DEPLOYMENT-ACCESS-OBSERVABILITY-CONTRACT.md](U5.3-DEPLOYMENT-ACCESS-OBSERVABILITY-CONTRACT.md), [U5.4-LOCAL-OPERATOR-SHELL.md](U5.4-LOCAL-OPERATOR-SHELL.md), [U5.5-AUTHENTICATED-CONNECTED-WEB-CONTRACT.md](U5.5-AUTHENTICATED-CONNECTED-WEB-CONTRACT.md), [U5.6-LOCAL-PORTFOLIO-INSPECTION.md](U5.6-LOCAL-PORTFOLIO-INSPECTION.md), [U5.8-NEXT-LOCAL-OPERATOR-WEB.md](U5.8-NEXT-LOCAL-OPERATOR-WEB.md), [U5.9-BOUNDED-LOCAL-INSPECTION.md](U5.9-BOUNDED-LOCAL-INSPECTION.md), [U5.10-BOUNDED-MEMBERS-RESERVATIONS.md](U5.10-BOUNDED-MEMBERS-RESERVATIONS.md), [U5.11-BOUNDED-CATALOG-LEGACY-RESOURCES.md](U5.11-BOUNDED-CATALOG-LEGACY-RESOURCES.md), [U5.12-ONE-PASS-AUDIT-PAGING.md](U5.12-ONE-PASS-AUDIT-PAGING.md), [U5.13-STREAMED-LEDGER-HEAD.md](U5.13-STREAMED-LEDGER-HEAD.md), [U5.14-CURSOR-AWARE-CATALOG-SORT.md](U5.14-CURSOR-AWARE-CATALOG-SORT.md), [U5.15-NEXT-LOCAL-BTC-DATASET-REGISTRY.md](U5.15-NEXT-LOCAL-BTC-DATASET-REGISTRY.md), [U5.16-NEXT-BOUNDED-BTC-CANDLE-DETAIL.md](U5.16-NEXT-BOUNDED-BTC-CANDLE-DETAIL.md), and [U5.17-NEXT-BOUNDED-BTC-INGESTION-MANIFESTS.md](U5.17-NEXT-BOUNDED-BTC-INGESTION-MANIFESTS.md). The local Next.js stack is selected; full directory enumeration, per-portfolio replay, per-page Parquet hashing, and the manifest detail byte cap remain explicit costs. Connected access is deferred; keep the operator loopback-only.
5. Read [U5.18-NEXT-BOUNDED-BTC-RESEARCH-INSPECTION.md](U5.18-NEXT-BOUNDED-BTC-RESEARCH-INSPECTION.md), [U5.19-NEXT-BOUNDED-BTC-INGESTION-RECORDS.md](U5.19-NEXT-BOUNDED-BTC-INGESTION-RECORDS.md), [U5.20-LOCAL-OPERATOR-OVERVIEW.md](U5.20-LOCAL-OPERATOR-OVERVIEW.md), [U5.21-BOUNDED-BTC-CANDLE-VISUALIZATION.md](U5.21-BOUNDED-BTC-CANDLE-VISUALIZATION.md), [U5.22-BOUNDED-PORTFOLIO-EQUITY-HISTORY.md](U5.22-BOUNDED-PORTFOLIO-EQUITY-HISTORY.md), [U5.23-RESPONSIVE-OPERATOR-NAVIGATION.md](U5.23-RESPONSIVE-OPERATOR-NAVIGATION.md), and [U5.24-MOBILE-GATEWAY-STATUS.md](U5.24-MOBILE-GATEWAY-STATUS.md). Local BTC detail, portfolio equity history, bounded charts, responsive navigation, compact mobile gateway status, and the cross-domain overview are complete. The owner selected the TypeScript/React/Node.js/Next.js/Tailwind CSS stack and a private single-tenant future direction. The local exit gate is now closed; keep Next.js loopback-only. The DirectAdmin static preview is deployed separately; the private runtime remains unpromoted.

The B4.1–B4.20 local slices and application-surface layout are implemented at the approved synthetic, paper-only boundary. U5.2–U5.24 cover static artifact readiness, local diagnostics, the HTML operator, stack/auth decisions, local Next.js, bounded portfolio and equity history, BTC dataset/candle visualization/manifest/outcome/gap/provenance/research inspection, responsive navigation, one-pass page freshness checks, streamed head validation, cursor-aware catalog sorting, a unified operator overview, and compact mobile gateway status. The local Next.js stack is TypeScript, React, Node.js, Next.js, and Tailwind CSS as requested. Full directory enumeration, per-portfolio replay, per-page Parquet hashing, and capped manifest/result reads remain necessary costs under the current integrity contract; a persistent index requires a new cross-process and recovery contract. B4.19 closes local capability authorization only; B4.20 closes read-only archive/retention preflight without enabling deletion. Neither closes connected human authentication or public mutation. The local exit gate is closed and recorded; continue only with defined local read-only surfaces. Connected access remains deferred until hosting runtime, identity, authorization, and portfolio isolation are defined. Partial fills/expiry, retention deletion, connected identity/runtime, and distributed ownership remain separately contracted deferrals. Preserve the paper-only boundary.

U6 now has its first local slice: `market-os btc-paper catalog` reuses `HistoryStore.inspect_datasets_page` and emits `market-os.btc-history-catalog@v1`, matching the HTTP/Next.js dataset catalog semantics for bounded limit/cursor reads. Focused CLI/history tests passed, including missing-store no-initialization and invalid page-size handling. No mutation, provider, credential, connected runtime, or app-shell path was added. See [u6-cli-btc-history-catalog.json](evidence/u6-cli-btc-history-catalog.json).

The next U6 slice adds `market-os btc-paper b2 catalog` and `market-os btc-paper b3 catalog` as projections of `GET /v1/btc/research/{engine}/runs`. They reuse `BtcResearchInspectionStore.list_runs_page`, preserve the `market-os.btc-research-inspection@v1` envelope and exclusive `after_run_id` cursor, and keep missing stores read-only and non-creating. Focused CLI/API parity coverage passed 4 tests and the full local verification pack passed `610 passed, 0 failed, 7 skipped`; see [u6-cli-btc-research-catalog.json](evidence/u6-cli-btc-research-catalog.json). No app shell, provider, credential, connected runtime, mutation, or live-trading path was added.

The following U6 slice adds `market-os btc-paper b2 detail` and `market-os btc-paper b3 detail` as projections of `GET /v1/btc/research/{engine}/runs/{run-id}`. They reuse `BtcResearchInspectionStore.inspect_run`, preserve the `market-os.btc-research-inspection@v1` envelope and bounded B2/B3 result semantics, and leave the older resource-oriented `inspect` commands intact. Focused CLI/API parity coverage passed 5 tests and the full local verification pack passed `611 passed, 0 failed, 7 skipped`; see [u6-cli-btc-research-detail.json](evidence/u6-cli-btc-research-detail.json). No app shell, provider, credential, connected runtime, mutation, or live-trading path was added.

The current U6 slice adds `market-os btc-paper manifests`, `manifest`, and `manifest-records` as read-only projections of the bounded BTC ingestion-manifest catalog, detail, and outcomes/gaps/provenance routes. They reuse `HistoryStore` inspection methods, preserve the `market-os.btc-history-manifests@v1` and `market-os.btc-history-manifest-records@v1` envelopes, enforce resource-specific exclusive cursors, and fail closed without creating a missing store. U6.1 then verifies the existing Next.js shell's gateway status, overview, and BTC dataset catalog against those shared contracts. U6.2 selects Electron for the first Windows/Linux desktop container; U6.3 verifies the local lifecycle and renderer security slice while reusing the U6.1 parity reference; U6.4-A verifies the unsigned artifact, source sidecar, component hashes, and runtime release state; U6.4-B verifies external-key signing, hash-gated slot promotion, failed-launch restoration, and rollback locally; U6.4-C verifies matching-runner target packaging, signed smoke, and a two-version rollback drill. U7-F adds a deterministic Markdown/JSON reviewer report over the validated cross-target catalog with schema, version, signature, hash, and boundary rechecks. U7-G adds a stable deterministic quality-benchmark reviewer report with fixture lineage, replay, safety, and explicit not-ready promotion status. U7-H adds a stable synthetic-session accounting reviewer report with manifest/replay/accounting linkage and explicit not-promoted boundaries. U7-I adds a stable local evidence pack index over U7-F/G/H with source hashes, lineage, and shared boundary checks. U7-J adds a ClawWork-shaped synthetic economic observability report with source lineage, deterministic cost/income totals, and the same boundary. U7-K adds a CLI-Anything-shaped typed registry audit with explicit sandbox denials. U7-L adds a hash-checked, lineage-preserving Markdown research brief for Paper2Slides input. U7-M adds same-run Windows/Linux release evidence drift auditing with fail-closed provenance and boundary checks. U7-N joins the committed U7-I pack with hosted U7-M provenance in a deterministic register. U7-O catalogs the U7-N/J/K/L evidence products with normalized hashes and shared-boundary checks. See [u6-read-only-app-shell-contract.json](evidence/u6-read-only-app-shell-contract.json), [u6-native-platform-selection.json](evidence/u6-native-platform-selection.json), [u6-electron-shell.json](evidence/u6-electron-shell.json), [u6-4-unsigned-artifact.json](evidence/u6-4-unsigned-artifact.json), [u6-4-release-contract.json](evidence/u6-4-release-contract.json), [u6-4-release-hardening.json](evidence/u6-4-release-hardening.json), [u7-f-cross-target-release-catalog-report.json](evidence/u7-f-cross-target-release-catalog-report.json), [u7-g-quality-benchmark-report.json](evidence/u7-g-quality-benchmark-report.json), [u7-h-synthetic-session-accounting-report.json](evidence/u7-h-synthetic-session-accounting-report.json), and [u7-i-local-evidence-pack.json](evidence/u7-i-local-evidence-pack.json), [u7-m-release-evidence-drift.json](evidence/u7-m-release-evidence-drift.json), [u7-n-unified-evidence-register.json](evidence/u7-n-unified-evidence-register.json), [u7-j-synthetic-economic-report.json](evidence/u7-j-synthetic-economic-report.json), [u7-k-cli-tool-registry-report.json](evidence/u7-k-cli-tool-registry-report.json), [u7-l-research-brief-evidence.json](evidence/u7-l-research-brief-evidence.json), and [u7-o-evidence-catalog.json](evidence/u7-o-evidence-catalog.json), plus the CI-uploaded U7-J/U7-K/U7-L/U7-M/U7-N/U7-O reports.

## B4.18 local migration gate (2026-10-29)

B4.18 is implemented locally. The first target is a versioned `market-os.b4-18.*@v2` envelope produced by a backup-first, copy-on-write transformer. Target-native v2 recovery, source replay equivalence, fingerprint mapping, rollback, interruption-safe staging, and idempotent retry evidence pass. See [B4.18-SCHEMA-MIGRATION-CONTRACT.md](B4.18-SCHEMA-MIGRATION-CONTRACT.md), [ADR-0047](decisions/ADR-0047-b4-18-versioned-schema-migration.md), and [b4-18-schema-migration-readiness.json](evidence/b4-18-schema-migration-readiness.json).
## Local-first readiness update (2026-10-29)

The current local backend and inspection path is green under the approved synthetic, paper-only boundary. The latest verification recorded 546 passing tests, 0 failures, and 7 skips, with Python compile, dependency consistency, the TypeScript static contract, Next.js typecheck/build, static artifact parity, secret scan, evidence validation, and `git diff --check` passing. The audit closed the current local gap candidates: bounded and same-origin POST handling, non-creating read-only BTC stores, explicit unavailable evaluation for insufficient samples, and non-mutating portfolio inspection locks. See [LOCAL-EXIT-GATE-REPORT.md](LOCAL-EXIT-GATE-REPORT.md) and [local-exit-gate.json](evidence/local-exit-gate.json).

The local backend/recovery/audit/CI/package exit gate was completed on commit `9aff897`, and the latest U5.24 closeout on commit `33989fe` also passed its GitHub CI/security runs. U5.24 closes the mobile visibility gap for gateway status when the sidebar card is hidden; it adds no new API or permission. B4.18 is implemented locally with a copy-on-write transformer and target-native recovery. B4.19 local capability authorization is implemented without HTTP or CLI mutation routes; it is not human authentication. The disconnected static preview is live and read-only; connected access remains gated on owner-VM promotion. Partial fills/expiry, retention deletion, connected human authentication, externally exposed mutation, distributed ownership, providers, credentials, live execution, and production infrastructure remain separate deferred decisions.

## U8-A local live-readiness decision pack (2026-11-14)

U8-A now records a deterministic, fail-closed local live-readiness decision
pack in [U8-A-LIVE-READINESS-DECISION-PACK.md](U8-A-LIVE-READINESS-DECISION-PACK.md)
and [u8-a-live-readiness-decision.json](evidence/u8-a-live-readiness-decision.json).
The local exit, U5.5 contracts, U6.4-C signed smoke/rollback, connected-browser
matrix, and U7-O catalog pass their checks. The result is `gated`:
`local_preflight_passed_connected_runtime_not_verified`, with paper-only as the
default and no execution-boundary change. Owner VM/access, Tailscale, connected
promotion/rollback, production observability, credentials/provider approval, and
live authorization remain blocked; mobile and mutation routes remain deferred.
U6.4-F installer work is implemented locally under the accepted offline
contract and does not alter that boundary.

## U8-B local operational-readiness pack (2026-11-14)

U8-B joins the U5.3 observability, B4.20 retention, platform, U6.4-C release,
and U8-A evidence in [U8-B-LOCAL-OPERATIONAL-READINESS.md](U8-B-LOCAL-OPERATIONAL-READINESS.md)
and [u8-b-local-operational-readiness.json](evidence/u8-b-local-operational-readiness.json).
Request correlation/redaction, loopback access, bounded metrics labels, the
private observability profile, read-only retention, backup/restore, and signed
rollback pass locally. Production retention/alerting, operator review,
owner-VM failure handling, connected reconciliation, credentials, and live
authorization remain blocked; the paper-only boundary is unchanged.

## U8-C permanent paper-only decision (2026-11-14)

U8-C records the owner decision to keep the system in permanent paper-only
mode in [U8-C-PERMANENT-PAPER-ONLY.md](U8-C-PERMANENT-PAPER-ONLY.md) and
[u8-c-permanent-paper-only.json](evidence/u8-c-permanent-paper-only.json).
The pack verifies that U8-A and U8-B remain gated, every inherited external
gate remains blocked, and the canonical private/synthetic/paper-only/read-only
boundary is unchanged. Reopening connected or live-readiness work requires a
new explicit owner decision and a complete U8 review.

## U6.4-D offline installer preflight (2026-11-14)

U6.4-D adds a signed-artifact installer preflight in
apps/desktop/electron/scripts/install-preflight.cjs. It validates the
target-native binary, source Python sidecar, artifact-local storage, slot
metadata, and the private/read-only/paper-only boundary without installing a
service, embedding Python, changing release slots, or changing execution
behavior. Local evidence is recorded in
docs/evidence/u6-4-install-preflight.json.

## U6.4-E offline install simulation (2026-11-14)

U6.4-E adds `apps/desktop/electron/scripts/install-simulate.cjs`. It copies a
signed target-native artifact through a sibling staging directory and one
rename, excludes mutable `python/.market_os` state, creates a fresh empty
storage root, and revalidates the staged and published artifact with the
U6.4-D preflight, signature, manifest hash, full tree digest, entrypoints,
slot metadata, and runtime boundary checks. Existing or nested destinations and
unsigned artifacts fail closed. No service, embedded Python runtime,
credentials, provider, mutation, release-slot, VM, or live-execution behavior
is enabled. Local evidence is recorded in
docs/evidence/u6-4-install-simulation.json.

## Continuation checkpoint (2026-11-16)

The latest source checkpoint before this documentation refresh is merged commit
`19367f4` on `main`; PR #37 supplied the hosted U6.4-F verification. The latest full-suite result recorded by the repository is
the U8-B run on `db8c8dd` (`659 passed, 0 failed, 7 skipped`); do not attribute
that run to later U8-C or U6.4-D/E commits. U6.4-D/E have separate local
evidence, and the current install workflow targets both Windows and Linux CI
runners. The accepted U8-C decision keeps all connected and live-readiness
gates closed. U6.4-F is authorized only for the accepted offline portable
installer and embedded CPython contract; native service registration,
connected access, and live execution remain disabled.

The full Understand Anything graph covers all 616 scanned files and contains
2,274 nodes, 4,062 edges, 8 Vietnamese architecture layers, and an 11-step
Vietnamese tour. Deterministic validation found no structural issues and 125
nodes without incident edges; those remain visible as graph warnings. The graph
is at `.ua/knowledge-graph.json`, with its analyzed commit, timestamp, and
fingerprint baseline under `.ua/`. See [NEXT-WORK-HANDOFF.md](NEXT-WORK-HANDOFF.md)
for the next-session checklist.

U6.4-F is now captured in
[`U6.4-F-INSTALLER-AND-PYTHON-RUNTIME-PLANNING.md`](U6.4-F-INSTALLER-AND-PYTHON-RUNTIME-PLANNING.md),
proposed [`ADR-0055`](decisions/ADR-0055-u6-4-f-installer-planning.md), and
[`u6-4-f-installation-contract.json`](evidence/u6-4-f-installation-contract.json).
These artifacts authorize only the accepted portable per-user installer and
embedded CPython 3.11.x slice; they do not authorize service registration,
connected access, mutation, or live execution.


## U6.4-F hosted verification (2026-11-16)

PR #37 merged the portable installer and embedded CPython runtime on commit
`19367f4`. CI run `43740383177` passed both target legs and retained exact
runner-image, runtime, manifest, tree, and archive hashes in
[`u6-4-f-hosted-installation.json`](evidence/u6-4-f-hosted-installation.json).
No U6.4-F gate remains open. Future implementation stays local, offline,
synthetic, paper-only, and execution-disabled unless a new owner decision
changes the boundary.

## U7-P evidence reproducibility (2026-11-16)

U7-P adds `market_os.u7_evidence_reproducibility` and the public
`market-os u7 evidence-repro` command. It regenerates U7-N from the committed
U7-I/U7-M inputs and U7-J/K/L from synthetic fixtures twice in a temporary
directory, rebuilds U7-O, and compares both runs with the committed catalog.
The audit passed with two identical catalog fingerprints, complete source
hashes, and the private, synthetic, paper-only, read-only, no-network boundary.
Evidence is in
[`u7-p-evidence-reproducibility.json`](evidence/u7-p-evidence-reproducibility.json)
and the contract is in
[`U7-P-EVIDENCE-REPRODUCIBILITY.md`](U7-P-EVIDENCE-REPRODUCIBILITY.md).
