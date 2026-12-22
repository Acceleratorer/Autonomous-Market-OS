## 2026-12-21 — B3 and Binance MCP

## 2026-12-22 · Five-minute validation and projection display

Run `python -m lab.walk_forward` with both CSVs from the README. B3 led refit B2 in 13 of 15 blocks. Keep the original afternoon comparison separate. Projection bodies connect direct estimates and wicks show residual quartiles. Paper execution is unchanged.

See the [B3 walkthrough](../README.md#live-demo) and [setup](../apps/cli-rust/README.md#on-demand-binance-spot-and-paper-positions). The new tool reads public quotes and closed candles. B2 remains the historical replay. Keep observation logs, downloaded bars, chats and ledgers local. Next, freeze the model and collect forecasts prospectively across multiple sessions before revisiting any threshold.

## 2026-12-20 — BTCUSDT chat and paper demo

Use the [live or classic walkthrough](CS311-AI-ENGINEERING-DEMO.md). Keep model files, paper ledgers, chats and provider keys outside version control. The next evaluation should record forecasts before the target candle closes and measure calibration across multiple periods. Retrieval scores below address a separate task.

## 2026-12-20 — CS311 CLI rehearsal

Use the [15-minute guide](CS311-AI-ENGINEERING-DEMO.md) and [evaluation report](CS311-AI-ENGINEERING-REPORT.md).
The 12 development cases yield 9/9 retrieval hits and 3/3 rejections. This supersedes the earlier 9/12 denominator.
The separate 40-case offline run gives 21/28 first hits and 34/40 answerability decisions.
Next, rehearse the locked release binary on the presentation machine with no provider credentials.
Keep hosted routing optional and private BTC evidence local.

## 2026-12-18 — CS311 retrieval evaluation and high-detail mascot

The Rust CLI is now version 0.1.4. `market eval` runs 12 frozen questions
with expected B2/B5 sources and three out-of-scope questions. Offline and
local MiniRAG both measured Top-1 75%, Top-3 75% and abstention accuracy
100% on this Windows machine. `--jev` remains explicit opt-in because it can
incur provider usage.

The Femme renderer now samples each terminal cell on a 3x3 grid and uses a
40x18 portrait at wide terminal sizes. The release package and installed
global binary passed the CLI smoke, and the mascot preview was inspected.

## 2026-12-17 — Offline presentation pack frozen

The required Windows presentation path was rerun from the release binary.
`cargo test -p market-os --locked` passed eight tests, the locked release
build passed, and the installed CLI smoke passed Vietnamese chat, paper-only
logging, trace, MCP and GIF checks. The exact question flow and release
SHA-256 are saved in `evidence/cs311-offline-demo-transcript-2026-12-17.txt`
and `evidence/cs311-offline-demo-manifest-2026-12-17.json`.

Use offline mode as the main talk path. Keep Jev and MiniRAG as optional
follow-ups only after rehearsal on the presentation machine. Existing
isolation, data and asset-rights gates remain open.

## 2026-12-17 — Femme CLI and optional Jev routing

The [0.1.3 rehearsal](CS311-AI-ENGINEERING-DEMO.md) starts offline. The
packaged Windows executable now keeps Femme beside the title. Use /rag on
for local MiniRAG or /ai on for hosted topic selection on synthetic help
questions. Only a new question and fixed instructions go to TypeSafe.
MiniRAG indexes four bundled passages. Rust presents prepared answers.
Neither path authorizes real orders or hosted assessment of BTC packets.

Rehearse one local question before presenting and keep that shell open.
The Python runtime and tokenizer are separate from the Rust package.
Confirm demo asset rights before any public release. Existing isolation and data gates remain open.

## 2026-12-17 — CS311 offline CLI rehearsal

The [CS311 walkthrough](CS311-AI-ENGINEERING-DEMO.md) separates Vietnamese
answers from evidence and trace inspection. The installed CLI smoke check
covers bundled evidence, paper-only events, MCP and GIF playback. Jev remains
an offline profile. Live inference and trading remain outside this demo.
Run the manual release dry run on the PR branch. Confirm demo asset rights
before publishing. Existing data and isolation gates remain open.

# 2026-12-07 — Owner-selected Linux gate remains open

The read-only gate recheck in [`btc-gate-recheck-2026-12-07-hosted-ci-only.json`](evidence/btc-gate-recheck-2026-12-07-hosted-ci-only.json) records the owner decision to keep Linux isolation open and use hosted CI only as limited capability evidence. On the current Windows workstation, the Linux isolation wrapper returned `unverified`; WSL has no installed distribution, Docker `desktop-linux` has no reachable Linux daemon, and Podman/QEMU are absent. No target provisioning or daemon start was performed. The latest hosted artifact remains bounded evidence and does not prove owner-target isolation.

The same recheck confirms the Windows clock diagnostic is `query_failed` with `clock_error_bound_ms: null`, so prospective BTC receipt evidence remains ineligible for B3.1 or calibration. The existing 61-candle diagnostic replay passed integrity verification with zero network requests, `packet_eligible: false`, and `trading_action: none`. Hosted Jev remains synthetic-connectivity-only, authentic local Jev remains closed-as-unavailable, Qwen remains separately named, BTC packet egress remains disabled, and production remains paper-only/fail-closed. The GitHub connector found no open PRs. Focused BTC/runtime checks passed (`20 passed, 0 failed, 1 skipped` and `48 passed`).

The pushed checkpoint `01d8f80` passed CI `47701172924`, DevSecOps `47701172956`, and Security/package `47701172968`. The hosted Linux smoke in CI run `47701172924` used `ubuntu26` image `20261129.15.1` and reported `unavailable` because `/proc/self/uid_map` denied unprivileged user-namespace mapping; artifact `market-os-btc-assessor-linux-isolation` (ID `16008573526`, SHA-256 `bded78ce71af6f0893328188a441aa1c02e6054522ea0a8b200a2de2d8144b24`) is limited capability evidence only.

Next work is to obtain an approved supported Linux target and a synchronized accepted time source with a defensible capture-time uncertainty and freshness/invalidation policy; until then, keep both gates open and do not provision a target or send BTC packets to hosted Jev.

# 2026-12-07 — Dependency PR closure and graph checkpoint repair

PR129 (`@types/node` 26.6.11) and PR130 (`postcss` 8.5.34) were rebuilt on the current Next.js 16.5.0 baseline, passed their checks, merged under the Acceleratorer account, and had their source branches deleted. The source/CI checkpoint is `e846ae3`; graph publication is `05e7142`. CI `47692485493`, DevSecOps `47692485367`, and Security/package `47692485256` all pass. The one post-merge CI failure was a stale graph checkpoint from a squashed Dependabot branch; the graph metadata now points to the reachable source checkpoint and shared-knowledge validation passes.

The English Understand graph currently contains **845 analyzed files, 2,501 nodes, and 3,827 edges**. The graph, metadata, and fingerprint checkpoint is recorded in `.ua/meta.json`; the working tree and `origin/main` are synchronized and no PRs are open.

Goal boundaries remain unchanged: Market OS is authoritative for math, probability, calibration, stability, risk, fusion, and paper decisions; hosted Jev is synthetic-connectivity-only; Qwen is separately named and is not Jev; BTC packet egress remains disabled; and production remains paper-only/fail-closed. Owner-target Linux isolation and prospective BTC calibration with a defensible UTC error bound remain open gates.

Next work is to obtain an approved owner-target Linux environment and prospective UTC-bounded BTC observations. Until those gates close, preserve the hosted-only Jev boundary and fail-closed production behavior.

# 2026-12-06 — Production fail-closed probe reverified

The bounded production startup probe on `main` exited with code `1` before opening loopback port `18787`; the deployment wrapper rejected the run because an authentic local Jev identity is unavailable. Evidence is [`btc-production-fail-closed-probe-2026-12-06.json`](evidence/btc-production-fail-closed-probe-2026-12-06.json), with the refreshed completion audit in [`btc-goal-completion-audit-2026-12-06.json`](evidence/btc-goal-completion-audit-2026-12-06.json). Hosted Jev remains synthetic-connectivity-only, Qwen remains separately named, BTC packet egress remains disabled, and production remains paper-only/fail-closed.

The remaining open gates are unchanged: owner-target Linux isolation and prospective BTC calibration with a defensible UTC error bound. The probe was run from the repository root with no network, BTC market-data, Jev, or target-provisioning requests.

The English Understand graph was incrementally refreshed from source checkpoint `75ecc527ed5be6e674d03b6b33729f2147d7d5c6`; it now contains **845 analyzed files, 2,501 nodes, and 3,829 edges**. Symbol validation passed for the three changed evidence/document files.

# 2026-12-03 — Final CI/security/package checkpoint for e449af8

CI `47111666520`, DevSecOps `47111666569`, and Security/package `47111666513` all completed successfully for graph commit `e449af86c8c1e43c861e6b3e7f1c42c87c649dc8`. Offline tests, target-native BTC assessor runtimes, U6.4 packaging, U7/U8 evidence, security scans, container build, and read-only dashboard packaging passed. Evidence is [`btc-ci-release-evidence-2026-12-03-e449af8.json`](evidence/btc-ci-release-evidence-2026-12-03-e449af8.json) and [`btc-ci-security-package-2026-12-03-e449af8.json`](evidence/btc-ci-security-package-2026-12-03-e449af8.json).

The hosted Linux isolation artifact [`btc-local-assessor-linux-ci-2026-12-03-e449af8.json`](evidence/btc-local-assessor-linux-ci-2026-12-03-e449af8.json) remains `unavailable` because `ubuntu26` denied unprivileged UID mapping. This is limited hosted capability evidence and does not close owner-target Linux isolation. Prospective UTC-bounded BTC calibration remains open (`clock_error_bound_ms: null`). No PRs are open.
# 2026-12-03 — Graph metadata bound to latest documentation checkpoint

The English Understand graph has been incrementally refreshed after the CI/evidence and provenance updates. Its metadata is bound to source/docs checkpoint `8848c7cf01e5d3e0a4d08497834c43291c40db4a`; the graph contains **810 analyzed files, 2,466 nodes, and 3,818 edges**. The refresh passed symbol validation and the repository checks remain green.
# 2026-12-03 — Understand graph synchronized after 0c68631 evidence

The official incremental Understand flow was finalized after the latest CI/evidence update. The graph is published at synchronization commit `d2336d4`, with source/docs checkpoint `7fe7be618c76d51ea6479955cc7545e9cc76c8c6`. It contains **810 analyzed files, 2,466 nodes, and 3,818 edges**. Symbol validation, evidence validation, secret scan, shared-knowledge validation, and diff checks passed.

The current audit records CI `47103734957`, DevSecOps `47103734691`, and Security/package `47103734786`; hosted Linux isolation remains unavailable due to UID-map denial, and prospective UTC-bounded calibration remains open (`clock_error_bound_ms: null`).
# 2026-12-03 — Latest CI/security/package checkpoint for 0c68631

CI `47103734957`, DevSecOps `47103734691`, and Security/package `47103734786` all passed for source checkpoint `0c68631fbdce3fdd24f1368393d26e39667ffe7a`. Target-native BTC assessor runtimes, U6.4 Windows/Linux packaging, offline tests, security scans, U7 release catalog, and drift checks passed. Evidence is [`btc-ci-release-evidence-2026-12-03-0c68631.json`](evidence/btc-ci-release-evidence-2026-12-03-0c68631.json) and [`btc-ci-security-package-2026-12-03-0c68631.json`](evidence/btc-ci-security-package-2026-12-03-0c68631.json).

The hosted Linux isolation artifact [`btc-local-assessor-linux-ci-2026-12-03-0c68631.json`](evidence/btc-local-assessor-linux-ci-2026-12-03-0c68631.json) remains `unavailable`: `ubuntu26` image `20261122.9.1` denied unprivileged UID mapping (`unshare: write failed /proc/self/uid_map: Operation not permitted`). This is bounded hosted capability evidence only and does not verify owner-target Linux isolation. Keep the Linux gate open, as selected by the owner, and do not provision WSL, Docker, Podman, or QEMU.

The prospective BTC calibration gate also remains open because `clock_error_bound_ms` is null. Market OS remains authoritative for math, probability, calibration, stability, risk, fusion, and paper decisions; hosted Jev remains synthetic-connectivity-only; Qwen remains separately named; BTC packet egress remains disabled; and production remains paper-only/fail-closed. No PRs are open.
# 2026-12-03 — Graph checkpoint after fa37fa2 CI

The terminal-evidence source checkpoint is `fa37fa2af78c63999ac049235d67a958f711254e`; its Understand graph is published at synchronization commit `d5bae593bb164b563e2c3c947497eb8874010dbf`. CI `47099150467`, DevSecOps `47099150469`, and Security/package `47099150511` all passed for the source checkpoint. The run produced target-native U6.4 archives, U7/U8 evidence, and the hosted Linux isolation artifact; hosted Linux isolation remains unavailable because the runner denied unprivileged UID mapping.

Current graph counts are 807 analyzed files, 2,463 nodes, and 3,818 edges. Keep Market OS authoritative for math, probability, calibration, stability, risk, fusion, and paper decisions; hosted Jev synthetic-connectivity-only; Qwen separately named; BTC packet egress disabled; and production paper-only/fail-closed. Linux owner-target isolation and prospective UTC calibration remain open gates.

# 2026-12-03 — Terminal CI evidence for e4ef8a5

CI `47091180289`, DevSecOps `47091180501`, and Security/package `47091180621` all passed for source checkpoint `e4ef8a5c3b69389d045d603247d3c2f8577922ff`. Windows/Linux U6.4 hardening, embedded runtime packaging, U7 cross-target catalog, and same-run drift checks passed. Evidence is [`btc-ci-release-evidence-2026-12-03-e4ef8a5.json`](evidence/btc-ci-release-evidence-2026-12-03-e4ef8a5.json) and [`btc-ci-security-package-2026-12-03-e4ef8a5.json`](evidence/btc-ci-security-package-2026-12-03-e4ef8a5.json).

The hosted Linux isolation smoke remains `unavailable`: `ubuntu26` image `20261122.9.1` denied unprivileged UID mapping. The downloaded member hash is `e5e87d14003aa399b769ebebd63e3ec6a2deeb4f7341c89cb1ba34064656445d`; owner-target Linux isolation remains unverified. Prospective BTC calibration remains open because `clock_error_bound_ms` is null.
# 2026-12-03 — Understand graph synchronized at a9b8b15

The terminal evidence follow-up was incorporated through the official incremental Understand pipeline. Symbol validation passed for six changed files; the English graph contains **804 analyzed files, 2,460 nodes, and 3,818 edges**, with `.ua/meta.json`, `.ua/fingerprints.json`, `.ua/knowledge-graph.json`, and the preserved scan inventory bound to checkpoint `a9b8b15d83490c0c331c4d52ac577ff13fbac5f1`.

The terminal CI evidence is [`btc-ci-release-evidence-2026-12-03-3255566.json`](evidence/btc-ci-release-evidence-2026-12-03-3255566.json): CI `47071008216`, DevSecOps `47071008101`, and Security/package `47071008200` passed. U6.4 target-native packaging, U7 catalog, and same-run drift checks passed. Hosted Linux isolation remains unavailable because `ubuntu26` denied UID mapping; owner-target Linux isolation is unverified. Prospective BTC calibration remains open because `clock_error_bound_ms` is null.

Keep Market OS authoritative for math, probability, calibration, stability, risk, fusion, and paper decisions; hosted Jev synthetic-connectivity-only; Qwen separately named; BTC packet egress disabled; and production paper-only/fail-closed. No PRs are open.
# 2026-12-03 — Terminal CI evidence for 3255566

CI `47071008216`, DevSecOps `47071008101`, and Security/package `47071008200` all passed for source checkpoint `3255566fdd57d11b8fb1050e19928b96fdd9509c`. U6.4 Windows/Linux target-native runtime packaging, U7 cross-target release catalog, and same-run drift checks passed. Evidence is in [`btc-ci-release-evidence-2026-12-03-3255566.json`](evidence/btc-ci-release-evidence-2026-12-03-3255566.json) and [`btc-ci-security-package-2026-12-03-3255566.json`](evidence/btc-ci-security-package-2026-12-03-3255566.json).

The hosted Linux assessor smoke remains `unavailable`: `ubuntu26` image `20261129.15.1` denied unprivileged UID mapping (`unshare: write failed /proc/self/uid_map: Operation not permitted`). The downloaded artifact member hash is `16c0f0a6da8f962f6e318793fc57d9551bde5979b8955ec287e006a4771bd9bd`; see [`btc-local-assessor-linux-ci-2026-12-03-3255566.json`](evidence/btc-local-assessor-linux-ci-2026-12-03-3255566.json). Hosted CI remains limited capability evidence and does not prove owner-target Linux isolation.

The goal audit remains active: authentic local Jev is closed-as-unavailable, hosted Jev is synthetic-connectivity-only, Qwen is not Jev, BTC packet egress is disabled, and production is paper-only/fail-closed. Prospective BTC calibration remains open because `clock_error_bound_ms` is null. Refresh the English Understand graph after this documentation checkpoint, then keep the Linux isolation and UTC calibration gates open.
# 2026-12-03 — Current checkpoint after terminal CI and gate recheck

CI `47009001097`, DevSecOps `47009001118`, and Security/package `47009001069` all passed for source checkpoint `44fbd095c0dc7c1623a9f5b48910243c4e13c16c`. The full suite reports 754 passed, 10 skipped, and 0 failed. Linux/Windows release hardening and package jobs passed. See [`btc-ci-release-evidence-2026-12-03-44fbd09.json`](evidence/btc-ci-release-evidence-2026-12-03-44fbd09.json) and [`btc-ci-security-package-2026-12-03-44fbd09.json`](evidence/btc-ci-security-package-2026-12-03-44fbd09.json).

The hosted Linux assessor isolation smoke remains `unavailable`: `ubuntu26` denied unprivileged UID mapping (`unshare: write failed /proc/self/uid_map: Operation not permitted`). The artifact is recorded in [`btc-local-assessor-linux-ci-2026-12-03-47009001097.json`](evidence/btc-local-assessor-linux-ci-2026-12-03-47009001097.json). This is limited hosted CI evidence and does not prove owner-target isolation; keep that gate open.

The refreshed graph contains 801 analyzed files, 2,457 nodes, and 3,818 edges. Prospective BTC calibration also remains open because the local Windows clock is unsynchronized and `clock_error_bound_ms` is null. Keep hosted Jev synthetic-connectivity-only, Qwen separately named, BTC packet egress disabled, and production paper-only/fail-closed. The audit/evidence/graph follow-up is documentation-only; no new Jev or BTC packet request was made.

# 2026-12-03 — Previous synchronized checkpoint after Jev connectivity recheck

The latest completed CI, DevSecOps, and Security/package runs are recorded for
source commit `099d702`; their synchronized evidence is in
[`btc-ci-security-package-2026-12-03.json`](evidence/btc-ci-security-package-2026-12-03.json),
[`btc-ci-release-evidence-2026-12-03-099d702.json`](evidence/btc-ci-release-evidence-2026-12-03-099d702.json),
and [`btc-local-assessor-linux-ci-2026-12-03-46957282357.json`](evidence/btc-local-assessor-linux-ci-2026-12-03-46957282357.json).
The current `main` branch contains the synchronized audit and graph
checkpoint; the working tree and remote are kept aligned.
The latest
bounded hosted Jev probe is recorded in
[`jev-connectivity-2026-12-03.json`](evidence/jev-connectivity-2026-12-03.json):
one synthetic `jev-1.14.0` request, zero retries, paper-only `action: none`,
valid typed response, and local replay with zero network/provider requests.
It sent no BTC packet or MiniRAG context and does not qualify B3.1, establish a
market probability, or prove a local Jev runtime.

The current completion audit is
[`btc-goal-completion-audit-2026-12-03.json`](evidence/btc-goal-completion-audit-2026-12-03.json).
Market OS remains authoritative for math, probability, calibration, stability,
risk, fusion, and paper decisions; Qwen remains a separately named local
evidence assessor and is not Jev. Production is paper-only and fail-closed.

The English Understand graph is synchronized at the source checkpoint recorded in `.ua/meta.json`
and contains 798 analyzed files, 2,454 nodes, and 3,818 edges. Two
requirements remain open: owner-target Linux isolation and a prospective BTC
packet with a defensible UTC error bound. The current Windows host still has no
WSL, Docker, Podman, or QEMU target, and W32Time is stopped/manual with
`clock_error_bound_ms: null`. The next action is to obtain an approved Linux
target and qualified prospective clock evidence; until then keep hosted Jev
synthetic-connectivity-only, BTC packet egress disabled, and deployment closed.

# 2026-12-03 — Terminal CI/security/package completion for graph commit dd2aca6

CI `46925942527`, DevSecOps `46925942447`, and Security/package `46925942440` all passed for `dd2aca6555e6cd1e99ce5fc4f28d6ba384d047e0`. CI passed offline tests, Windows/Linux U6.4 hardening, runtime packaging, container/dashboard packaging, release contract, and U7 catalog. The hosted Linux isolation artifact remains `unavailable` because `unshare` could not write `/proc/self/uid_map`; the result is bounded hosted capability evidence only.

Evidence: [`btc-ci-release-evidence-2026-12-02-dd2aca6.json`](evidence/btc-ci-release-evidence-2026-12-02-dd2aca6.json), [`btc-ci-security-package-2026-12-02-dd2aca6.json`](evidence/btc-ci-security-package-2026-12-02-dd2aca6.json), and [`btc-local-assessor-linux-ci-2026-12-02-dd2aca6.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-dd2aca6.json). The graph checkpoint contains 778 analyzed files, 2,434 nodes, and 3,818 edges.

The goal remains active: authentic local Jev is closed-as-unavailable, hosted Jev is synthetic-connectivity-only, Qwen is not Jev, BTC packet egress is disabled, production is paper-only/fail-closed, and owner-target Linux isolation plus prospective UTC-bounded calibration remain open.

# 2026-12-02 — Terminal CI/security/package completion for graph commit 894e911

CI `46909055996`, DevSecOps `46909055560`, and Security/package `46909055532` all completed successfully for `894e9116cf20288605741bd5cebc9556acd4a78f`. CI covered offline tests, target-native Windows/Linux U6.4 hardening, embedded CPython runtime verification, container build, read-only dashboard packaging, release contract, and U7 cross-target release catalog. The release catalog and drift audit passed with signed Windows/Linux artifacts and consistent paper-only, loopback-only, read-only boundaries.

The redacted records are [`btc-ci-release-evidence-2026-12-02-46909055996.json`](evidence/btc-ci-release-evidence-2026-12-02-46909055996.json), [`btc-ci-security-package-2026-12-02-46909055996.json`](evidence/btc-ci-security-package-2026-12-02-46909055996.json), and [`btc-local-assessor-linux-ci-2026-12-02-46909055996.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-46909055996.json). The hosted Linux smoke remains `unavailable` because the `ubuntu26` runner denied unprivileged user-namespace UID mapping; its digest was verified through the GitHub API and a local ZIP hash. This is bounded hosted capability evidence and does not close owner-target Linux isolation.

The goal remains active: authentic local Jev is closed-as-unavailable, hosted Jev is synthetic-connectivity-only, Qwen is not Jev, BTC packet egress is disabled, production is paper-only/fail-closed, and owner-target Linux isolation plus prospective UTC-bounded calibration remain open.

# 2026-12-02 — Understand incremental refresh finalized

The docs and evidence refresh was incorporated into the Understand graph with
`PARTIAL_UPDATE`. Symbol validation passed for all five changed files. The
finalized graph contains 775 analyzed files, 2,431 nodes, and 3,818 edges;
`.ua/meta.json`, `.ua/fingerprints.json`, and `.ua/knowledge-graph.json` are
ready to be committed with the documentation checkpoint. The remaining goal
boundaries are unchanged: hosted Jev is synthetic connectivity only, Qwen is
not Jev, BTC packet egress is disabled, production is paper-only/fail-closed,
and owner-target Linux isolation plus prospective UTC-bounded calibration stay
open.

# 2026-12-02 — CI release, DevSecOps, and U7/U8 evidence synchronized

The current `main` commit `54b3fae6d503e5d6b1d545cc8c8bb9cfdd43e240` passed
CI run `46896977229`, DevSecOps run `46896977939`, and Security/package run
`46896977242`. CI passed offline tests, Windows/Linux U6.4 hardening, runtime
packaging, container build, dashboard packaging, release contract, and U7
release catalog. DevSecOps passed CodeQL, IaC, Trivy, and SBOM checks.

The synchronized release evidence is
[`btc-ci-release-evidence-2026-12-02-46896977229.json`](evidence/btc-ci-release-evidence-2026-12-02-46896977229.json).
Its artifact set includes the Linux and Windows assessor runtimes and the U7/U8
catalog/evidence bundles. The hosted Linux isolation artifact is also recorded
in [`btc-local-assessor-linux-ci-2026-12-02-46896977229.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-46896977229.json):
the runner denied unprivileged user-namespace UID mapping, so the result is
`unavailable` and remains limited hosted capability evidence. It does not close
the owner-target Linux gate.

No goal boundary changes: authentic local Jev remains closed-as-unavailable,
hosted Jev remains synthetic-connectivity-only, Qwen is not Jev, BTC packet
egress remains disabled, and production remains paper-only/fail-closed. The
remaining open gates are owner-target Linux isolation and a prospective BTC
packet with a defensible UTC error bound for B3.1/calibration.

# 2026-12-02 — Pinned Windows assessor health and Jev probe rerun

- Re-ran `btc-paper local-assessor health` with the exact pinned
  `.market_os/runtimes/btc-assessor-py311/python.exe` (CPython 3.11.18).
  The local Qwen assessor is `healthy` on CPU with Windows AppContainer zero
  network capabilities and Windows Job Object limits of 25% CPU and 6 GiB
  commit. Evidence is
  [`btc-local-assessor-health-pinned-runtime-2026-12-02.json`](evidence/btc-local-assessor-health-pinned-runtime-2026-12-02.json).
- The latest approved synthetic hosted Jev probe is preserved separately as
  [`jev-connectivity-2026-12-02-rerun.json`](evidence/jev-connectivity-2026-12-02-rerun.json): one request,
  zero retries, valid `jev-1.14.0`, replay verified with zero network/provider
  requests, and estimate-only cost `$0.0000089775`. No BTC, MiniRAG, raw key,
  or raw provider body was stored or sent.
- This does not change the boundary: Qwen is not Jev, hosted Jev is synthetic
  connectivity only, BTC packet egress remains disabled, and production stays
  paper-only/fail-closed. Linux owner-target isolation and prospective
  UTC-bounded packet calibration remain open.

# Production fail-closed probe — 2026-12-02 08:31 UTC

A fresh bounded production startup probe on `main` (`0f00c13`) exited with code
`1` before opening port `18787` because the authentic local Jev gate is
unavailable. The redacted record is
[`btc-production-fail-closed-probe-2026-12-02.json`](evidence/btc-production-fail-closed-probe-2026-12-02.json).
Focused deployment/runtime checks passed (`22 passed, 1 skipped`), and the full
Python suite passed (`756 passed, 8 skipped`). This reconfirms production
fail-closed, paper-only operation, hosted Jev synthetic-connectivity-only, and
BTC packet egress disabled.

The remaining open gates are unchanged: owner-target Linux isolation and a
prospective BTC packet with a defensible UTC error bound for B3.1/calibration.
Hosted Linux CI is limited capability evidence because its runner denied
unprivileged user-namespace UID mapping; it does not close the owner-target
gate.

## Hosted Jev connectivity probe — 2026-12-02

An explicitly approved synthetic TypeSafe connectivity probe completed against
`https://api.typesafe.ai/v1/systemone` using requested/resolved model
`jev-1.14.0`. It made exactly one request, used no BTC packet or market
observation, remained paper-only with `action: none`, and recorded an estimated
input cost of `$0.0000089775` against the `$0.05` probe ceiling. The saved
response passed the typed validator and offline replay returned `verified` with
zero network/provider requests. See
[evidence/jev-connectivity-2026-12-02.json](evidence/jev-connectivity-2026-12-02.json).

This is hosted connectivity evidence only. It does not prove an authentic local
Jev runtime, local weights, VPC/on-prem deployment, BTC packet eligibility,
calibration, or permission to send BTC packets to Jev. Keep the local Jev gate
open and preserve the Qwen-not-Jev boundary under ADR-0058.

## Gate recheck — 2026-12-02 08:07 UTC

A read-only recheck recorded [`btc-gate-recheck-2026-12-02.json`](evidence/btc-gate-recheck-2026-12-02.json). WSL is not installed and Docker, Podman, and QEMU are missing; the Linux isolation wrapper returned typed `unverified` on this Windows host. `w32time` is stopped/manual and the Market OS clock diagnostic returned `query_failed` with `clock_error_bound_ms: null`. No network, BTC, Jev, service, registry, package, or target mutation occurred. Keep Linux owner-target isolation and prospective packet calibration open; production remains paper-only and fail-closed.

## Current collaborator checkpoint — 2026-12-02 — terminal CI, DevSecOps, and security/package runs

CI run `46789104961`, DevSecOps run `46789105080`, and Security/package run `46789105063` all completed successfully for `1ec62a55b52d03322d20548e4464bc421dcecf21`. The CI run passed offline tests, target-native Windows/Linux U6.4 hardening, container build, dashboard packaging, release contract, and U7 release catalog.

The downloaded hosted Linux isolation artifact is [`btc-local-assessor-linux-ci-2026-12-02-46789104961.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-46789104961.json); it reports `status=unavailable` because `unshare` could not write `/proc/self/uid_map` on `ubuntu26`. This is bounded hosted capability evidence only and does not close owner-target Linux isolation. Keep the Linux gate and prospective UTC-bounded BTC calibration gate open; authentic local Jev remains closed-as-unavailable, hosted Jev remains synthetic-connectivity-only, Qwen remains separate, BTC packet egress remains disabled, and production remains paper-only/fail-closed. The redacted terminal-run register is [`btc-ci-security-package-2026-12-02-46789104961.json`](evidence/btc-ci-security-package-2026-12-02-46789104961.json).

## Current collaborator checkpoint — 2026-12-02 — production fail-closed probe on current main

A bounded production startup probe on current `main` (`e97f2fe`) exited with code `1` before opening a listener because the authentic local Jev gate is unavailable; the target port remained closed. Evidence is [`btc-production-fail-closed-probe-2026-12-01.json`](evidence/btc-production-fail-closed-probe-2026-12-01.json). This reconfirms production fail-closed, paper-only operation, hosted Jev synthetic-connectivity-only, and BTC packet egress disabled. Linux owner-target isolation and prospective packet calibration remain open.

## Current collaborator checkpoint — 2026-12-02 — graph synchronized at 8224087

The clock and goal-audit evidence are now included in the Understand graph at commit `8224087`: 758 analyzed files, 2,414 nodes, and 3,818 edges. Local shared-knowledge, evidence, secret-scan, and diff checks pass. Push-triggered CI run `46751370405` and DevSecOps run `46751370437` are still in progress; the prior full CI run `46743601120` passed. The fresh clock record shows W32Time running but unsynchronized (`Local CMOS Clock`, stratum 0, no successful sync), so `clock_error_bound_ms` remains null. Keep Linux owner-target isolation and prospective calibration open, production fail-closed, paper-only, and BTC packet egress disabled.

## Current collaborator checkpoint — 2026-12-02 — clock service running but not synchronized

A fresh read-only clock recheck found Windows `w32time` **Running** with startup type `Manual`, but `w32tm` reports `Local CMOS Clock`, leap indicator `3 (not synchronized)`, stratum `0`, no successful sync, and a pending `time.windows.com` peer. Market OS returned `status=observed` but intentionally kept `clock_error_bound_ms: null`; no defensible UTC bound exists, so no prospective BTC packet is eligible for B3.1 or calibration. Evidence is [`btc-clock-recheck-2026-12-01-running-unsynced.json`](evidence/btc-clock-recheck-2026-12-01-running-unsynced.json). No service, clock, registry, BTC, Jev, package, or target mutation was performed.

The latest CI run `46743601120` for `95ee480` passed all jobs, including Windows/Linux hardening and U7 release catalog. Linux owner-target isolation remains open because this Windows workstation still has no usable Linux target; hosted CI remains limited evidence. Production stays fail-closed, paper-only, and BTC packet egress remains disabled.

## Current collaborator checkpoint — 2026-12-02 — latest CI pass after graph checkpoint repair

CI run `46740078983` for commit `04c9f23` passed all jobs, including offline
tests, Windows/Linux U6.4 hardening, container build, dashboard packaging,
release contract, and U7 release catalog. An earlier run `46739783641` failed
only because the docs/evidence changes had not yet been reflected in the
Understand checkpoint; the graph refresh and subsequent run resolved that
freshness failure. The latest Linux smoke remains unavailable because the
hosted runner denied unprivileged user-namespace UID mapping. Keep Linux
owner-target isolation and prospective calibration open, production
fail-closed, paper-only, and BTC packet egress disabled.

## Current collaborator checkpoint — 2026-12-02 — latest gate recheck remains blocked

The latest read-only recheck recorded in
[`btc-gate-recheck-2026-12-01-latest.json`](evidence/btc-gate-recheck-2026-12-01-latest.json)
again found W32Time `Stopped/Manual`; the Market OS clock diagnostic returned
`query_failed` with `clock_error_bound_ms: null`. The Linux isolation command
returned `status=unverified` because the owner host is Windows, with WSL,
Docker, Podman, and QEMU unavailable. No service, clock, registry, package,
target, BTC, or Jev mutation occurred. Keep both gates open and production
fail-closed.
## Current collaborator checkpoint — 2026-12-02 — final graph CI run complete

CI run `46731870091` for graph commit `555332b` completed successfully across
offline tests, Windows/Linux U6.4 hardening, container build, dashboard
packaging, release contract, and U7 release catalog. Its Linux smoke artifact
is recorded in [`btc-local-assessor-linux-ci-2026-12-02-555332b.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-555332b.json) and remains
`status=unavailable` because the hosted `ubuntu26` runner denied unprivileged
user-namespace UID mapping. This is limited hosted capability evidence, not
owner-target isolation. Keep both open gates, production fail-closed,
paper-only, and BTC packet egress disabled.

## Current collaborator checkpoint — 2026-12-02 — graph refresh commit CI complete

Understand graph refresh commit `c2aea1b` is synchronized with `origin/main`.
The graph covers 754 files, 2,410 nodes, and 3,818 edges; local shared-knowledge,
evidence, secret-scan, and diff checks passed. CI run `46727545319` completed
successfully across offline tests, target-native Windows/Linux U6.4 hardening,
container build, dashboard packaging, release contract, and U7 release catalog.
Its hosted Linux isolation smoke remains `status=unavailable` because the runner
denied unprivileged user-namespace UID mapping; this is limited hosted evidence,
not owner-target isolation. Keep the Linux gate and prospective calibration gate
open, production fail-closed, paper-only, and BTC packet egress disabled.

## Current collaborator checkpoint — 2026-12-02 — CI run 46716706236 complete

CI run `46716706236` for commit `a4dc2d9274d970db9a78b1712a16379ce1de19cd` completed successfully across offline tests, U6.4 target-native Windows/Linux hardening, container build, read-only dashboard packaging, and U7 release catalog. Its Linux isolation smoke again reported `status=unavailable` because the hosted `ubuntu26` runner denied unprivileged user-namespace UID mapping. Hosted CI remains limited capability evidence and does not close owner-target Linux isolation. Keep the Linux gate open, production fail-closed, paper-only, and BTC packet egress disabled.

## Current collaborator checkpoint — 2026-12-02 — CI run 46709408623 complete

CI run `46709408623` for commit `2d1b3b699621cca2da01c539bb22ff3bf274f3c2` completed successfully across offline tests, U6.4 target-native Windows/Linux hardening, container build, read-only dashboard packaging, and U7 release catalog. The Linux isolation smoke artifact again reported `status=unavailable` because the `ubuntu26` hosted runner denied unprivileged user-namespace UID mapping. Hosted CI remains limited capability evidence and does not close owner-target Linux isolation. Keep the Linux gate open, production fail-closed, paper-only, and BTC packet egress disabled.

## Current collaborator checkpoint — 2026-12-02 — final CI run

CI run `46705306712` for commit `5b0290d04355e7bde0188e886765c78b9e2f6704` completed successfully: offline tests, U6.4 Windows/Linux hardening, container build, read-only dashboard package, and U7 release catalog all passed. The final Linux smoke artifact is recorded in [`btc-local-assessor-linux-ci-2026-12-02-final-main.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-final-main.json); it again reports `status=unavailable` because the `ubuntu26` host denied unprivileged user-namespace UID mapping. Hosted CI remains limited capability evidence and does not close owner-target Linux isolation. Keep the Linux gate open, production fail-closed, paper-only, and BTC packet egress disabled.

## Current collaborator checkpoint — 2026-12-02 — current-main CI recheck

CI run `46696039037` for commit `b093298d217363e35a44d2087f93408e56758801` completed successfully. Its Linux isolation artifact is recorded in [`btc-local-assessor-linux-ci-2026-12-02-main.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-main.json): the hosted `ubuntu26` runner again returned `status=unavailable` because unprivileged user-namespace UID mapping was denied. This remains limited hosted capability evidence, not owner-target isolation. Keep the Linux gate open, production fail-closed, paper-only, and BTC packet egress disabled.

# Next Work Handoff — BTC MiniRAG and recorded Jev evidence path

## Current collaborator checkpoint — 2026-12-01 — current-main Linux smoke unavailable

The current `main` CI run `46688450372` completed successfully and published
the Linux isolation artifact, but the live smoke recorded `status=unavailable`:
the `ubuntu26` runner denied unprivileged user-namespace UID mapping. This is
stronger current evidence that hosted CI cannot close the Linux isolation gate.
The sanitized record is
[`btc-local-assessor-linux-ci-2026-12-01-main.json`](evidence/btc-local-assessor-linux-ci-2026-12-01-main.json).
Keep the owner-target gate open, do not treat this as an isolation pass, and do
not provision a target without a new owner decision.

## Current collaborator checkpoint — 2026-12-01 — hosted Jev smoke #18 valid

The owner-requested bounded hosted Jev smoke ran through the system Python
connectivity runtime using the saved `TYPESAFE_API_KEY`. It sent one synthetic
`jev-1.14.0` request, used paper-only mode, zero retries, and the exact `$0.05`
estimate guard. TypeSafe returned a valid response after 436 ms; the local
estimate was `$0.0000089775`. Evidence is
[`jev-hosted-synthetic-connectivity-2026-12-01-user-probe-18.json`](evidence/jev-hosted-synthetic-connectivity-2026-12-01-user-probe-18.json).

The immutable local replay returned `replayed=true` with zero network and
provider requests. No BTC packet, MiniRAG context, project data, raw provider
body, or credential was stored or transmitted. This confirms the hosted API
connectivity seam only. It does not establish local Jev, qualify B3.1, or
relax the local-backend, Linux-target, or prospective-packet gates. Production
remains fail-closed and paper-only.

## Current collaborator checkpoint — 2026-12-01 — owner keeps Linux target gate open

The owner chose to keep the Linux isolation gate open and use the hosted Linux
CI report only as limited capability evidence. This work does not provision
WSL, Docker, Podman, QEMU, or an external Linux host. The owner-target check
therefore remains unverified, production remains fail-closed, and the next
Linux step requires an explicitly approved supported target.

## Current collaborator checkpoint — 2026-12-01 — local Jev gate closed as unavailable

TypeSafe Support's authenticated response, recorded in
[`typesafe-jev-local-runtime-vendor-response-2026-11-29.md`](research/typesafe-jev-local-runtime-vendor-response-2026-11-29.md),
states that Jev is currently hosted-only and that TypeSafe cannot provide an
on-premises, VPC, or local package that runs without TypeSafe service calls.
The bounded workstation inventory found no vendor-authenticated local Jev
runtime, weights, or manifest; the only Jev-named local data are hosted
connectivity reservation/replay stores. Closure evidence is
[`btc-local-jev-hosted-only-closure-2026-12-01.json`](evidence/btc-local-jev-hosted-only-closure-2026-12-01.json).

Treat the local Jev availability gate as **closed-as-unavailable**, not as a
claim that a private undisclosed commercial offer cannot exist. Keep hosted Jev
synthetic-connectivity-only, keep BTC packets and MiniRAG context local, and
keep Qwen explicitly separate from Jev. Production remains fail-closed because
the local backend gate still requires an authentic local Jev identity, verified
target isolation, and prospective packet/calibration evidence. The full Python
suite passed 756 tests with 8 skips.

## Current collaborator checkpoint — 2026-12-01 — completion audit

The requirement-by-requirement audit is recorded in
[`btc-goal-completion-audit-2026-12-01.json`](evidence/btc-goal-completion-audit-2026-12-01.json).
Windows artifact identity, health/egress boundary, resource limits,
persistence/replay, typed failure/abstention, hosted Jev synthetic connectivity,
and production fail-closed startup are evidenced. The contacted TypeSafe local
Jev gate is closed-as-unavailable; two requirements remain open: Linux target
isolation is unverified because this workstation has no Linux target, and no
prospective packet with a defensible UTC error bound has reached B3.1/calibration.
Keep production fail-closed,
paper-only, and BTC packet egress disabled.

## Current collaborator checkpoint — 2026-12-01 — production fail-closed runtime check

A direct runtime check confirmed the production boundary: `market-os serve`
exited before opening a listener with `local backend gate requires an authentic
local Jev identity`. The same wrapper in explicit `preflight` mode reached
`/readyz`, stopped cleanly, and left no listener. Evidence is
[`btc-production-preflight-runtime-check-2026-12-01.json`](evidence/btc-production-preflight-runtime-check-2026-12-01.json).

Preflight is a bounded lifecycle probe only. It does not relax the authentic
local Jev, Linux target-isolation, prospective packet, calibration, or paper
only gates. Hosted Jev remains synthetic connectivity only and BTC packet
egress remains disabled.

## Current collaborator checkpoint — 2026-12-01 — Linux target availability rechecked

A direct workstation inventory found Windows only: `wsl.exe --status` reports
WSL is not installed, and no Docker, Podman, or QEMU executable is available.
The Market OS isolation command
`python -m market_os.cli btc-paper local-assessor isolation` returned exit code
2 with `status=unverified` because Linux isolation was requested on a
non-Linux host. The sanitized record is
[`btc-linux-target-availability-check-2026-12-01.json`](evidence/btc-linux-target-availability-check-2026-12-01.json).

This is a stronger local-host check, but it does not turn hosted Linux CI into
owner-target evidence. No package was installed and no external target was
contacted. Keep the Linux isolation gate open, production fail-closed, and the
hosted Jev/Qwen boundaries unchanged.
## Current collaborator checkpoint — 2026-12-01 — bounded BTC diagnostic capture replayed

With owner approval for a 60-minute diagnostic window, the local Binance public
adapter completed run `btc-live-20261201T085448Z-90d1247b`: 20 requests, zero
failed polls, zero retries, and 61 newly closed BTCUSDT Spot 1m candles. Raw
`candles.jsonl`, `polls.jsonl`, and `manifest.json` remain local under the
ignored `.market_os/` store; their sizes and SHA-256 hashes are recorded in
[`btc-realtime-diagnostic-capture-2026-12-01.json`](evidence/btc-realtime-diagnostic-capture-2026-12-01.json).

The current-code offline replay verified integrity with zero network requests,
61 candles, and replay fingerprint
`3c632dea3471e7e0c41009d0e2e94ada941220b45ac57bf9b1f74907f5843510`. The run
records local receipt timestamps only. Its bounded clock diagnostic failed on
each poll, so `clock_error_bound_ms` remains `null`, source publication time
remains unknown, and `packet_eligible` is `false`. This diagnostic sample is
not eligible for B3.1, B2 calibration, Market OS fusion, or paper decisions.
No BTC packet or MiniRAG context was sent to Jev or another hosted provider.

## Current collaborator checkpoint — 2026-12-01 — local backend gate audit

The current owner workstation audit confirms the Windows local Qwen backend is
healthy with zero AppContainer network capabilities, a 25% CPU cap, and a 6 GiB
Job Object commit cap. Focused local-assessor, Linux-isolation, and deployment
guard tests passed 43/43 with one platform skip. Production startup still fails
closed before process creation because authentic local Jev is unavailable.

Linux target-host isolation remains `unverified` because this workstation is not
Linux and has no local Linux target. The gate therefore remains open with the
same three reasons: Linux target isolation, authentic local Jev availability,
and prospective market packet/calibration evidence. The redacted audit is
[`btc-local-backend-gate-audit-2026-12-01.json`](evidence/btc-local-backend-gate-audit-2026-12-01.json).

## Current collaborator checkpoint — 2026-12-01 — hosted Jev smoke #17 valid

The owner-requested bounded hosted Jev smoke ran through the system Python
3.12 connectivity runtime using the saved `TYPESAFE_API_KEY`. It sent one
synthetic `jev-1.14.0` request, used paper-only mode, zero retries, and the
exact `$0.05` estimate guard. TypeSafe returned a valid response after 641 ms;
the local estimate was `$0.0000089775`. Evidence is
[`jev-hosted-synthetic-connectivity-2026-12-01-user-probe-17.json`](evidence/jev-hosted-synthetic-connectivity-2026-12-01-user-probe-17.json).

The immutable local replay returned `replayed=true` with zero network and
provider requests. No BTC packet, MiniRAG context, project data, raw provider
body, or credential was stored or transmitted. This confirms the hosted API
connectivity seam only. It does not establish local Jev, qualify B3.1, or
relax the hard requirement to complete and verify the local backend completely
before any production deployment or hosted packet assessment. The pinned
local-assessor egress rule remains unchanged.

## Current collaborator checkpoint — 2026-11-30 — pinned local Qwen rerun with corrected runtime invocation

Using the exact pinned CPython 3.11.18 executable and the existing Windows
CUDA runtime bundle, local assessor health returned `healthy`: Qwen remained
`local_qwen_evidence_assessor`, llama.cpp `b12478`, Windows AppContainer had
zero network capabilities, and the Windows Job Object enforced 25% CPU and
6 GiB commit limits. A fresh synthetic packet assessment completed in 69.2 s
with typed support labels `unsupported`/`supported`, agreement labels
`contradiction`/`agreement`, and packet-level `abstained` because the model
recommended abstention. The result remained advisory-only and ineligible for
Market OS fusion or paper decisions. Redacted evidence is
[`btc-local-assessor-current-synthetic-assessment-rerun-2026-11-30.json`](evidence/btc-local-assessor-current-synthetic-assessment-rerun-2026-11-30.json).

The same pinned runtime replayed run `e672c063c2409dedbf771310295b451c` with
`status=verified`, zero network requests, and zero inference calls. This is a
current Windows synthetic backend rerun only; Qwen is not Jev, Linux target
isolation remains unverified, and deployment stays gated.

## Current collaborator checkpoint — 2026-12-01 — hosted Jev smoke #16 valid

The owner-requested bounded hosted Jev smoke ran through the system Python
3.12 connectivity runtime using the saved `TYPESAFE_API_KEY`. It sent one
synthetic `jev-1.14.0` request, used paper-only mode, zero retries, and the
exact `$0.05` estimate guard. TypeSafe returned a valid response after 448 ms;
the local estimate was `$0.0000089775`. Evidence is
[`jev-hosted-synthetic-connectivity-2026-12-01-user-probe-16.json`](evidence/jev-hosted-synthetic-connectivity-2026-12-01-user-probe-16.json).

The immutable local replay returned `replayed=true` with zero network and
provider requests. No BTC packet, MiniRAG context, project data, raw provider
body, or credential was stored or transmitted. This confirms the hosted API
connectivity seam only. It does not establish local Jev, qualify B3.1, or
relax the hard requirement to complete and verify the local backend before
production deployment. The pinned local-assessor egress rule remains
unchanged.

## Current collaborator checkpoint — 2026-11-30 — hosted Jev smoke #15 valid

The owner-requested bounded hosted Jev smoke ran through the system Python
3.12 connectivity runtime using the saved `TYPESAFE_API_KEY`. It sent one
synthetic `jev-1.14.0` request, used paper-only mode, zero retries, and the
exact `$0.05` estimate guard. TypeSafe returned a valid response after 465 ms;
the local estimate was `$0.0000089775`. Evidence is
[`jev-hosted-synthetic-connectivity-2026-11-30-user-probe-15.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-15.json).

The immutable local replay returned `replayed=true` with zero network and
provider requests. No BTC packet, MiniRAG context, project data, raw provider
body, or credential was stored or transmitted. This confirms the hosted API
connectivity seam only. It does not establish local Jev, qualify B3.1, or
relax the hard requirement to complete and verify the local backend before
production deployment. The pinned local-assessor egress rule remains
unchanged.

## Current collaborator checkpoint — 2026-11-30 — pinned local Qwen continuation run

The pinned CPython 3.11.18 Windows local assessor completed a fresh synthetic
B3.1 packet run. The assessor identity remained
`local_qwen_evidence_assessor` with Qwen/Qwen3-4B-GGUF and llama.cpp-b12478;
the typed result was packet-level `abstained`, with support labels
`unsupported`/`supported` and agreement labels `contradiction`/`agreement`.
The result remained advisory-only and ineligible for Market OS fusion or paper
decisions. Evidence is
[`btc-local-assessor-current-synthetic-assessment-continuation-2026-11-30.json`](evidence/btc-local-assessor-current-synthetic-assessment-continuation-2026-11-30.json).

The persisted run replayed as `verified` with zero network requests and zero
inference calls. Current health reported Windows AppContainer zero network
capabilities plus Windows Job Object limits of 25% CPU and 6 GiB commit. The
packet and citations were synthetic and local; no hosted Jev call occurred.
Qwen remains explicitly not Jev.

## Current collaborator checkpoint — 2026-11-30 — hosted Jev smoke #14 valid from connectivity runtime

The bounded hosted Jev smoke was retried with the system Python connectivity
runtime because the pinned local-assessor CPython is intentionally covered by
the outbound-block firewall rule. The request used the saved `TYPESAFE_API_KEY`,
`jev-1.14.0`, the fixed synthetic question, paper-only mode, one request, zero
retries, and the exact `$0.05` estimate guard. TypeSafe returned a valid response
after 433 ms; the estimated cost was `$0.0000089775`. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-30-user-probe-14.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-14.json).

The immutable local replay returned `replayed=true`, zero network requests, and
zero provider requests. No BTC packet, MiniRAG context, project data, raw
provider body, or credential was stored or transmitted. This confirms the
hosted Jev API seam when called from the connectivity runtime. It does not
establish local Jev, change the local Qwen identity, or relax the production
gate. The pinned local-assessor egress rule remains unchanged.

## Current collaborator checkpoint — 2026-11-30 — hosted Jev smoke #13 transport retry

The saved `TYPESAFE_API_KEY` was present and used only for one bounded,
synthetic `jev-1.14.0` connectivity retry. It used paper-only mode, one
request, zero retries, and the exact `$0.05` estimate guard, but no provider
response was received; the adapter recorded a typed `transport` failure after
about 105 ms. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-30-user-probe-13.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-13.json).

The immutable local replay returned `replayed=true`, zero network requests,
and zero provider requests. No BTC packet, MiniRAG context, project data, raw
provider body, or credential was stored or transmitted. This confirms the
bounded failure and replay path; it does not establish local Jev or alter the
local-backend-before-deployment gate.

## Current collaborator checkpoint — 2026-11-30 — hosted Jev smoke #12 transport failure

The saved `TYPESAFE_API_KEY` was present and used only for one bounded,
synthetic `jev-1.14.0` connectivity request. The request used the exact
`$0.05` estimate guard, paper-only mode, one request, and zero retries, but no
provider response was received; the adapter recorded a typed `transport`
failure. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-30-user-probe-12.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-12.json).

The immutable local replay returned `replayed=true`, zero network requests,
and zero provider requests. No BTC packet, MiniRAG context, project data, raw
provider body, or credential was stored or transmitted. Hosted Jev remains an
optional connectivity test seam; this transient transport result does not
establish local Jev or change the production gate.

The owner goal keeps the order explicit: complete and verify the local backend
fully before deployment or any hosted packet assessment. That gate includes
pinned runtime/model identity, artifact integrity, durable persistence and
replay, bounded resources, health and egress checks, and typed
failure/abstention behavior. Qwen remains separately named and Market OS owns
math, probability, calibration, stability, risk, and paper decisions.

## Current collaborator checkpoint — 2026-11-30 — hosted Jev smoke #10

The saved `TYPESAFE_API_KEY` was used only for one bounded synthetic
`jev-1.14.0` connectivity request. The response was valid after 415 ms with
484 input tokens and 92 output tokens; the local estimate was `$0.0000089775`
and the action was `none`. Immediate replay returned zero network and provider
requests. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-30-user-probe-10.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-10.json).

No BTC packet, MiniRAG context, project data, raw provider body, or credential
was stored or transmitted. Hosted Jev remains a connectivity test seam only;
local backend completion and verification are still required before any
production deployment or packet assessment.

## Current collaborator checkpoint — 2026-11-30 — hosted Jev smoke #9 and direct-startup gate

The saved `TYPESAFE_API_KEY` was present and used only for one bounded,
synthetic `jev-1.14.0` connectivity request. The response was valid after
845 ms with 484 input tokens and 92 output tokens; the local estimate was
`$0.0000089775` and the action was `none`. Immediate replay returned
`replayed=true` with zero network and provider requests. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-30-user-probe-9.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-9.json).
No BTC packet, MiniRAG context, project data, raw provider body, or credential
was stored or transmitted.

The production gate is now enforced at every direct service startup seam:
`market_os.cli serve`, `apps.gateway`, and `market_os.api.serve`. Production
is the default and fails before creating a listener or child process while the
local backend gate is open. The deployment probe and bounded lifecycle tests
use explicit `preflight` mode; this is not production readiness.

## Current collaborator checkpoint — 2026-11-30 — owner-requested hosted Jev API smoke #8

The saved `TYPESAFE_API_KEY` was present and used only for the bounded
synthetic connectivity request; its value was never printed, persisted, or
included in an evidence artifact. The CLI ran one `jev-1.14.0` request through
the documented TypeSafe endpoint with the fixed
`btc.connectivity.synthetic-descriptive.v1` contract, paper-only mode, zero
retries, and the exact `$0.05` estimate guard. The response was valid after
544 ms with 484 input tokens and 92 output tokens; the local estimate was
`$0.0000089775` and the action was `none`.

The immediate read-only replay returned `replayed=true`, zero network
requests, and zero provider requests. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-30-user-probe-8.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-8.json).
It contains no BTC packet, MiniRAG context, project data, raw provider body,
or credential. This proves hosted connectivity and durable replay only; it
does not establish local Jev or authorize hosted BTC-packet assessment.

Owner sequencing remains a hard gate: finish and verify the local backend
completely before any deployment work. The gate includes pinned runtime/model
identity, artifact integrity, durable persistence/replay, bounded resources,
health and egress checks, and typed failure/abstention behavior. Keep Qwen
separately named and Market OS authoritative for math, probability,
calibration, stability, risk, and paper decisions.

The deployment wrapper now enforces that sequencing at runtime. Its default
`production` mode reads the local-backend evidence and fails before child
process creation while `deployment_ready` is false, the gate is open, or
authentic local Jev is unavailable. The bounded deployment probe uses explicit
`preflight` mode and must not be interpreted as production readiness. The
guard evidence is [`btc-deployment-local-backend-gate-guard-2026-11-30.json`](evidence/btc-deployment-local-backend-gate-guard-2026-11-30.json).

## Current collaborator checkpoint — 2026-11-30 — owner-requested hosted Jev API smoke #7

The saved `TYPESAFE_API_KEY` was present and used only for the bounded
synthetic connectivity request; its value was never printed, persisted, or
included in an evidence artifact. The CLI ran one `jev-1.14.0` request through
the documented TypeSafe endpoint with the fixed
`btc.connectivity.synthetic-descriptive.v1` contract, paper-only mode, zero
retries, and the exact `$0.05` estimate guard. The response was valid after
448 ms with 484 input tokens and 92 output tokens; the local estimate was
`$0.0000089775` and the action was `none`.

The immediate read-only replay returned `replayed=true`, zero network
requests, and zero provider requests. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-30-user-probe-7.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-7.json).
It contains no BTC packet, MiniRAG context, project data, raw provider body,
or credential. This proves hosted connectivity and durable replay only; it
does not establish local Jev or authorize hosted BTC-packet assessment.

Owner sequencing remains a hard gate: finish and verify the local backend
completely before any deployment work. The gate includes pinned runtime/model
identity, artifact integrity, durable persistence/replay, bounded resources,
health and egress checks, and typed failure/abstention behavior. Keep Qwen
separately named and Market OS authoritative for math, probability,
calibration, stability, risk, and paper decisions.

## Current collaborator checkpoint — 2026-11-30 — pinned Windows local-assessor rerun

The pinned CPython 3.11.18 runtime reran the synthetic contradiction packet
through the Windows AppContainer local assessor. Health reported
`local_qwen_evidence_assessor`, `Qwen/Qwen3-4B-GGUF`, `llama.cpp-b12478`, zero
network capabilities, and enforced 25% CPU/6 GiB Job Object limits. The
assessment completed in 75.7 seconds with typed `unsupported` support labels,
typed `contradiction` agreement labels, and packet-level `abstain`; its
`eligible_for_market_fusion` and `eligible_for_paper_decision` flags were both
false.

The persisted run replayed as `verified` with zero network requests and zero
inference calls. Redacted evidence is
[`btc-local-assessor-current-synthetic-assessment-followup-2026-11-30.json`](evidence/btc-local-assessor-current-synthetic-assessment-followup-2026-11-30.json).
The packet and MiniRAG context were synthetic and local; no hosted Jev request
was made. Qwen remains separately named and is not Jev.

This closes a current Windows synthetic rerun check only. Linux target-host
isolation remains unverified because WSL is not installed on the workstation;
authentic local Jev, real-market prospective packets, calibration, and
deployment readiness remain open. Continue with a supported Linux target check
when one is available, while preserving the local-backend-before-deployment
gate.

## Current collaborator checkpoint — 2026-11-30 — owner-requested hosted Jev API smoke #6

The saved `TYPESAFE_API_KEY` was present and was used only for the bounded
synthetic connectivity request; its value was never printed, persisted, or
included in an evidence artifact. The CLI ran one `jev-1.14.0` request through
the documented TypeSafe endpoint with the fixed
`btc.connectivity.synthetic-descriptive.v1` contract, paper-only mode, zero
retries, and the exact `$0.05` estimate guard. The response was valid after
531 ms with 484 input tokens and 92 output tokens; the local estimate was
`$0.0000089775` and the action was `none`.

The immediate read-only replay returned `replayed=true`, zero network
requests, and zero provider requests. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-29-user-probe-6.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-29-user-probe-6.json).
It contains no BTC packet, MiniRAG context, project data, raw provider body,
or credential. This proves hosted connectivity and durable replay only; it
does not establish local Jev or authorize hosted BTC-packet assessment.

Owner sequencing remains a hard gate: finish and verify the local backend
completely before any deployment work. The gate includes pinned runtime/model
identity, artifact integrity, durable persistence/replay, bounded resources,
health and egress checks, and typed failure/abstention behavior. Keep Qwen
separately named and Market OS authoritative for math, probability,
calibration, stability, risk, and paper decisions.

## Current collaborator checkpoint — 2026-11-30 — owner-requested hosted Jev API smoke #5

The saved `TYPESAFE_API_KEY` was present and was used only for the bounded
synthetic connectivity request; its value was never printed, persisted, or
included in an evidence artifact. The CLI ran one `jev-1.14.0` request through
the documented TypeSafe endpoint with the fixed
`btc.connectivity.synthetic-descriptive.v1` contract, paper-only mode, zero
retries, and the exact `$0.05` estimate guard. The response was valid after
497 ms with 484 input tokens and 92 output tokens; the local estimate was
`$0.0000089775` and the action was `none`.

The immediate read-only replay returned `replayed=true`, zero network
requests, and zero provider requests. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-30-user-probe-5.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-5.json).
It contains no BTC packet, MiniRAG context, project data, raw provider body,
or credential. This proves hosted connectivity and durable replay only; it
does not establish local Jev or authorize hosted BTC-packet assessment.

Owner direction remains explicit: finish and verify the local backend
completely before any deployment work. The hard gate includes pinned runtime
and model identity, artifact integrity, durable persistence/replay, bounded
resources, health and egress checks, and typed failure/abstention behavior.
Keep Qwen separately named and Market OS authoritative for math, probability,
calibration, stability, risk, and paper decisions.

## Current collaborator checkpoint — 2026-11-30 — hosted Linux assessor capability check

The merged PR #123 CI run `46306337139` passed the live Linux BTC assessor
isolation smoke and published the small
`market-os-btc-assessor-linux-isolation` artifact. The durable CI metadata is
[`btc-local-assessor-linux-ci-2026-11-30.json`](evidence/btc-local-assessor-linux-ci-2026-11-30.json).
This closes the hosted-runner capability check only. It does not verify the
owner's Linux target host, GPU/device access, kernel policy, or GPU MPS limits;
the workstation still has no Linux/WSL target. Keep deployment readiness open
until the intended target is observed, and keep Qwen separately named from Jev.

## Current collaborator checkpoint — 2026-11-30 — owner-requested hosted Jev API smoke #4

The saved `TYPESAFE_API_KEY` was present in the process and was never printed,
persisted, or included in a request artifact. The bounded synthetic
`jev-1.14.0` probe ran once through the documented TypeSafe endpoint with
paper-only mode, one request, zero retries, and the exact `$0.05` estimate
guard. The response was valid after 427 ms with 484 input tokens and 92 output
tokens; the local estimate was `$0.0000089775` and the action was `none`.

The immediate read-only replay returned `replayed=true`, zero network
requests, and zero provider requests. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-30-user-probe-4.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-4.json).
It contains no BTC packet, MiniRAG context, project data, raw provider body, or
credential. This confirms hosted connectivity and replay only. It does not
change ADR-0058, establish local Jev, or authorize hosted packet assessment.

The local backend gate remains mandatory before deployment: finish the
supported Linux isolation check and any remaining end-to-end resource,
health/egress, and typed abstention verification. Keep Qwen separately named
and Market OS authoritative for math, probability, calibration, stability, risk,
and paper decisions.

## Current collaborator checkpoint — 2026-11-30 — owner-requested hosted Jev API smoke #3

The saved `TYPESAFE_API_KEY` was present in the process and was never printed,
persisted, or included in a request artifact. The bounded synthetic
`jev-1.14.0` probe ran once through the documented TypeSafe endpoint with
paper-only mode, one request, zero retries, and the exact `$0.05` estimate
guard. The response was valid after 445 ms with 484 input tokens and 92 output
tokens; the local estimate was `$0.0000089775` and the action was `none`.

The immediate read-only replay returned `replayed=true`, zero network
requests, and zero provider requests. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-30-user-probe-3.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30-user-probe-3.json).
It contains no BTC packet, MiniRAG context, project data, raw provider body, or
credential. This confirms hosted connectivity and replay only. It does not
change ADR-0058, establish local Jev, or authorize hosted packet assessment.

The local backend gate remains the next implementation gate before deployment:
Windows health is verified in
[`btc-local-assessor-health-and-gates-2026-11-30.json`](evidence/btc-local-assessor-health-and-gates-2026-11-30.json), and the targeted persistence, corruption, idempotency, quota, and typed-isolation suite passed 10/10 in
[`btc-local-assessor-persistence-gates-2026-11-30.json`](evidence/btc-local-assessor-persistence-gates-2026-11-30.json). Linux target-host isolation is still unverified because this workstation has no Linux/WSL target. Continue with the supported Linux check and any remaining end-to-end resource, health/egress, and typed abstention verification. Keep Qwen separately named and Market OS authoritative for math, probability, calibration, stability, risk, and paper decisions.

## Current collaborator checkpoint — 2026-11-30 — owner-requested hosted Jev API smoke

The saved `TYPESAFE_API_KEY` was present in the process and was never printed,
persisted, or included in a request artifact. The bounded synthetic
`jev-1.14.0` probe ran once through the documented TypeSafe endpoint with
paper-only mode, one request, zero retries, and the exact `$0.05` estimate
guard. The response was valid after 466 ms with 484 input tokens and 92 output
tokens; the local estimate was `$0.0000089775` and the action was `none`.

The immediate read-only replay returned `replayed=true`, zero network requests,
and zero provider requests. The redacted record is
[`jev-hosted-synthetic-connectivity-2026-11-30.json`](evidence/jev-hosted-synthetic-connectivity-2026-11-30.json).
It contains no BTC packet, MiniRAG context, project data, raw provider body, or
credential. This confirms hosted connectivity and replay only. It does not
change ADR-0058, establish local Jev, or authorize hosted packet assessment.

The implementation order remains fixed: complete and verify the local backend
fully before deployment work, including pinned identity and artifact checks,
durable persistence/replay, resource limits, health and egress checks, and
typed failure/abstention behavior. The local assessor remains separately named
Qwen; Market OS retains ownership of math, probability, calibration, stability,
risk, and paper decisions.

## Current collaborator checkpoint — 2026-11-29 — vendor response and hosted Jev probe

The corrected inquiry was sent from `noobtan77@gmail.com` to
`support@typesafe.ai` with subject **“Inquiry: authentic local Jev runtime and
deployment terms”**. TypeSafe Support replied at `2026-11-28T23:07:15Z` that
Jev is currently available only through the hosted API and that no on-premises,
VPC, or local package can run without calls to TypeSafe services. No local
runtime manifest, weight hash, or local-use terms were supplied. The complete
record is in
[the vendor-response note](research/typesafe-jev-local-runtime-vendor-response-2026-11-29.md).

After that reply, the bounded synthetic `jev-1.14.0` probe ran once through the
saved `TYPESAFE_API_KEY`: 1 request, 0 retries, valid response, 454 ms latency,
484 input tokens, 92 output tokens, paper-only action `none`, and an estimated
cost of `$0.00000898`. The redacted evidence is
[jev-hosted-synthetic-connectivity-2026-11-29.json](evidence/jev-hosted-synthetic-connectivity-2026-11-29.json).
It contains no BTC packet or raw credential; its replay uses zero network and
provider requests.

The next implementation order is fixed: finish and verify the local backend
completely before any deployment work, including pinned identity and artifact
checks, durable persistence/replay, bounded resources, health and egress
checks, and typed failure/abstention behavior. Hosted Jev remains a synthetic
connectivity seam only; BTC packets remain local, Qwen remains separately
named, and Market OS retains authority over math, probability, calibration,
stability, risk, and paper decisions.

## Current collaborator checkpoint — 2026-11-30 — Windows local backend fix

The pinned Windows AppContainer assessor now completes the synthetic
contradiction packet end-to-end. A redundant full SHA-256 pass over the staged
multi-gigabyte model was removed after startup verification, and the parser now
anchors on the stable first prompt instruction line when `llama-cli` truncates
the echoed packet. The run returned typed support and contradiction labels plus
packet-level abstention in 72,391 ms, with `eligible_for_market_fusion=false`
and `eligible_for_paper_decision=false`.

The run used `local_qwen_evidence_assessor` / `Qwen/Qwen3-4B-GGUF` under
`llama.cpp-b12478`, a zero-capability Windows AppContainer, and Job Object
limits of 25% CPU and 6 GiB process/job commit. The child environment omitted
`TYPESAFE_API_KEY`. Replay returned `verified` with zero network requests and
zero inference calls; the focused local assessor suite passed 31 tests. See
[`btc-local-assessor-windows-appcontainer-assess-2026-11-30.json`](evidence/btc-local-assessor-windows-appcontainer-assess-2026-11-30.json)
and the [production-boundary fix note](research/btc-local-assessor-production-fix-2026-11-30.md).

This closes the Windows synthetic backend check only. Linux target-host
isolation, real-market prospective packets, calibration, and deployment
readiness remain open. Do not call this Qwen runtime Jev.

## Current collaborator checkpoint — 2026-11-28 — TypeSafe mailbox recheck

The existing Sales thread was checked read-only in the owner mailbox. It still
contains three sent messages to `sales@typesafe.ai` (21, 25, and 27 November)
and no vendor reply or runtime/weight manifest. Authentic local Jev remains
unverified. This updates the observation date only; it does not authorize new
outreach, hosted BTC packet egress, or a substitute model under the Jev name.
The next gate remains written local/VPC/on-premises terms plus a
vendor-authenticated Jev runtime/container and weight manifest.

## Current collaborator checkpoint — 2026-11-28 — contributor start packet and PR knowledge gate

Added [`docs/CONTRIBUTOR-START.md`](CONTRIBUTOR-START.md) as the one-page
entry point for humans, coding agents, and later chats. It points to the
goal, handoff, understanding log, canonical evidence, graph dashboard, and
status/validation commands in a fixed order. Added the repository PR template
so every meaningful change records its canonical knowledge updates, graph source
checkpoint, exact verification, and unresolved provider/data/legal gates.

This is documentation-only. It does not change the Market OS decision boundary,
Jev identity, packet egress, credentials, or paper-only mode. After this source
commit, refresh the English Understand graph and commit its tracked snapshot as
the graph-only follow-up. The next implementation gate remains the written
TypeSafe local-runtime/vendor evidence or a separately approved prospective BTC
capture.

## Current collaborator checkpoint — 2026-11-28 — shared knowledge handoff standardized

The repository now includes a read-only `scripts/shared_knowledge_status.py`
helper. It reports the shared graph checkpoint, source drift, inventory, and the
next refresh action so a new collaborator, coding agent, or later chat can start
from the same Git state. `README.md`, `COLLABORATION-WORKFLOW.md`, and
`KNOWLEDGE-MAINTENANCE.md` document the start/update/close-out routine.

The helper was introduced in source commit `9b4cfc1`; the committed English
Understand snapshot is refreshed after this canonical handoff update and
validated by `python scripts/ci_checks.py validate-shared-knowledge`. The graph
contains 711 scanned files, 2,350 nodes, 3,817 edges, seven layers, and 14 tour
steps.
The next collaborator should run the status helper, read this handoff and the
goal prompt, then work only on an approved gate; the shared graph is navigation
metadata and the canonical docs remain authoritative.

The 2026-11-28 verification pass covered 100 BTC assessment/connectivity/
inspection tests with all passing. A full local suite reached 750 passed, 8
skipped, and one known Windows `WinError 10053` failure in the synthetic
read-only HTTP boundary test; rerunning that test in isolation passed. Treat the
full-suite aggregate as diagnostic until a clean rerun, not as a new release
gate.

## Current collaborator checkpoint — 2026-11-28 — hosted Jev probe refreshed

The bounded CLI completed one synthetic `jev-1.14.0` hosted probe through the
documented TypeSafe endpoint with zero retries and paper-only action `none`.
The response was valid (484 input tokens, 92 output tokens, 402 ms observed
latency), and the persisted run replayed with zero network/provider requests.
The redacted result is
[jev-hosted-synthetic-connectivity-2026-11-28.json](evidence/jev-hosted-synthetic-connectivity-2026-11-28.json).
It contains no BTC packet or raw credential. This verifies hosted connectivity
and replay only; it does not establish a local Jev runtime or change ADR-0058.

The next Jev gate remains a written local/VPC/on-premises offer plus a
vendor-authenticated Jev runtime/container and weight manifest. Keep the local
Qwen assessor separately named, and keep Market OS authoritative for math,
probability, calibration, stability, risk, and paper decisions.

## Current collaborator checkpoint — 2026-11-28 — local completion parser seam

The Windows AppContainer `llama-cli` adapter now has a regression guard for
multiline file prompts. `llama-cli` can display the prompt with blank lines and
echo a truncated JSON-shaped context before the final completion; the parser
anchors on the stable first prompt line, bounds the completion by the CLI
summary marker, removes a closed thinking block, and recovers only a complete
final JSON object. It prefers the complete echoed prompt and uses a line-aware
fallback when normalization differs. Incomplete or ambiguous output still fails closed as a
typed `invalid_response` result. This is a local Qwen runtime fix and does
not change Jev identity, packet egress, calibration, or paper-decision
authority. The focused assessor suite passes 31 tests; no live BTC packet or
provider request was used.

The shared collaborator workflow remains Git-backed: source and canonical
knowledge are committed first, then the English Understand graph is refreshed
from that source checkpoint and its tracked metadata is committed separately.
Use `docs/COLLABORATION-WORKFLOW.md` and
`docs/KNOWLEDGE-MAINTENANCE.md` as the durable handoff instead of private chat
state. The parser change, focused checks, PR merge, and graph refresh are
complete. The next action is the vendor local-runtime gate or, independently,
prospective BTC capture with a qualified UTC receipt bound.

## Current collaborator checkpoint — 2026-11-28

The latest first-party TypeSafe recheck is recorded in
[the 2026-11-28 research note](research/typesafe-jev-local-runtime-recheck-2026-11-28.md).
It confirms that public Jev documentation still describes the hosted
`POST /v1/systemone` service and says the same weights serve every account.
The official GitHub organization exposes SDKs, adapters, examples, and serving
infrastructure, but no Jev checkpoint, offline runtime, signed local manifest,
or weight download. The public Hugging Face API returned no TypeSafeAI models
or datasets. The Enterprise VPC/on-prem FAQ question remains unanswered.

Authentic local Jev is therefore still **unverified**. The already-sent Sales
inquiry remains the only valid next gate: require written local/VPC/on-prem
terms and a vendor-authenticated manifest for Jev version, runtime/container,
weight hashes, supported targets, and offline/egress behavior. Do not treat
Qyvos, Open-Jev, local-jev, Nimble, Kev, Qwen, or any API-compatible service as
Jev. Do not send BTC packets to hosted Jev or use hosted output to train or
evaluate a substitute.

The project now has a dependency-free CI validator for the shared knowledge
checkpoint. It rejects missing or mismatched graph metadata, source changes
after the analyzed commit, dangling edges, and scan/fingerprint inventory drift.
The graph remains a committed snapshot; each collaborator starts a local
dashboard from the same Git state. Market OS still owns math, probability,
calibration, stability, risk, and paper decisions; B3.1 remains gated by a
qualified UTC receipt bound and eligible packets.

## Current collaborator checkpoint — 2026-11-27

The reviewed base was clean `main` at `5e0edd4`. PR #109 (Windows AppContainer
assessor and clock follow-up) merged at `2026-11-27T04:22:40Z`; PR #112 (Jev
hosted-connectivity evidence and shared graph refresh) merged at
`2026-11-27T16:12:39Z`. The refreshed graph covers 707 files at source
checkpoint `98cbde6`; `.ua/knowledge-graph.json`, `.ua/meta.json`, and
`.ua/fingerprints.json` agree on that checkpoint. The shared start/update
routine is in [COLLABORATION-WORKFLOW.md](COLLABORATION-WORKFLOW.md).

Authentic local Jev remains **unverified**. The 2026-11-27 primary-source
recheck found hosted API documentation, no public Jev runtime or weights, no
answer to the Enterprise VPC/on-prem question, and no reply in the already-sent
Sales inquiry. TypeSafeAI/Qyvos describes a separate model based on Julia-1
and the Open-Jev dataset; it is not Jev. The posted Master Customer Agreement
also restricts some uses of TypeSafe services and outputs to develop similar
products, so local deployment and local-use rights both need written
confirmation. See the [dated research note](research/typesafe-jev-local-runtime-recheck-2026-11-27.md).

**Next Jev gate:** wait for the existing vendor inquiry. Any response must
establish local/VPC/on-prem deployment rights and provide a vendor-authenticated
manifest for Jev version, runtime/container and weight hashes, supported
targets, and offline behavior. Do not send BTC packets to hosted Jev, use Jev
outputs to train a substitute, or call Qwen/Qyvos Jev. No additional vendor
outreach is in flight.

Market OS remains the owner of quantitative math, probability, calibration,
stability, risk, and paper decisions. B3.1 remains ineligible: the historical
archive receipt followed the B2 observations, and current local receipt time
still lacks a defensible continuous UTC error bound. Prospective Binance
capture remains unapproved. The Windows AppContainer synthetic smoke is
bounded local-Qwen evidence, not Jev validation or a packet-capture proof of
zero network traffic. U8-C permanent paper-only mode remains in force.

## Current Windows runtime status — 2026-11-27

The prior Windows Firewall/`llama-server` path is not used by the current
Windows local assessor. It had a verified contradiction: a pinned-CPython TCP
handshake to `1.1.1.1:443` completed despite matching ActiveStore block-rule
metadata. The handshake sent no application payload, but it proved that
metadata alone was not a safe egress claim. Historical details remain in
[the live egress evidence](evidence/btc-local-assessor-windows-egress-2026-11-27.json)
and [diagnostic report](research/btc-local-assessor-windows-egress-2026-11-27.md).

Branch `fix/btc-appcontainer-cli-runtime` switches the Windows inference path
to the pinned CPU `llama-cli` in a zero-capability Windows AppContainer. A live
synthetic prompt returned `{"status":"ok","label":"abstain"}` with a
6,516 ms CLI-process latency; that excludes first-use staging and artifact
revalidation. Health reported `healthy`, token capability count 0, and Job Object
limits of 25% CPU / 6 GiB process and job commit. The runtime uses bounded
1 MiB output pipes and a 3 GiB staging cap. This run made no BTC, Binance,
hosted Jev, or model-provider request. No network-denial probe or packet capture
was run; the evidence is token/capability and runtime evidence, not a packet
trace. Qwen remains a separate model and is not Jev. The staged local profile
and model remain on disk. See
[sanitized smoke evidence](evidence/btc-local-assessor-windows-appcontainer-smoke-2026-11-27.json)
and [OS isolation notes](research/btc-local-assessor-os-isolation-2026-11-20.md).

The owner-requested W32Time 50-minute retry was attempted again at about
`08:51 +07:00`, but Windows canceled UAC before the observer child started.
There were zero samples, no result/progress file, and no service, registry,
clock, or time-configuration change. See
[the canceled-attempt evidence](evidence/btc-w32time-observation-uac-cancelled-2026-11-27-085131.json).
The later `09:32 +07:00` elevated retry was also canceled before its child
started; see its [attempt evidence](evidence/btc-w32time-observation-uac-cancelled-2026-11-27-093233.json).
An unprivileged status-only observer completed from `09:36` to `10:26 +07:00`
with 100/100 successful status samples. Relative wall/monotonic offset change
was at most `26.131 ms`, but W32Time reported a newer successful sync and the
final conditional root-distance estimate was `7.8334786 s`. This does not
establish a capture-time UTC error bound; keep `clock_error_bound_ms` null and
B3.1 ineligible. See the
[sanitized observation evidence](evidence/btc-w32time-observation-status-only-50m-2026-11-27-093621.json).
BTC packets remain local, and authentic Jev local runtime remains unverified.

PR #109 has merged to `main`; do not treat its original feature branch as live
work. Follow-on gates remain Linux isolation on the intended target host and
clock qualification; do not reintroduce the old loopback Windows server or
firewall-metadata claim.

### Historical Windows egress contradiction — 2026-11-27

The previous branch failed closed with
`active_store_policy_does_not_prove_runtime_egress_denial` when ActiveStore
metadata was the only evidence. The attempted read-only `netsh wfp show filters`
diagnostic required elevation; UAC was canceled before it ran. No firewall
policy changed. The AppContainer path above replaces that launch path without
using a local HTTP server or Python sockets.

### Linux assessor isolation diagnostic and CI evidence — 2026-11-26

The Linux local-assessor CLI now has `btc-paper local-assessor isolation`, which
re-enters the same fail-closed systemd/cgroup-v2 and user/network-namespace
boundary as `health` and `assess`, then prints a JSON report of the effective
scope, limits, namespace membership, interfaces, and routes. The CI workflow
adds a live Linux smoke check and uploads that report with runner image metadata as
the `market-os-btc-assessor-linux-isolation` artifact. The artifact is hosted
runner evidence only: even a passing run does not verify the owner's Linux
target host, installed GPU/device access, or GPU MPS limits. The Windows local
focused suite covers the CLI routing and failure behavior but skips the live
Linux check. Keep target-host and GPU verification open until tested on the
intended Linux hardware. PR #104 CI run
[45846897197](https://github.com/Acceleratorer/Autonomous-Market-OS/actions/runs/45846897197)
used Ubuntu image `ubuntu26` version `20261122.9.1`; the host denied writing
the unprivileged user-namespace UID map. The report artifact records
`status: unavailable` and exit code 1, and the smoke test skips this explicit
runner limitation. This is runner-capability evidence, not a verified Linux
isolation result.

## Current status — 2026-11-27 Asia/Ho_Chi_Minh (UTC+07:00)

The latest passive status-only observer completed from `11:43:26` to
`12:33:27 +07:00`, with 100/100 successful status queries at 30-second intervals. The
unprivileged configuration query was denied (`0x80070005`); the peer query
succeeded. W32Time reported stale time data throughout: the last good sync
remained `10:23:18 +07:00`, and its age grew from `4,808.713 s` to
`7,778.036 s`. The conditional root-distance estimate was `7.8334786 s`.
Relative wall/monotonic offset change was at most `23.436 ms`. These results
establish relative stability only, not a qualified capture-time UTC error
bound. Keep `clock_error_bound_ms` null and BTC B3.1 ineligible. The observer
did not change the service, registry, clock, or time-service configuration,
and sent no BTC or Jev request. Ordinary W32Time traffic was not measured. See the
[sanitized observation evidence](evidence/btc-w32time-observation-status-only-50m-2026-11-27-114326.json).

The transport/capture path records a monotonic marker at response receipt and
the measured wall/monotonic pairing uncertainty. This does not replace a
qualified UTC bound. Continue clock qualification only when the approved
synchronization-quality source and holdover assumptions are available.

The earlier elevated query returned exit code 0. A later retry around 18:59
local was canceled by Windows before the query process launched; it produced no
new configuration facts and made no system changes.

The 2026-11-27 elevated retry was also canceled at the UAC step before the
query process started. A non-elevated registry fallback found `Type=NTP`,
`NtpServer=time.windows.com,0x9`, NTP client `Enabled=1`, and
`SpecialPollInterval=16384` seconds. `sc.exe qc w32time` reported
`DEMAND_START`; the active peer query showed Mode 3, stratum 4, 1,024-second
host/peer poll intervals, and 15,237 seconds to the next poll. The status
snapshot’s NTP distance estimate is `1.06610145 s`, conditional on the NTP
model. This still does not qualify a capture-time UTC bound; keep
`clock_error_bound_ms` null and B3.1 ineligible.

An owner-authorized 50-minute passive observer retry prepared around
`05:03 +07:00` was canceled during UAC elevation. The child process never
started, so it produced no observation samples or result file and changed no
service, registry, or clock settings.

The local Qwen health observation completed 100/100 healthy HTTP 200 samples
over `3,000.36` monotonic seconds with exit code 0. It made no inference calls
and the BTC, model-provider, and TypeSafe/Jev request counters were zero.
Firewall and Job Object limits were enforced; GPU readings were aggregate
telemetry, not a hard cap. The ignored raw log is
`.market_os/btc-assessor-observations/7fbdabad799b43a0ab8c8e865f9fe4e8.jsonl`.
This verifies local Qwen health only and does not identify Qwen as Jev.

The 2026-11-27 Jev local-runtime recheck found no public authentic Jev runtime,
weights, download URL, or verifiable manifest. The current Enterprise FAQ shows
the VPC/on-premises question without an exposed answer. The existing Sales
inquiry thread contains three sent messages and no vendor reply as of the
2026-11-27 mailbox recheck. Independent
projects such as `local-jev` and Nimble offer distinct local models; they are
not TypeSafe Jev, and none has been installed or selected. Keep the BTC packet
boundary unchanged and do not treat Qwen or a wire-compatible model as Jev.
See [the recheck note](research/typesafe-jev-local-runtime-recheck-2026-11-27.md).

The bounded workstation inventory recorded in that note found no authentic Jev
runtime or weights in the checked local locations; only connectivity reservation
files were present. No WSL Linux distribution is installed on this workstation.

### Historical current-main local runtime revalidation — 2026-11-27 (superseded)

At source commit `590e8f69c1ae77250b4e291750042a055a9ca178`, the pinned CPython
3.11.18 runtime passed `btc-paper local-assessor health` with exit code 0.
The Qwen3-4B `Q4_K_M` server bound to `127.0.0.1` and returned HTTP 200.
Windows Defender Firewall ActiveStore verified outbound block rules for the
current Python and `llama-server` executables; the Windows Job Object enforced
a 25% CPU hard cap and 6 GiB process/job commit caps. The CUDA fit margin was
2,048 MiB and remains adaptive rather than a hard VRAM limit. The command's
environment omitted `TYPESAFE_API_KEY` and performed no model inference.

The same checkout replayed run `41e51ef9e69f6bb54629bd6ef14a27ff` as
`verified`, with `network_requests=0` and `inference_calls=0`. Its outcome is
still an abstention on a synthetic packet. This verifies the current Windows
Qwen health and persistence/replay path; it does not verify Jev, real-market
evidence, or Linux target isolation. Full details are in
[`btc-local-assessor-current-main-verification-2026-11-27.json`](evidence/btc-local-assessor-current-main-verification-2026-11-27.json).

### Local-only Qwen runtime check — 2026-11-26

The pinned CPython 3.11.18 runtime launched the installed Qwen3-4B
`Q4_K_M` model (`sha256: 7485fe6f…53fdf5`) under llama.cpp `b12478`. The
health command returned `healthy` with HTTP 200 on `127.0.0.1`. Windows
Defender Firewall verified effective outbound block rules for both the pinned
Python executable and `llama-server.exe`; the Windows Job Object enforced a
25% CPU cap and a 6 GiB process/job commit limit. The CUDA fit target retains
a 2,048 MiB free-memory margin, which is adaptive rather than a hard VRAM cap.

A fresh assessment used the current **synthetic** BTC packet from
`.market_os/btc-local-assessor-verification/packet.json` with
`TYPESAFE_API_KEY` removed from that command's child environment. It completed
as `abstained`, identified the provider as `local_qwen_evidence_assessor` and
the model as `Qwen/Qwen3-4B-GGUF`, and persisted run
`23ba010959b58e50327337eb68922763` under the ignored local assessment store.
Offline replay returned `verified`, with zero network requests and zero
inference calls. This verifies the local Qwen path and its typed abstention;
it is not real-market evidence and does not validate Jev.

The B3.1 local prompt was clarified and the adapter is now v2. A fresh run on
the mutually exclusive synthetic packet `packet-clear-contradiction.json`
used the pinned local Qwen runtime with `TYPESAFE_API_KEY` absent from the child
process. Run `41e51ef9e69f6bb54629bd6ef14a27ff` selected `contradiction` for
both hypothesis comparisons, while the packet-level outcome remained
`abstained` (`model_recommended_abstention`). It is still synthetic,
uncalibrated, advisory-only, and ineligible for fusion or paper decisions.
Offline replay returned `verified` with zero network requests and zero
inference calls.

The replay regression stores a v1 record, then simulates a v2 prompt and adapter
revision. It verifies the original request and prompt fingerprints while
re-running packet gates and response normalization. Existing synthetic runs
`23ba010959b58e50327337eb68922763` and
`7ba9f54786a84b6f82bbda1e4ffe0c04` also replay under the updated code with
zero network requests and zero inference calls. The focused seven-module BTC
suite passed 83 tests. These checks validate local Qwen and replay behavior;
they provide no evidence about authentic Jev or market calibration.

The previously saved 2026-11-20 synthetic run `0d6520c40bd388a5b3eb779b19310d48`
also replays successfully. Five older 2026-11-19 bundles in the default local
store remain intact but are rejected by the current B3.1 gate because their
B2 rows are no longer eligible under the frozen feature contract. Do not
describe those legacy bundles as replay-verified. Authentic local Jev remains
unverified and the local Qwen assessor remains a separate system under
[ADR-0058](decisions/ADR-0058-btc-jev-connectivity-only-local-assessor.md).

The goal remains local-only BTC research with Market OS owning math,
probability, calibration, stability, risk, and paper decisions. Authentic
local Jev is still unverified: current TypeSafe docs show its authenticated
hosted API, the public repositories expose no Jev weights/runtime, and the
2026-11-21 inquiry plus later same-thread follow-ups to `sales@typesafe.ai` have
no vendor reply as of the 2026-11-27 mailbox check. The GitHub `TypeSafeAI`
organization is an unofficial community, separate from the official
`typesafe-ai` organization. The Hugging Face `typesafeAI` profile identifies
as TypeSafe AI and links to its site and official GitHub org, but lacks a
reciprocal link from the vendor site/docs in this check; treat that as
affiliation evidence rather than conclusive attestation. Its models page has
no public models. The Open-Jev dataset card describes independent data, not
official Jev training data or predictions; it is not Jev weights or runtime.
No matching Jev/TypeSafe runtime process or local artifact directory was found
in the scoped 2026-11-26 check. Keep the local Qwen assessor explicitly
identified as Qwen under ADR-0058; do not send BTC packets
to hosted Jev or call Qwen Jev. See the
[2026-11-25 Jev recheck](research/jev-local-runtime-availability-2026-11-25.md),
[2026-11-26 source-attribution correction](research/typesafe-jev-local-runtime-recheck-2026-11-25.md),
and [2026-11-26 primary-source and host recheck](research/typesafe-jev-local-deployment-primary-source-check-2026-11-26.md)
for current first-party sources, the empty vendor-reply search, and the bounded
local artifact check.

The latest search also found a third-party [local-jev implementation](https://github.com/amithgc/local-jev)
that claims System One wire compatibility while running open models locally.
It is not TypeSafe Jev or Jev weights, was not installed, and does not meet the
authentic Jev requirement. It must remain labeled as a compatible substitute
if ever evaluated.

The 2026-11-25 W32Time retry log records 100 successful status commands and
10 peer snapshots. `Last Sync Error: 2` appeared in 73 samples, and the peer
was Pending for the final four snapshots. The final sampled last-good-sync age
was 3,204.955 seconds. The observer process was later observed absent, but its
final stdout/exit code was not retained; the recorded sample series spans
2,970.009 monotonic seconds. Keep `clock_error_bound_ms` null and B3.1
ineligible. See the
[retry evidence](evidence/btc-w32time-post-resync-retry-2026-11-25.json).

The owner-requested 2026-11-26 retry then completed 100/100 successful status
queries over 3,000 seconds. W32Time stayed `Running/Manual`; the last successful
sync remained `02:31:48` local and aged to `4088.532 s`. Root distance was an
estimated `7.94837175 s`, not a qualified UTC error bound. A later read-only
snapshot showed that the same sync time was still current. Keep
`clock_error_bound_ms` null and B3.1 ineligible. Further passive 50-minute
observations will not replace a fresh, qualified time source and explicit
freshness, holdover-drift, and invalidation rules. See the
[sanitized 2026-11-26 retry evidence](evidence/btc-w32time-observation-50m-retry-2026-11-26.json)
and [clock qualification note](research/btc-utc-clock-error-bound.md).

A second owner-requested passive retry ran from `04:58:40` to `05:48:40 +07:00`
on 2026-11-26. It completed 100/100 successful status queries over 3,000.036
wall seconds, with a 2,969.997-second monotonic sample span. W32Time remained
`Running/Manual`; the last successful sync was still `02:31:48 +07:00` and its
age grew from `8,811.304 s` to `11,781.320 s`. Estimated root distance remained
`7.94837175 s`. No wall/monotonic interval delta reached 250 ms (maximum
absolute delta `1.001 ms`). This is relative stability evidence only and does
not qualify the clock. Keep `clock_error_bound_ms` null and B3.1 ineligible;
further passive retries cannot replace a qualified time source and explicit
freshness, holdover-drift, and invalidation rules. See the
[second retry evidence](evidence/btc-w32time-observation-50m-retry-2026-11-26-045839.json).

A third owner-requested passive retry ran from `06:29:24.721` to
`07:19:24.784 +07:00` on 2026-11-26. It completed 100/100 successful status
queries over `3,000.063` wall seconds and a `2,969.964`-second monotonic sample
span. W32Time stayed `Running/Manual`. At sample 72 it reported a new successful
sync at `07:04:53 +07:00`; the last sample at `07:18:54.766 +07:00` reported an
age of `841.599 s`, about 30 seconds before the window ended. The final
root-distance estimate was `4.12125485 s`, not a qualified UTC error bound. No
explicit resync, clock adjustment, configuration change, BTC request, Jev
request, or model-provider request was made. Keep
`clock_error_bound_ms` null and B3.1 ineligible: source accuracy, holdover
drift, freshness, and invalidation rules remain unverified. See the [third
retry evidence](evidence/btc-w32time-observation-50m-retry-2026-11-26-062923.json)
and [clock qualification note](research/btc-utc-clock-error-bound.md).

After the `08:16 +07:00` status check, the owner-requested passive retry ran
from `08:51:31.435` to `09:41:31.467 +07:00`. It completed 100/100 successful
status queries over 3,000 wall seconds and a 2,970.004-second monotonic sample
span. W32Time stayed `Running/Manual`; the last successful sync remained
`07:04:53 +07:00` and its reported age grew from `6,398.259 s` to `9,368.287 s`.
The estimated `4.12125485 s` root distance is still not a capture-time UTC
bound. The maximum adjacent wall/monotonic delta was `1.224 ms`, with no sample
interval at the 250 ms diagnostic threshold. The configuration query returned
`Access is denied`; the elevated retry was canceled before process launch.
Keep `clock_error_bound_ms` null and B3.1 ineligible. See the
[retry evidence](evidence/btc-w32time-observation-50m-retry-2026-11-26-085131.json)
and [clock qualification note](research/btc-utc-clock-error-bound.md). This
repeat observation does not replace source-accuracy, holdover-drift, freshness,
or invalidation rules.

A further owner-requested passive retry ran from `10:17:27.739` to
`11:07:27.812 +07:00`. It completed 100/100 successful status queries over
`3,000.073` wall seconds and a `2,970.017`-second monotonic sample span.
W32Time stayed `Running/Manual`; the last successful sync remained
`07:04:53 +07:00` and its age grew from `11,554.568 s` to `14,524.605 s`.
The `4.12125485 s` root-distance estimate remains an estimate, not a UTC error
bound; maximum adjacent wall/monotonic delta was `1.224 ms`. The unprivileged
configuration query was denied and Windows canceled the elevated launch before
it ran. Keep `clock_error_bound_ms` null and B3.1 ineligible. See the
[sanitized retry evidence](evidence/btc-w32time-observation-50m-retry-2026-11-26-101323.json)
and [clock qualification note](research/btc-utc-clock-error-bound.md).

The owner-authorized retry after accepting the elevation prompt ran from
`14:36:11.368` to `15:26:11.393 +07:00`. It completed 100/100 successful
status queries over `3,000.025` wall seconds and a `2,970.007`-second
monotonic sample span. W32Time stayed `Running/Manual`; the elevated
read-only configuration query succeeded, while peer identity and configuration
values were omitted. The last successful sync remained `11:37:57 +07:00` and
its reported age grew to `13,664.034 s`. Estimated root distance was
`7.8962888 s`; maximum adjacent wall/monotonic delta was `2.005 ms`. This still
does not establish source accuracy, holdover drift, freshness, or invalidation
behavior. Keep `clock_error_bound_ms` null and B3.1 ineligible. No BTC, Jev,
or model-provider request was made, and ordinary W32Time network traffic was
not measured. Do not repeat passive windows as a substitute for a qualified
time source. See the [sanitized evidence](evidence/btc-w32time-observation-50m-retry-2026-11-26-143611.json)
and [clock qualification note](research/btc-utc-clock-error-bound.md).

The subsequent owner-requested passive retry recorded 100/100 successful
status queries from `20:21:54.449` to `21:11:24.490 +07:00`, spanning
`2,970.042` wall seconds and `2,969.989` monotonic seconds. The runner targeted
3,000 seconds but failed to persist its expected result JSON; the exact runner
exit code and elapsed duration are unavailable. Its complete local sample log
was independently parsed to reconstruct the summary. W32Time reported
`Running` in all samples. An early-window snapshot showed the prior sync at
`16:11:01 +07:00` and `Last Sync Error: 2`; a post-window snapshot reported a
new sync at `20:44:05 +07:00`, error 0, and age `1,838.492 s`. The final
root-distance estimate (`2.05339785 s`) is conditional, not a capture-time UTC
error bound. Relative wall/monotonic drift stayed below the 250 ms diagnostic
threshold (`52.617 ms` maximum relative offset change). Keep
`clock_error_bound_ms` null and B3.1 ineligible; source accuracy, holdover
drift, freshness, and invalidation rules remain unqualified. No BTC, Jev,
provider, explicit time-source, resync, or configuration request was made.
See the [sanitized retry evidence](evidence/btc-w32time-observation-50m-retry-2026-11-26-202154.json);
the raw log remains local and ignored.

The local Qwen assessment store now caps aggregate run-file bytes at 1 GiB per
store root and rejects new runs with typed `store_capacity_exceeded` once full.
It preserves prior records and does not prune automatically; the quota check
and write-once commit are serialized across writers. See
[ADR-0060](decisions/ADR-0060-btc-local-assessment-store-quota.md).

During the earlier secondary-checkout check at
`D:\Code\Github\Autonomous-Market-OS`, its exact pinned Python and
`llama-server.exe` rules were already enabled and enforced in ActiveStore under
`-SecondaryCheckout` names; the unsuffixed rules are for
`D:\Code\Github\HKUDS\Autonomous-Market-OS`. The current verifier initially
missed the valid secondary names and failed closed.
It now locates managed rules by exact executable path, validates all rule
filters, and reports the names it checked. Install mode reuses an existing
valid persistent rule, so no elevated policy change was needed. The corrected
health check returned HTTP 200 with network isolation and resource limits
enforced; one pinned-Python RFC 5737 connection attempt was denied with WinError
10013. The subsequent 50-minute, health-only observation completed with
100/100 healthy samples and observer exit code 0. Its sanitized
[report](research/btc-local-assessor-secondary-checkout-50m-observation-2026-11-25.md)
and [evidence](evidence/btc-local-assessor-secondary-checkout-50m-2026-11-25.json)
record the result. It performed no inference or external provider request.

The offline focused suite passed 92 tests on the installed system Python 3.12.0
across local assessor, Linux isolation mocks, paper replay/contracts, features,
history, and research inspection. This is code-level verification; it does not
prove real Jev inference or Linux host isolation. This Windows host has no WSL
or Docker installation, so live Linux namespace/cgroup and GPU-MPS checks still
need a supported Linux host.

The health record from commit
`4882cf047c951064c67130a2e4009ad2126d490f` returned `unavailable` with
`missing_or_mismatched_active_store_rule`; it is preserved in the
[pre-retarget health evidence](evidence/btc-local-assessor-current-checkout-health-2026-11-25.json).
Later read-only inspection showed that the secondary checkout already had
exact-path rules under `-SecondaryCheckout` names; the previous verifier did
not recognize those names. The primary-checkout rules were also enforced
before and throughout their separate observation. The secondary checkout now
passes its own exact-path verification and 50-minute observation; no firewall
policy change was needed. A one-attempt connection to RFC 5737 TEST-NET-1 was
denied locally with Windows error 10013 and no application payload. See the
[secondary-checkout report](research/btc-local-assessor-secondary-checkout-50m-observation-2026-11-25.md)
and [evidence](evidence/btc-local-assessor-secondary-checkout-50m-2026-11-25.json).

The primary checkout at commit `b15584f530b8423e848ba7742d125b71c3d28749`
then completed a health-only observation lasting 3,000.891 monotonic seconds:
100/100 HTTP 200 samples reported healthy, firewall isolation enforced, and
resource limits enforced; the observer exited 0 and stopped llama-server.
This exercised local Qwen health only. It made no BTC market-data, Jev, or
provider request and did not assess a packet. The raw log remains ignored and
local. See the [primary-checkout observation report](research/btc-local-assessor-primary-checkout-50m-observation-2026-11-25.md)
and [sanitized evidence](evidence/btc-local-assessor-primary-checkout-50m-2026-11-25.json).
An earlier attempt stopped after 2,173.844 seconds when one PowerShell
ActiveStore check exceeded its 8-second deadline; its fail-closed log is also
preserved locally and is not counted as a successful window.

The earlier [secondary-checkout observation](research/btc-local-assessor-50m-observation-2026-11-25.md)
remains historical evidence for that checkout. Linux host isolation, a hard
CUDA VRAM cap, and eligible prospective BTC evidence remain open. The 2,048
MiB CUDA margin is adaptive, not a hard cap. The UTC error bound remains
unknown. The earlier 60-minute relative-clock observation remains historical;
a separate owner-authorized elevated W32Time status retry on 2026-11-25 also
remained unsynchronized. See the [clock research note](research/btc-utc-clock-error-bound.md)
and [sanitized retry evidence](evidence/btc-w32time-observation-50m-2026-11-25.json).
The historical Binance archive supports retrospective B2 math diagnostics,
not event-time evidence or an execution result. The synthetic Qwen run does
not establish BTC prediction quality or validate Jev.

## Historical milestone — qualify UTC receipt clock — 2026-11-23

The live chart and finite Binance capture are integrated, but captures remain
ineligible for B3.1 because `clock_error_bound_ms` is unknown. The authorized
60-minute observation completed: 10 minutes of W32Time status checks and 50
minutes of unprivileged wall-clock versus monotonic-clock sampling. The local
clock showed no interval at the diagnostic step threshold, but this only
measures relative stability. W32Time remained stopped/manual. A separate
stripchart diagnostic did not expose root dispersion or establish a UTC error
bound. Raw workstation telemetry remains in ignored `.market_os/clock/` files;
see the sanitized [UTC clock research note](research/btc-utc-clock-error-bound.md).

The 2026-11-25 unsynchronized status retry recorded 100/100 successful queries
over 3,001.074 monotonic seconds; W32Time was restored to Stopped/Manual. After
two canceled resync launches, an explicitly approved elevated retry started
W32Time and `w32tm /resync` succeeded at approximately `2026-11-25T11:34:41Z`.
The subsequent 3,000.022-second observation recorded 100/100 synchronized
status samples, zero query failures, and 10/10 peer snapshots still `Pending`.
Root distance remained `8.1482255 s`; wall/monotonic offset change was about
`195.3 ms`, below the diagnostic 250 ms threshold. This is relative
stability evidence, not absolute UTC qualification. W32Time remains
`Running/Manual`. Keep `clock_error_bound_ms` unknown and
`packet_eligible: false` until a defensible bound, freshness, holdover drift,
and invalidation behavior for clock steps, suspend/resume, or sync loss are
defined. See the [sanitized post-resync evidence](evidence/btc-w32time-post-resync-observation-2026-11-25.json)
and [clock research note](research/btc-utc-clock-error-bound.md).
n8n may schedule a one-shot capture, but it is not a time source. Hosted Jev
remains synthetic-connectivity-only and BTC packets stay local.

The capture proposal's original window starts at `2026-11-23T00:00:00Z` and
cannot be run in full now. Rebase it to a future UTC window, recheck Binance
terms, regional eligibility, and retention, and obtain fresh date-bound
approval before any new market-data connection. See the
[prospective-capture proposal](BTC-PROSPECTIVE-CAPTURE-PROPOSAL.md).

## Historical owner goal: verify authentic local Jev — 2026-11-20

The owner now wants the BTC evidence flow to run locally and use authentic Jev
if TypeSafe provides a lawful, technically supported local runtime. Market OS
continues to own market math, probability, calibration, stability, risk, and
paper decisions.

The public [Enterprise FAQ](https://typesafe.ai/enterprise) says Jev is
currently available only through its hosted API. The public TypeSafe
repositories reviewed expose no verifiable Jev weights or offline runtime.
Public documentation does not rule out a private deployment. See the
[2026-11-23 public-source recheck](research/typesafe-jev-local-runtime-recheck-2026-11-23.md)
for the current documentation, API, and agreement evidence.

Until TypeSafe provides written local-deployment terms and an identifiable
Jev runtime artifact, do not claim the local Qwen assessor is Jev, do not use
hosted Jev outputs to train an imitator, and do not send BTC packets to hosted
Jev. The existing ADR-0058 boundary remains in force while authentic local Jev
is unverified. The public-source review made no Jev API call.

## Historical verification — 2026-11-23 (superseded by the 2026-11-27 checkpoint)

The [2026-11-23 public-source recheck](research/typesafe-jev-local-runtime-recheck-2026-11-23.md)
confirms that public TypeSafe materials document hosted Jev only. No
vendor-verified local runtime or local-use terms are evidenced by the public
sources reviewed; a private offer remains unverified. The separately named
`jev-ai/jev-model` repository is an unaffiliated static website, not model
weights or an official TypeSafe runtime. Keep the BTC packet boundary in
ADR-0058.

The Windows x64 local Qwen runtime now has executable-scoped outbound block
rules for the pinned CPython 3.11.18 and llama-server processes. ActiveStore
verification reported enforcement with all three firewall profiles enabled.
A bounded connection attempt to 1.1.1.1:443 was denied by Windows Firewall.
Loopback health returned HTTP 200 with the 25% CPU and 6 GiB Job Object limits
enforced; the 2 GiB CUDA free-memory margin remains adaptive, not a hard VRAM
cap.

One synthetic-only B3.1 run used local Qwen, abstained, and remained
advisory-only, uncalibrated, and ineligible for market fusion and paper
decisions. Offline replay verified the saved bundle with zero inference calls
and zero network requests. This assessed no BTC observation and made no Jev
or market-data request. The raw packet and response remain local in ignored
storage; the sanitized report is
[btc-local-assessor-windows-egress-2026-11-21.json](evidence/btc-local-assessor-windows-egress-2026-11-21.json).
The Windows isolation report is
[btc-local-assessor-os-isolation-2026-11-21.md](research/btc-local-assessor-os-isolation-2026-11-21.md).

This verifies the bounded Windows Qwen path only. Authentic local Jev remains
unverified and Qwen is not Jev. Linux target isolation/GPU access and a
prospective, point-in-time eligible BTC packet remain open gates. Continue
with a real Jev runtime only after TypeSafe provides written local-use terms
and a vendor-authenticated version/runtime/weight manifest. Keep numerical
probability, calibration, stability, risk, and paper decisions owned by Market
OS.

## Live connectivity follow-up — 2026-11-22

The owner requested a fresh synthetic Jev API smoke and a three-minute BTC
update path. The Jev API returned a valid `jev-1.14.0` result from one
synthetic-only request; this verified hosted connectivity, not local Jev or
BTC evidence assessment. The first capture implementation wrote public
BTCUSDT 1-minute candles locally every 180 seconds and required a finite
`--samples` count; the later chart integration is recorded below.

The two-poll capture completed with 2 requests, 0 retries, and 7 new closed
candles. Its data remains in ignored `.market_os/` storage. The workstation
UTC error bound is unknown, so the run marks all records ineligible for B3.1.
No BTC packet went to Jev. See the dated evidence in the
[U3 connectivity report](U3-API-CONNECTIVITY-REPORT.md).

Next: establish a defensible clock error bound before treating receipts as
point-in-time evidence and review Binance terms/retention before planning a
longer bounded capture. Keep hosted Jev at the synthetic connectivity boundary
while BTC packets remain local.

## Local chart continuation — 2026-11-22

The local chart integration is now complete. `market_os.btc_realtime_capture`
stores a finite public BTCUSDT Spot 1m capture under the configured
`MARKET_OS_STORE_ROOT` (default `.market_os/`). The read-only Python route
`GET /v1/btc/realtime/latest` validates and returns up to 64 latest closed
candles. The local Next.js chart reads it through a same-origin route and
refreshes every 180 seconds; it shows registered history while no live capture
is present. The browser does not call Binance, and BTC evidence never goes to
hosted Jev. The chart marks receipts as not B3.1 or paper-decision eligible
while the workstation UTC error bound is unknown.

To run a bounded 30-poll sample, start
`python -m market_os.btc_realtime_capture --allow-live-capture --samples 30`
from the repository with the same `MARKET_OS_STORE_ROOT` as the gateway. This
is a 90-minute run with one public request every three minutes; it does not
install an always-on background task. Change the finite sample count only with
a bounded capture plan and after reviewing Binance terms/retention.

Next work: verify a defensible local UTC clock error bound and capture lineage;
then determine whether a prospective packet can pass the existing B3.1 gates.
Do not enable hosted Jev packet egress or call Qwen Jev. Keep math,
probability, calibration, stability, risk, and paper decisions in Market OS.

## Historical continuation update — 2026-11-20

The current owner decision is recorded in
[ADR-0058](decisions/ADR-0058-btc-jev-connectivity-only-local-assessor.md):
Jev stays at connectivity-only for this BTC work; BTC B3.1 packet content and
assessment stay local with the separately identified Qwen assessor. The
reauthorized synthetic U3 probe passed its response contract but assessed no
BTC packet. Do not send packet text, citations, or assessment context to Jev.

The TypeSafe Sales inquiry was sent on 2026-11-21, followed by two same-thread
requests for local-deployment confirmation. The 2026-11-27 mailbox recheck shows
all three messages as sent with no vendor reply. They included no API key or BTC
research data. See the
[local Jev runtime note](research/typesafe-jev-local-runtime-recheck-2026-11-27.md).

The local Qwen runtime has only been exercised on synthetic packets. Those
smokes validate local inference and audit plumbing, not BTC prediction,
calibration, or market fusion. The B2 temporal-dependence audit found that the
empirical and conditional baselines classified every holdout row as
non-positive; their accuracy equals the holdout majority rate. This short
holdout does not establish stable edge or regime coverage. See the updated
[BTC MiniRAG/Jev path](BTC-MINIRAG-JEV-EVIDENCE-PATH.md) and
[B2 baseline report](B2-BTC-FEATURES-BASELINES-REPORT.md).

The workstation now has the BTC-locked CPython 3.11.18 runtime at
`.market_os/runtimes/btc-assessor-py311`; `--verify-only` passed. The existing
Qwen/llama.cpp artifacts were SHA-256 verified and the bootstrap regenerated
their local install manifest without downloading artifacts. Health returned
HTTP 200 with the Windows Job Object limits enforced, but remains `degraded`
because the Python and llama-server outbound-block rules are absent from
ActiveStore. No model inference or packet assessment ran. Evidence is in
[`btc-assessor-cpython-3.11.18-local-health-2026-11-20.json`](evidence/btc-assessor-cpython-3.11.18-local-health-2026-11-20.json).
The firewall installer is prepared but has not been run; it requires an
elevated session and owner approval before changing Windows Firewall policy.

The packet-availability rule is resolved in ADR-0057: a contemporaneous local
receipt with a defensible UTC error bound establishes availability while source
publication remains unknown. The packet must compare the conservative receipt
upper bound with B2 decision eligibility and preserve the unknown publication
field. The B1 archive remains ineligible because its receipt occurred after the
historical B2 decisions and it has no defensible clock error bound. Updating
the code does not authorize the prospective market-data capture; it still
needs separate date-bound approval.

The implementation now serializes the complete eligible B2 feature row,
including `status` and `decision_eligible`, and records MiniRAG completion plus
document receipt separately. A shared pre-inference validator recomputes the
B2 fingerprint, candle continuity, event-time bound, publication or bounded
receipt availability, retrieval fingerprints, and source lineage; it rejects
self-consistent packets that merely assert `provenance.complete` or
`quality.valid`. `CONTRIBUTING.md` documents the narrow write-once local BTC
assessment store and replay exception to read-only CLI inspection.

Keep packet assessment local: qualify an eligible packet, assess it with Qwen,
retain exact packet and B2 observation lineage, and freeze a matched offline
comparison before inspecting holdout results. No Jev packet egress, provider
assessment, market fusion, shadow run, or trading path follows from the
connectivity approval.

The Windows local-assessor child now starts suspended and enters a Windows Job
Object with hard 25% CPU and 6 GiB committed-memory limits before it runs. The
CUDA build uses llama.cpp's 2,048 MiB adaptive free-memory target; this does
not hard-cap VRAM. A synthetic inference and offline replay passed, and the
runtime smoke evidence is in
[`btc-local-assessor-resource-guard-2026-11-20.json`](evidence/btc-local-assessor-resource-guard-2026-11-20.json).
The 2026-11-20 Windows health evidence was degraded because the
executable-scoped rules were absent at that checkpoint. On 2026-11-25, the
secondary checkout's existing rules were matched by exact executable path;
fresh health and a bounded denial probe passed without a firewall policy
change. The 50-minute health-only observation completed with 100/100 healthy
samples. The Linux path launches local-assessor `health`, `assess`, and
`isolation` inside a transient user systemd scope plus a user/network
namespace, then checks the effective cgroup-v2 CPU, memory, and task limits;
namespace membership; loopback-only interface; and IPv4/IPv6 route devices. It
fails closed if any check is missing. The Windows workstation has no WSL
distribution; mocked tests and a passing hosted Linux smoke do not verify the
owner's target host or GPU device access. Do not call either platform
production-ready until its target boundary is observed.
The runtime/bootstrap and mocked-isolation evidence is in
[`btc-assessor-runtime-isolation-implementation-2026-11-20.json`](evidence/btc-assessor-runtime-isolation-implementation-2026-11-20.json).
PR #54 merged as `8132c5765d53a3b92486d1c76adaa6f35ddd32ff`. GitHub Actions
run [44644535859](https://github.com/Acceleratorer/Autonomous-Market-OS/actions/runs/44644535859)
passed the Windows and Linux CPython 3.11.18 target builds and uploaded both
runtime evidence artifacts. This proves source-build and packaging steps on
the hosted runners; it does not prove Linux isolation or GPU access on a
supported target host.

The Windows workstation previously used the U6.4-baseline CPython 3.11.9
runtime, with verified DuckDB 2.0.0 and PyArrow 26.0.1 wheels. Its historical
provenance is in
[`btc-assessor-cpython-3.11-runtime-2026-11-20.json`](evidence/btc-assessor-cpython-3.11-runtime-2026-11-20.json).
The older CPython 3.12 feasibility venv remains intact. The 3.11.9 tree is
preserved at `.market_os/runtimes/btc-assessor-py311-3.11.9`; it is historical
U6.4 baseline evidence and does not match the updated BTC lock. The Windows
source build and Linux build remain unverified locally because this workstation
lacks the Visual Studio C++ build tools and a WSL distribution. The pinned
3.11.18 builds passed in CI, and the Windows 3.11.18 bundle is now installed
and verified locally as recorded above.

**Checkpoint base:** `main` at `75a3bbf` after PR #58 merged. PR #57 records
the verified Windows CPython 3.11.18 runtime health; PR #58 adds regression
coverage for unknown publication time with bounded local receipt. Both PRs
were merged under `Acceleratorer`, and both branches were deleted. The local
assessor module passed 17 tests; PR #58 CI finished with 15 passed, 0 failed,
and 3 skipped checks.

The incremental Understand graph is current at `75a3bbf`: 656 files analyzed,
20 symbols in `test_btc_local_assessor.py`, and no unresolved symbols. Two
candidate call edges to provider classes absent from the graph were dropped by
the merge validator.

At the 2026-11-20 checkpoint, the Windows firewall installer was unrun and
ActiveStore had no matching rules. Later observations installed rules for the
primary checkout and preserved separate rules for this secondary checkout.
The current code now recognizes both rule-name sets by their exact executable
paths. The secondary checkout passed a fresh health check and RFC 5737 denial
probe, then completed a 50-minute observation with 100/100 healthy samples. No
new market-data capture or B3.1 packet assessment has run; Jev remains at
synthetic U3 connectivity only.
U6.4-F/U7-P, B1, and B2 remain closed. ADR-0057 preserves unknown source
publication time while allowing a contemporaneous local receipt with a
defensible UTC error bound to establish future availability. The retrospective
B1 archive remains ineligible. Jev stays connectivity-only, and eligible BTC
packets are assessed locally with Qwen. The prospective Binance stream remains
an unapproved timestamp/provenance pilot; the proposal authorizes no request.

Next, verify `health`, cgroup limits, namespace, loopback, and GPU access on a
supported Linux x64 host; this workstation has neither WSL nor Docker. Keep
synthetic-only Qwen assessment separate from the health window. The
receipt-time decision resolves B3.1 eligibility but does not approve a Binance
stream: any prospective run still needs current terms and regional review, a
defensible UTC error bound throughout the run, and separate date-bound
approval. Keep Jev connectivity-only and BTC packets local to Qwen.

## Where the project stands

- U6.4-D validates a signed, target-native artifact, its Electron binary,
  Python source sidecar, storage separation, slot metadata, and runtime
  boundary without installing anything.
- U6.4-E simulates a local install by copying through a sibling staging
  directory and publishing with one rename. It verifies the published tree,
  manifest, signature, entrypoints, slot metadata, and fresh mutable storage.
- U7-A through U7-O evidence products are complete.
- U7-P now audits deterministic regeneration of the U7-O evidence catalog from
  the U7-I/U7-M inputs and U7-J/K/L synthetic fixtures.
- Product north star: quantitative math and probability are the core; Market OS
  owns stability, calibration, deterministic fusion, signal policy, risk, and
  paper execution; Jev advises on evidence support, contradiction, and
  abstention only.
- The approved B1 dataset is local at `.market_os/btc-history`, revision
  `btc-history-9c58a3ac5cfd05c7398e`. Its 30 daily archives produced 43,200
  canonical candles, 60 HTTPS requests, and zero gaps. The B2 run
  `btc-b2-dde76de3b2965ac6f66a` has 43,190 chronological samples, including
  8,633 test rows. Baselines are near chance; this is a retrospective
  chronological diagnostic, not a contemporaneous feed replay or execution
  result. The 2026-11-26 read-only replay matched current-code feature and
  label fingerprints, splits, predictions, and metrics; all eight artifact
  hashes and the replay fingerprint matched, with zero network requests.
  Archive receipt was 2026-11-18, after the historical candle event times, so
  these rows do not establish point-in-time B2 availability or qualify B3.1.
- A read-only local recheck matched all 30 checksum files to their 30 ZIPs and
  the registered manifest, read 43,200 rows from Parquet, and matched both the
  Parquet and 43,200-document MiniRAG corpus hashes to their manifests. It made
  zero network requests; details are in
  [`btc-local-artifact-integrity-2026-11-19.json`](evidence/btc-local-artifact-integrity-2026-11-19.json).
- B1 follow-up hardening rejects UNC, mapped Windows network-drive, and
  recognized Linux network-mount roots in the shared history-store boundary.
  The acquisition deadline now reaches canonicalization, Parquet writes, and
  DuckDB catalog ingestion, with an expiry check before commit. Regression
  tests cover UNC rejection and archive-ingest expiry; the 2026-11-19
  checkpoint passed 683 tests with 7 skips. The later PR #54 full suite passed
  706 tests with 7 skips. Coverage also rejects fixture-supplied raw-file paths
  outside their content-addressed storage names. Secret scan, evidence
  validation, Python compilation, and whitespace checks passed.
- B3.1 normalized 14 recorded synthetic fixture cases (5 usable; 9 rejected,
  unavailable, stale, or abstained). A BTC-only MiniRAG adapter, future-free
  packet builder, alignment-only helper, and a 43,200-document local source
  corpus now connect the intended seam. Corpus manifest fingerprint:
  `becdc7b7801e8a3d145f43637043a80ed6fb1053ba281ad0f36f7635ef4e2caa` under
  `.market_os/btc-evidence-corpus/`. It preserves original publication time as
  unknown and retains local receipt availability. Its loader verified and
  hydrated all 43,200 records using local availability only as a compatibility
  value for the legacy `published_at` field; source publication remains
  explicitly unknown. Under the clarified gate, unknown publication requires
  a contemporaneous receipt and UTC error bound; the B1 archive has no bound
  and its receipt followed the historical B2 decisions. The
  isolated research runtime uses Python 3.12.0
  and MiniRAG commit `e204d239421f45004852953679927fdf6733f236`; it is outside
  the Market OS base dependencies and U6.4 embedded runtime. Three same-input
  retrieval repeats returned the same four of six candle documents after
  fixing the child `PYTHONHASHSEED`. This checks repeatability only, not
  retrieval quality. Strict packet timing rejects the evidence because local
  availability is after the 2026-10-19 B2 feature close. No recorded Jev
  assessment or B2-to-assessment comparison has run. There is no label-backed
  fusion result or Jev provider path. The fixtures are not a market-level Jev
  comparison. The offline alignment helper reports packet readiness, Jev
  assessment availability, and declared assessment-use time against the B2
  decision clock, without computing market metrics. One synthetic alignment
  fixture matched one observation by exact feature fingerprint and decision
  clock; it validates the contract seam only, with no real market data,
  provider Jev response, usable citation, or market metric. See
  [`btc-b31-synthetic-alignment-2026-11-19.json`](evidence/btc-b31-synthetic-alignment-2026-11-19.json).
  This BTC-specific MiniRAG slice leaves the project's broader LightRAG
  decision unchanged. See the
  [retrieval evidence](evidence/btc-minirag-retrieval-2026-11-19.json) and
  [runtime package snapshot](evidence/btc-minirag-runtime-freeze-2026-11-19.txt).
- The older U3/B3 fixture benchmark uses bullish/bearish/indeterminate
  `Choice` labels and an E2 market-direction score. It is a historical,
  unpromoted experiment, not the target Jev contract for the BTC evidence flow.
  B3.1 is the forward contract: evidence support, agreement/contradiction, and
  abstention remain semantic outputs and are never converted to B2 market
  probabilities or risk/execution inputs.
- The earlier MiniRAG repeats used deterministic local embedding/extraction,
  but their evidence records that the tokenizer cache HTTP request count was
  not instrumented. A post-guard retrieval completed with the same four
  citations. The Python socket guard is not operating-system network isolation
  and outbound socket attempts were not instrumented, so this does not prove
  zero network egress.
- B1 source publication times per candle were not captured. The approved
  archive's local receipt time is 2026-11-18; it does not establish that each
  archived candle was available at its original historical B2 decision.
  Keep packet readiness separate from B2 decision eligibility.
- U8-A/U8-B remain gated. U8-C records the permanent paper-only owner
  decision. Connected promotion, production operations, provider access,
  credentials, mutation, and live execution stay disabled.
- U6.4-F now packages a target-native embedded CPython runtime when CI passes
  `--python-runtime`; the U6.4-D preflight and U6.4-E simulation accept and
  validate that runtime. No native service is registered.
- The Understand Anything graph and freshness baselines are tracked shared
  artifacts under `.ua/`; refresh them after substantive source, architecture,
  or contributor-documentation changes. Local `.market_os/` data remains
  excluded by Git ignore.
- The graph includes the U6.4-F contract, accepted ADR-0055, runtime validator,
  portable installer, focused regression tests, and the U7-P reproducibility module, contract, tests, and evidence; `.ua/` remains an ignored generated working artifact.
- U6.4-F is accepted as signed portable tar.gz for Windows/Linux, per-user
  without elevation, CI-frozen CPython 3.11.x from python.org, manual launch,
  no native service, preserved `python/.market_os` state, and a manual
  `<destination>.rollback` copy on upgrade.
- A local `install:contract:validate` gate validates the accepted fixture,
  rejects authorization while decisions are open or proposed, and fails closed
  on any boundary change. Its focused regression tests pass with the Electron
  suite.

## Closed gate: U6.4-F hosted evidence

The hosted gate closed in CI run `43740383177` on source commit `19367f4`
(PR #37). Both target legs passed the signed package, embedded-runtime, fresh
install, upgrade, rollback, verification-failure recovery, uninstall-retention,
and boundary checks. The exact runner images, CPython archive hashes, runtime
manifest hashes, tree hashes, and candidate archive hashes are retained in
[`u6-4-f-hosted-installation.json`](evidence/u6-4-f-hosted-installation.json).


The accepted contract is recorded in
[`U6.4-F-INSTALLER-AND-PYTHON-RUNTIME-PLANNING.md`](U6.4-F-INSTALLER-AND-PYTHON-RUNTIME-PLANNING.md),
the accepted decision is
[`ADR-0055`](decisions/ADR-0055-u6-4-f-installer-planning.md), and the evidence
schema is [`u6-4-f-installation-contract.json`](evidence/u6-4-f-installation-contract.json).

### Accepted contract decisions

1. **Targets:** supported operating systems, architectures, and minimum
   versions for the first release.
2. **Package format and install scope:** per-user or machine-wide installation
   and the target-native package format for each platform.
3. **Python runtime:** bundled runtime and dependency layout, version pinning,
   offline availability, and how the runtime is validated.
4. **Mutable state:** application, configuration, cache, and portfolio data
   locations; upgrade behavior; preservation and migration rules; uninstall
   behavior.
5. **Permissions and lifecycle:** required elevation, launch model, service
   registration (if any), upgrade, rollback, and removal semantics.
6. **Trust and evidence:** signing inputs, provenance, manifest changes,
   install-result schema, and matching Windows/Linux CI evidence.
7. **Failure handling:** atomicity, retry behavior, interrupted installation,
   conflicting destinations, and recovery after verification failure.

These choices affect installed files, machine/user state, permissions, and
rollback. They are fixed in the accepted contract; the gate closes only after
matching Windows/Linux CI evidence is retained.

## Design direction

The existing seam runs from the U6.4-C signed artifact through the U6.4-D
preflight and U6.4-E simulation. Keep those checks authoritative and put
platform-specific installation behavior in a target adapter that returns a
small, inspectable result. Preserve locality: signature, manifest, storage,
and rollback rules should live behind that installation interface rather than
being reimplemented in each caller.

Keep Python as the domain and accounting authority. Electron owns shell and
installation orchestration only. Do not introduce a second portfolio or risk
implementation. The U8-C paper-only decision remains in force; U6.4-F is
offline packaging work and does not reopen connected or live execution.

## Next steps

### Current gate recheck — 2026-12-01

The latest read-only workstation recheck confirms that Windows `w32time` is
`Stopped` with `Manual` start type; both status and peer queries return
`0x80070426`. Therefore `clock_error_bound_ms` remains `null`, no prospective
BTC packet is eligible, and no calibration run is authorized by the current
evidence. The recheck made zero BTC, Jev, or time-source requests and did not
start, resynchronize, or configure the service. See
[`btc-gate-recheck-2026-12-01.json`](evidence/btc-gate-recheck-2026-12-01.json).

The same recheck confirms that the owner workstation has no WSL distribution,
Docker, Podman, or QEMU Linux target. Hosted Linux CI remains limited source
and packaging evidence only; it does not prove owner-target isolation or GPU
access. Keep the Linux isolation gate open and production fail-closed. Do not
provision a target in this work unless the owner changes the decision.

1. Keep the authentic local Jev gate closed-as-unavailable unless TypeSafe later
   supplies a new written local/VPC/on-premises offer, local-use terms, and a
   vendor-authenticated Jev version/runtime/weight manifest.
2. Keep BTC packet content local and Qwen separately identified. Do not use
   hosted Jev output to train, tune, or evaluate Qwen or another substitute.
3. Keep B2 results classified as retrospective diagnostics and B3.1 blocked
   until point-in-time eligible packets, recorded assessments, and a qualified
   UTC error bound exist. Do not extend Binance acquisition without a current
   review and separate date-bound approval.
4. If continuing independent runtime hardening, verify Linux isolation on the
   intended supported host. The hosted-runner report is not target-host proof;
   the Windows AppContainer smoke is synthetic and does not constitute a packet
   capture.
5. Preserve U8-C permanent paper-only mode, U7-P and U6.4-F evidence, and the
   project-wide LightRAG decision. Keep Market OS as the sole authority for
   market math, probability, calibration, stability, risk, and paper decisions.

## Reference artifacts

- [Unified roadmap](ROADMAP.md)
- [Unified phases](PHASES.md)
- [Project context](PROJECT-CONTEXT.md)
- [U6.4-D installer preflight](U6.4-D-INSTALLER-PREFLIGHT.md)
- [U6.4-E offline install simulation](U6.4-E-OFFLINE-INSTALL-SIMULATION.md)
- [U8-C permanent paper-only decision](U8-C-PERMANENT-PAPER-ONLY.md)
- [BTC prospective capture proposal](BTC-PROSPECTIVE-CAPTURE-PROPOSAL.md)
- [Goal prompt for the next implementation chat](GOAL-PROMPT.md)
## Current collaborator checkpoint — 2026-12-02 — CI run 46722839331 complete

CI run `46722839331` for commit `ae1e5c326b36a8010b61318f556767b02a1bda43` completed successfully across offline tests, U6.4 target-native Windows/Linux hardening, container build, read-only dashboard packaging, and U7 release catalog. Its Linux isolation smoke again reported `status=unavailable` because the hosted `ubuntu26` runner denied unprivileged user-namespace UID mapping. Hosted CI remains limited capability evidence and does not close owner-target Linux isolation. Keep the Linux gate open, production fail-closed, paper-only, and BTC packet egress disabled.
## Current collaborator checkpoint — 2026-12-02 — CI run 46756394530 complete

CI run `46756394530` for commit `fe76b434d11c9a3201e8dbb459bfcc092c9157c1` completed successfully across offline tests, target-native U6.4 Windows/Linux hardening, container build, read-only dashboard packaging, release contract, and U7 release catalog. The hosted Linux isolation smoke artifact reports `status=unavailable` because the `ubuntu26` runner denied unprivileged user-namespace UID mapping (`unshare: write failed /proc/self/uid_map: Operation not permitted`). This remains limited hosted capability evidence and does not prove isolation on the owner Linux target. Keep the Linux target and prospective UTC-bounded packet/calibration gates open; preserve hosted-only Jev connectivity, Qwen as a separate assessor, paper-only mode, BTC packet egress disabled, and production fail-closed.

Evidence: [`btc-local-assessor-linux-ci-2026-12-02-46756394530.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-46756394530.json).
## Current collaborator checkpoint — 2026-12-02 — latest graph CI, security, and package gates passed

The Understand graph commit `54e0b4414c1606b2828fca64213a39e0876e72e8` is
synchronized with `origin/main`. CI run `46763904132`, DevSecOps run
`46763904082`, and Security/package run `46763904067` all completed successfully.
The main CI covered offline tests, target-native Windows/Linux U6.4 hardening,
container build, dashboard packaging, release contract, and U7 release catalog.
The hosted Linux isolation artifact is recorded in
[`btc-local-assessor-linux-ci-2026-12-02-46763904132.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-46763904132.json);
it remains `unavailable` because `unshare` could not write `/proc/self/uid_map`.

This closes the CI freshness and security verification checkpoint, but not the
goal: owner-target Linux isolation is still unverified, prospective BTC packet
calibration still lacks a defensible UTC error bound, and authentic local Jev is
closed-as-unavailable under the contacted TypeSafe offering. Keep hosted Jev
synthetic-connectivity-only, keep Qwen explicitly separate from Jev, keep BTC
packets and MiniRAG context local, and keep production paper-only and
fail-closed.

## Current collaborator checkpoint — 2026-12-02 — latest CI/security/package evidence

CI run `46770235483`, DevSecOps run `46770235600`, and Security/package run
`46770235352` completed successfully for graph commit
`f4d04403479d3095436b684b7e0f404e3ed725b9`. The hosted Linux isolation
artifact is recorded in
[`btc-local-assessor-linux-ci-2026-12-02-46770235483.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-46770235483.json).
It reports `status=unavailable` because the hosted `ubuntu26` runner denied
unprivileged user-namespace UID mapping (`unshare: write failed
/proc/self/uid_map: Operation not permitted`). This is limited hosted
capability evidence and does not establish owner-target Linux isolation.

The goal remains active: Linux owner-target isolation and prospective
UTC-bounded BTC packet calibration are open; authentic local Jev remains
closed-as-unavailable. Keep hosted Jev synthetic-connectivity-only, Qwen
separate from Jev, BTC packets and MiniRAG context local, and production
paper-only and fail-closed.

## Current collaborator checkpoint — 2026-12-02 — graph CI and security gates complete

CI run `46777002739` completed successfully across offline tests, Linux and
Windows U6.4 hardening, container build, dashboard packaging, release
contract, and U7 release catalog. DevSecOps `46777002747` and Security/package
`46777002809` also passed. The graph checkpoint for this run is
`6af8b7fb6b9b2cedaf95e37eabeeea9da39b0b40`; the source/docs checkpoint is
`2d6759f8a3c0dd2a10a683bcaeb56a5dceb387a1`.

The Linux smoke remains hosted capability evidence only: its target-native
runner path passed packaging and hardening, but the isolation smoke still
reported unavailable UID mapping. Owner-target Linux isolation and prospective
UTC-bounded BTC calibration remain open. Hosted Jev stays synthetic-connectivity
only, Qwen stays separate from Jev, BTC/MiniRAG context stays local, and
production stays paper-only and fail-closed.
# Current collaborator checkpoint — 2026-12-02 — latest CI/security/package completion

CI run `46781295914` for the current graph commit `05ab345ee448d1cb0361c33df65d41fbe08c1922` completed successfully across offline tests, target-native U6.4 Windows/Linux hardening, container build, dashboard packaging, release contract, and U7 release catalog. DevSecOps run `46781295835` and Security/package run `46781295898` also passed.

The hosted Linux isolation artifact is [`btc-local-assessor-linux-ci-2026-12-02-46781295914.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-46781295914.json). It remains `unavailable` because the hosted `ubuntu26` runner denied unprivileged user-namespace UID mapping. Hosted CI is limited capability evidence and does not establish owner-target Linux isolation. The owner decision remains to keep the Linux gate open and use hosted CI only as bounded evidence.

The goal remains active: authentic local Jev is closed-as-unavailable under the contacted TypeSafe offering, prospective BTC packet calibration lacks a defensible UTC error bound, and production remains paper-only and fail-closed. Keep hosted Jev synthetic-connectivity-only, Qwen explicitly separate from Jev, BTC packets and MiniRAG context local, and BTC packet egress disabled.

## Current collaborator checkpoint — 2026-12-02 — production fail-closed probe on current main
## Current collaborator checkpoint — 2026-12-02 — terminal CI/security/package completion

CI `46797340995`, DevSecOps `46797340954`, and Security/package `46797340827` all passed for graph commit `d14266fe90059634c8447bbd96f072362896ebf1`. CI covered offline tests, target-native Linux/Windows U6.4 hardening, container build, read-only dashboard packaging, release contract, and U7 catalog. The hosted Linux smoke artifact is [`btc-local-assessor-linux-ci-2026-12-02-46797340995.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-46797340995.json); it remains `status=unavailable` because `unshare` could not write `/proc/self/uid_map` on `ubuntu26`. Hosted CI is bounded capability evidence, not owner-target isolation proof. Keep the Linux and prospective UTC-bounded packet/calibration gates open; authentic local Jev remains closed-as-unavailable, hosted Jev remains synthetic-connectivity-only, Qwen remains separate, BTC packet egress remains disabled, and production remains paper-only/fail-closed.

## 2026-12-02 — Hosted Linux isolation capability result

The hosted Linux isolation smoke for the current main line returned
`status: unavailable` on the `ubuntu26` runner because unprivileged user
namespace UID mapping was denied (`unshare: write failed /proc/self/uid_map:
Operation not permitted`). The redacted record is
[evidence/btc-local-assessor-linux-ci-2026-12-02-468035.json](evidence/btc-local-assessor-linux-ci-2026-12-02-468035.json).
This is bounded hosted capability evidence only; it does not verify isolation,
GPU access, or resource enforcement on the owner's Linux target. Keep the Linux
gate open and production fail-closed.

## Current collaborator checkpoint — 2026-12-02 — terminal CI/security/package completion for graph commit 6220f90

CI `46936245860`, DevSecOps `46936246091`, and Security/package `46936246146` all completed successfully for graph commit `6220f90412eb0d9ddc5df31f79d883c76495b20c`. CI passed offline tests, Windows/Linux U6.4 hardening, container build, read-only dashboard packaging, release contract, and U7 release catalog. DevSecOps passed SBOM, CodeQL, IaC validation, and Trivy; Security/package checks passed.

The new hosted Linux isolation artifact is [`btc-local-assessor-linux-ci-2026-12-02-6220f90.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-6220f90.json); it reports `status=unavailable` because `unshare` could not write `/proc/self/uid_map` on the hosted `ubuntu26` runner. Hosted CI remains bounded capability evidence and does not close owner-target Linux isolation. Authentic local Jev remains closed-as-unavailable; hosted Jev remains synthetic-connectivity-only; Qwen remains separate; BTC packet egress remains disabled; production remains paper-only and fail-closed.

## Current collaborator checkpoint — 2026-12-02 — terminal CI/security/package completion for graph commit 7ebf9d3

CI `46941975151`, DevSecOps `46941975106`, and Security/package `46941975135` all completed successfully for graph commit `7ebf9d304e5e91f8bba0da99ea5f8f58a1a77365`. CI passed offline tests, Windows/Linux U6.4 hardening, container build, read-only dashboard packaging, release contract, and U7 release catalog. DevSecOps passed SBOM, CodeQL, IaC validation, and Trivy; Security/package checks passed.

The hosted Linux isolation artifact is [`btc-local-assessor-linux-ci-2026-12-02-7ebf9d3.json`](evidence/btc-local-assessor-linux-ci-2026-12-02-7ebf9d3.json); it remains `status=unavailable` because `unshare` could not write `/proc/self/uid_map` on the hosted `ubuntu26` runner. Hosted CI remains bounded capability evidence and does not close owner-target Linux isolation. Authentic local Jev remains closed-as-unavailable; hosted Jev remains synthetic-connectivity-only; Qwen remains separate; BTC packet egress remains disabled; production remains paper-only and fail-closed.

# 2026-12-03 — Binance server-time clock investigation remains diagnostic-only

The next candidate for prospective BTC receipt timing was reviewed against the
public Binance Spot `GET /api/v3/time` endpoint. A request/response bracket can
estimate local-versus-provider offset, but it cannot establish provider UTC
accuracy, network-delay asymmetry, continuous holdover/freshness, or clock-step
invalidations. It therefore cannot satisfy ADR-0057's defensible end-to-end
UTC bound. No provider request or capture was made; the connector and capture
remain unchanged and fail closed with `clock_error_bound_ms: null`.

The two open gates remain owner-target Linux isolation and a prospective BTC
packet with a qualified UTC bound from an accepted time source. Hosted Jev is
still synthetic connectivity only, BTC packet egress is disabled, Qwen is not
Jev, and production remains paper-only/fail-closed. See
[`btc-binance-server-time-clock-bound-2026-12-03.md`](research/btc-binance-server-time-clock-bound-2026-12-03.md).








# 2026-12-03 — Current collaborator checkpoint — f24d956 CI/security/package completion

CI `47115576914`, DevSecOps `47115577051`, and Security/package `47115576986` all completed successfully for source checkpoint `f24d95607d56e4c066e545fa5db6b217e891fdfb`. Offline tests, target-native BTC assessor runtimes, U6.4 packaging, U7 release catalog, security scans, container/dashboard checks, and same-run drift checks passed. Evidence is [`btc-ci-release-evidence-2026-12-03-f24d956.json`](evidence/btc-ci-release-evidence-2026-12-03-f24d956.json) and [`btc-ci-security-package-2026-12-03-f24d956.json`](evidence/btc-ci-security-package-2026-12-03-f24d956.json).

The hosted Linux isolation artifact [`btc-local-assessor-linux-ci-2026-12-03-f24d956.json`](evidence/btc-local-assessor-linux-ci-2026-12-03-f24d956.json) remains `unavailable`: `ubuntu26` image `20261122.9.1` denied unprivileged UID mapping (`unshare: write failed /proc/self/uid_map: Operation not permitted`). Artifact member SHA-256 is `e5e87d14003aa399b769ebebd63e3ec6a2deeb4f7341c89cb1ba34064656445d`. Hosted CI is bounded capability evidence only and does not establish owner-target Linux isolation. Keep that gate open, as selected by the owner; do not provision WSL, Docker, Podman, or QEMU.

The prospective UTC-bounded BTC calibration gate also remains open because `clock_error_bound_ms` is null. Authentic local Jev remains closed-as-unavailable; hosted Jev remains synthetic-connectivity-only; Qwen remains separately named; BTC packet egress remains disabled; and production remains paper-only/fail-closed. No PRs are open.

# 2026-12-03 — Current collaborator checkpoint — 86ee232 CI/security/package completion

CI `47123574352`, DevSecOps `47123574570`, and Security/package `47123574475` all completed successfully for source checkpoint `86ee232b4325376e684e18dc475dcda44b9155a0`. Offline tests, target-native BTC assessor runtimes, U6.4 packaging, U7 release catalog, security scans, container/dashboard checks, and same-run drift checks passed. Evidence is [`btc-ci-release-evidence-2026-12-03-86ee232.json`](evidence/btc-ci-release-evidence-2026-12-03-86ee232.json) and [`btc-ci-security-package-2026-12-03-86ee232.json`](evidence/btc-ci-security-package-2026-12-03-86ee232.json).

The hosted Linux isolation artifact [`btc-local-assessor-linux-ci-2026-12-03-86ee232.json`](evidence/btc-local-assessor-linux-ci-2026-12-03-86ee232.json) remains `unavailable`: `ubuntu26` image `20261129.15.1` denied unprivileged UID mapping (`unshare: write failed /proc/self/uid_map: Operation not permitted`). Artifact member SHA-256 is `16c0f0a6da8f962f6e318793fc57d9551bde5979b8955ec287e006a4771bd9bd`. Hosted CI is bounded capability evidence only and does not establish owner-target Linux isolation. Keep that gate open; do not provision WSL, Docker, Podman, or QEMU.

The prospective UTC-bounded BTC calibration gate also remains open because `clock_error_bound_ms` is null. Authentic local Jev remains closed-as-unavailable; hosted Jev remains synthetic-connectivity-only; Qwen remains separately named; BTC packet egress remains disabled; and production remains paper-only/fail-closed. No PRs are open.

# 2026-12-03 — Current collaborator checkpoint — 859b3cb CI/security/package completion

CI `47128756965`, DevSecOps `47128756594`, and Security/package `47128756553` all completed successfully for source checkpoint `859b3cba35cad64200903a9da5cb953ac0c9f078`. Offline tests, target-native BTC assessor runtimes, U6.4 packaging, U7 release catalog, security scans, container/dashboard checks, and same-run drift checks passed. Evidence is [`btc-ci-release-evidence-2026-12-03-859b3cb.json`](evidence/btc-ci-release-evidence-2026-12-03-859b3cb.json) and [`btc-ci-security-package-2026-12-03-859b3cb.json`](evidence/btc-ci-security-package-2026-12-03-859b3cb.json).

The hosted Linux isolation artifact [`btc-local-assessor-linux-ci-2026-12-03-859b3cb.json`](evidence/btc-local-assessor-linux-ci-2026-12-03-859b3cb.json) remains `unavailable`: `ubuntu26` image `20261129.15.1` denied unprivileged UID mapping (`unshare: write failed /proc/self/uid_map: Operation not permitted`). Artifact member SHA-256 is `16c0f0a6da8f962f6e318793fc57d9551bde5979b8955ec287e006a4771bd9bd`. Hosted CI is bounded capability evidence only and does not establish owner-target Linux isolation. Keep that gate open; do not provision WSL, Docker, Podman, or QEMU.

The prospective UTC-bounded BTC calibration gate also remains open because `clock_error_bound_ms` is null. Authentic local Jev remains closed-as-unavailable; hosted Jev remains synthetic-connectivity-only; Qwen remains separately named; BTC packet egress remains disabled; and production remains paper-only/fail-closed. No PRs are open.

# 2026-12-03 — Current collaborator checkpoint — 14b4be1 CI/security/package completion

CI `47133490299`, DevSecOps `47133490416`, and Security/package `47133490361` all completed successfully for source checkpoint `14b4be19bd21fce5cd4ecc8958a83b20165ebe2b`. Offline tests, target-native BTC assessor runtimes, U6.4 packaging, U7 release catalog, security scans, container/dashboard checks, and same-run drift checks passed. Evidence is [`btc-ci-release-evidence-2026-12-03-14b4be1.json`](evidence/btc-ci-release-evidence-2026-12-03-14b4be1.json) and [`btc-ci-security-package-2026-12-03-14b4be1.json`](evidence/btc-ci-security-package-2026-12-03-14b4be1.json).

The hosted Linux isolation artifact [`btc-local-assessor-linux-ci-2026-12-03-14b4be1.json`](evidence/btc-local-assessor-linux-ci-2026-12-03-14b4be1.json) remains `unavailable`: `ubuntu26` image `20261122.9.1` denied unprivileged UID mapping (`unshare: write failed /proc/self/uid_map: Operation not permitted`). Artifact member SHA-256 is `e5e87d14003aa399b769ebebd63e3ec6a2deeb4f7341c89cb1ba34064656445d`. Hosted CI is bounded capability evidence only and does not establish owner-target Linux isolation. Keep that gate open; do not provision WSL, Docker, Podman, or QEMU.

The prospective UTC-bounded BTC calibration gate also remains open because `clock_error_bound_ms` is null. Authentic local Jev remains closed-as-unavailable; hosted Jev remains synthetic-connectivity-only; Qwen remains separately named; BTC packet egress remains disabled; and production remains paper-only/fail-closed. No PRs are open.

# 2026-12-03 — Current collaborator checkpoint — b87dbfe CI/security/package completion

CI `47144950834`, DevSecOps `47144950644`, and Security/package `47144950680` completed successfully for source checkpoint `b87dbfede4ad0b0939b260baea6b6a2652f71c5a`. Offline tests, target-native BTC assessor runtimes, U6.4 packaging, U7 release catalog, security scans, container/dashboard checks, and same-run drift checks passed. Evidence is [`btc-ci-release-evidence-2026-12-03-b87dbfe.json`](evidence/btc-ci-release-evidence-2026-12-03-b87dbfe.json) and [`btc-ci-security-package-2026-12-03-b87dbfe.json`](evidence/btc-ci-security-package-2026-12-03-b87dbfe.json).

The hosted Linux isolation artifact [`btc-local-assessor-linux-ci-2026-12-03-b87dbfe.json`](evidence/btc-local-assessor-linux-ci-2026-12-03-b87dbfe.json) remains `unavailable`: `ubuntu26` image `20261122.9.1` denied unprivileged UID mapping (`unshare: write failed /proc/self/uid_map: Operation not permitted`). Hosted CI is bounded capability evidence only and does not establish owner-target Linux isolation. Keep that gate open; do not provision WSL, Docker, Podman, or QEMU.

# 2026-12-03 — Current collaborator checkpoint — 549091e CI/security/package completion

CI `47138540868`, DevSecOps `47138541270`, and Security/package `47138541074` all completed successfully for source checkpoint `549091eb82a1d7c00664364f2e0dda3375ac3a86`. Offline tests, target-native BTC assessor runtimes, U6.4 packaging, U7 release catalog, security scans, container/dashboard checks, and same-run drift checks passed. Evidence is [`btc-ci-release-evidence-2026-12-03-549091e.json`](evidence/btc-ci-release-evidence-2026-12-03-549091e.json) and [`btc-ci-security-package-2026-12-03-549091e.json`](evidence/btc-ci-security-package-2026-12-03-549091e.json).

The hosted Linux isolation artifact [`btc-local-assessor-linux-ci-2026-12-03-549091e.json`](evidence/btc-local-assessor-linux-ci-2026-12-03-549091e.json) remains `unavailable`: `ubuntu26` image `20261122.9.1` denied unprivileged UID mapping (`unshare: write failed /proc/self/uid_map: Operation not permitted`). Artifact member SHA-256 is `e5e87d14003aa399b769ebebd63e3ec6a2deeb4f7341c89cb1ba34064656445d`. Hosted CI is bounded capability evidence only and does not establish owner-target Linux isolation. Keep that gate open; do not provision WSL, Docker, Podman, or QEMU.

The prospective UTC-bounded BTC calibration gate also remains open because `clock_error_bound_ms` is null. Authentic local Jev remains closed-as-unavailable; hosted Jev remains synthetic-connectivity-only; Qwen remains separately named; BTC packet egress remains disabled; and production remains paper-only/fail-closed. No PRs are open.



# 2026-12-04 — Understand graph publication synchronized

The tracked English Understand graph is current after the b87dbfe evidence update: 831 analyzed files, 2,487 nodes, and 3,818 edges. The repository is clean after graph publication `762cccf`. The remaining goal gates are owner-target Linux isolation and prospective BTC packet calibration with a defensible UTC error bound.


# 2026-12-04 — CI/security/package checkpoint for fa04006

CI `47300042039`, DevSecOps `47300042049`, and Security/package `47300042152` passed for `fa04006d1213d730a5c87942f7f272617aea82e7`. Target-native runtimes, U6.4 packaging, U7/U8 evidence, security scans, container/dashboard checks, and drift checks passed. Hosted Linux isolation remains unavailable because UID mapping was denied; keep the owner-target Linux gate open.

# 2026-12-04 — Graph-publication CI/security/package checkpoint for e5da70f

The refreshed Understand graph is published at `e5da70f18ddf73761affe00f10d079f505dcf52b`.
CI `47358497143`, DevSecOps `47358497387`, and Security/package `47358497309`
all completed successfully. CI covered offline tests, target-native Windows/Linux
U6.4 hardening, container build, read-only dashboard packaging, and the U7 release
catalog; security workflows passed their scans and package checks.

The hosted Linux isolation artifact is
[`btc-local-assessor-linux-ci-2026-12-04-e5da70f.json`](evidence/btc-local-assessor-linux-ci-2026-12-04-e5da70f.json).
It remains `unavailable` because the `ubuntu26` runner denied unprivileged UID
mapping (`unshare: write failed /proc/self/uid_map: Operation not permitted`).
Hosted CI is bounded capability evidence and does not establish owner-target Linux
isolation. Keep that gate open, do not provision WSL, Docker, Podman, or QEMU, and
keep production paper-only and fail-closed.

The prospective UTC-bounded BTC calibration gate remains open because
`clock_error_bound_ms` is null. Authentic local Jev remains closed-as-unavailable;
hosted Jev remains synthetic-connectivity-only; Qwen remains separately named; and
BTC packet egress remains disabled. No PRs are open.

# 2026-12-05 — Read-only clock and Linux-target recheck

The latest workstation recheck is recorded in
[`btc-clock-recheck-2026-12-05-running-unsynced.json`](evidence/btc-clock-recheck-2026-12-05-running-unsynced.json).
`w32time` is running, but Windows reports `Local CMOS Clock`, leap indicator
`3(not synchronized)`, stratum `0`, no successful synchronization, and a pending
`time.windows.com` peer. The clock error bound remains `null`, so no prospective
BTC packet or calibration run is eligible.

The `wsl.exe` command exists, but Windows reports that the Linux subsystem is not
installed; Docker, Podman, and QEMU are absent. Owner-target Linux isolation remains
unverified. This recheck made no network, Jev, BTC, time-service, package, or target
provisioning requests. Keep hosted Jev synthetic-connectivity-only, Qwen separate,
BTC packet egress disabled, and production paper-only/fail-closed.

# 2026-12-05 — Current CI/security/package checkpoint for 5054f37

CI `47435070383`, DevSecOps `47435070312`, and Security/package `47435070338`
all passed for graph publication commit `5054f37d6dab993ccd786721ae6a68128ef2d953`.
Offline tests, Linux/Windows target-native release hardening, U7 release catalog,
container build, dashboard packaging, security scans, and drift checks passed.
Evidence is [`btc-ci-release-evidence-2026-12-05-5054f37.json`](evidence/btc-ci-release-evidence-2026-12-05-5054f37.json)
and [`btc-ci-security-package-2026-12-05-5054f37.json`](evidence/btc-ci-security-package-2026-12-05-5054f37.json).

The hosted Linux isolation artifact
[`btc-local-assessor-linux-ci-2026-12-05-5054f37.json`](evidence/btc-local-assessor-linux-ci-2026-12-05-5054f37.json)
remains `unavailable`: the `ubuntu26` runner denied unprivileged UID mapping.
Hosted CI is bounded capability evidence only and does not establish owner-target
Linux isolation. Keep that gate open, as selected by the owner; do not provision
WSL, Docker, Podman, or QEMU.

The current completion audit is
[`btc-goal-completion-audit-2026-12-05.json`](evidence/btc-goal-completion-audit-2026-12-05.json).
Authentic local Jev remains closed-as-unavailable; hosted Jev remains
synthetic-connectivity-only; Qwen remains separately named; BTC packet egress
remains disabled; and production remains paper-only/fail-closed. Prospective BTC
calibration remains open because `clock_error_bound_ms` is null.

# 2026-12-05 — Graph publication checkpoint 003641e

The synchronized docs/evidence checkpoint is `34866cc660d3411a01fba0853ddcebc3e874d5eb`.
The English Understand graph was then published at `003641e035d1d0d0a8bb3c8a2f70eb5e030d3ecb`
with **842 analyzed files, 2,498 nodes, and 3,819 edges**. CI
`47443314059`, DevSecOps `47443314320`, and Security/package `47443314352` all
passed for that graph publication. The owner-target Linux isolation gate and
prospective UTC-bounded BTC calibration gate remain open.

# 2026-12-05 — Read-only Linux target recheck

The latest target check is recorded in
[`btc-gate-recheck-2026-12-05-docker-client-daemon-unavailable.json`](evidence/btc-gate-recheck-2026-12-05-docker-client-daemon-unavailable.json).
The Docker client is present at version `29.10.1`, but the selected
`desktop-linux` daemon is unavailable; WSL reports that Linux is not installed,
and Podman/QEMU are absent. No daemon start, WSL install, package install, or
target provisioning was attempted. Owner-target Linux isolation remains
unverified, so the gate stays open.

# 2026-12-07 — Hosted artifact verification and final graph refresh

The hosted CI evidence for source checkpoint `01d8f80` is recorded in
[`btc-ci-release-evidence-2026-12-07-01d8f80.json`](evidence/btc-ci-release-evidence-2026-12-07-01d8f80.json)
and [`btc-ci-security-package-2026-12-07-01d8f80.json`](evidence/btc-ci-security-package-2026-12-07-01d8f80.json).
CI `47701172924`, DevSecOps `47701172956`, and Security/package `47701172968`
all succeeded. The Linux isolation artifact was downloaded and verified: its
archive SHA-256 is `bded78ce71af6f0893328188a441aa1c02e6054522ea0a8b200a2de2d8144b24`
and its payload records unavailable UID mapping on `ubuntu26` image
`20261129.15.1`. This remains bounded hosted capability evidence and does not
close owner-target Linux isolation.

The current completion audit is
[`btc-goal-completion-audit-2026-12-07.json`](evidence/btc-goal-completion-audit-2026-12-07.json).
The final English Understand graph refresh from source/docs checkpoint
`36fb52d` is published at `7a045e9` and contains **850 analyzed files,
2,506 nodes, and 3,832 edges**;
symbol validation passed. Linux owner-target isolation and prospective
UTC-bounded BTC calibration remain open. Hosted Jev stays synthetic-connectivity
only, authentic local Jev remains closed-as-unavailable, Qwen remains separate,
BTC packet egress remains disabled, and production remains paper-only/fail-closed.
