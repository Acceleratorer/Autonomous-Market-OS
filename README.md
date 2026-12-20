# Autonomous Market OS

**Ask a BTC research question in Vietnamese, inspect the source and replay a paper scenario from one terminal.**

[15-minute walkthrough](docs/CS311-AI-ENGINEERING-DEMO.md) · [Báo cáo CS311](docs/CS311-AI-ENGINEERING-REPORT.md) · [40 test questions](apps/cli-rust/src/holdout.csv) · [CLI reference](apps/cli-rust/README.md)

<img align="right" width="112" src="apps/cli-rust/assets/FemmeSoule_Standby_C011.gif" alt="Femme, the CLI welcome animation">

## Try the offline assistant

The Rust CLI ships with six research summaries. It runs offline by default, requires no API key and cannot place live orders. For the CS311 demo, use the binary built from this checkout. No web server is needed.

```sh
git clone https://github.com/Acceleratorer/Autonomous-Market-OS.git
cd Autonomous-Market-OS
cargo run --release --locked --bin market
```

Install [Rust](https://rustup.rs/) first. Windows MSVC also needs **Desktop development with C++** in Visual Studio Build Tools. Build before class, then launch `.\target\release\market.exe` directly in PowerShell. Set `MARKET_OS_NO_MOTION=1` for a still portrait.

## Three minutes in the terminal

```text
market> 53,49% có ý nghĩa gì?
  Hai mô hình đều đoán BTC không tăng ở mọi mẫu kiểm tra.
  Chúng đúng 53,49% vì đó là tỷ lệ mẫu không tăng trong tập này.
  Kết quả đó chưa cho thấy mô hình phân biệt được lúc tăng và lúc giảm.
  Nguồn · B2
```

| Type next | What to look for |
| --- | --- |
| `/sources` | Read the passage behind the [B2 baseline](docs/B2-BTC-FEATURES-BASELINES-REPORT.md). |
| `/trace` | Follow the local router, keyword retrieval and Rust tools. Live orders stay disabled. |
| `/paper long` | Record a simulated long example in the local session. |
| `Lệnh gần nhất là gì?` | Recall the example without creating another event. |
| `Giá BTC hôm nay?` | The assistant explains that it has no live quote. |
| `/quit` | Return to the shell for evaluation. |

## How a question becomes an answer

```mermaid
flowchart LR
    Q["Vietnamese question"] --> G{"In scope?"}
    G -->|Yes| K["Local phrase matching"]
    K --> E{"Evidence found?"}
    E -->|Yes| T["Rust tools"]
    T --> A["Cited answer"]
    G -->|No| R["Decline"]
    E -->|No| R
    A --> S["/sources and /trace"]
```

The default path uses prepared answers. Optional local MiniRAG checks candidate passages. Hosted Jev can select a topic when explicitly enabled. It receives new questions and routing instructions and may incur charges. Use synthetic questions only. Local evidence, history and paper events stay on the machine.

## Which questions should the assistant answer?

The [holdout](apps/cli-rust/src/holdout.csv) contains 28 questions with a source and 12 outside scope. In the [recorded comparison](docs/CS311-AI-ENGINEERING-REPORT.md), Jev rejected three more unsupported questions than keyword matching. It also rejected three more questions that had a source.

| Measure | Offline keywords | Local MiniRAG | Jev + MiniRAG |
| :--- | ---: | ---: | ---: |
| Correct first source | 21/28 | 22/28 | 23/28 |
| Correct source in top three | 23/28 | 22/28 | 23/28 |
| Correct rejection | 8/12 | 8/12 | 11/12 |
| Incorrect rejection | 2/28 | 2/28 | 5/28 |
| Correct answer or reject decision | 34/40 | 34/40 | 34/40 |
| Median lookup time (ms) | 0.048 | 1.743 | 784.312 |

Answerability measures whether to answer, regardless of which source was selected. These are single-run retrieval results on a small authored set. They do not measure trading returns. The separate 12 development questions yielded 9/9 first-source hits and 3/3 correct rejections offline.

```sh
cargo run --release --locked --bin market -- eval
cargo run --release --locked --bin market -- eval --holdout
cargo run --release --locked --bin market -- eval --holdout --json
```

## Beyond the CLI

The Python research engine supports reproducible backtests, risk checks and synthetic portfolios. The gateway stays on loopback. Public market-data requests require explicit opt-in. Private BTC evidence stays local.

<details>
<summary>Python, web, desktop and container setup</summary>

## Clone and run

```bash
git clone https://github.com/Acceleratorer/Autonomous-Market-OS.git
cd Autonomous-Market-OS

python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

python -m pip install -e . pytest
python -m pytest -q
python -m apps.gateway --host 127.0.0.1 --port 8787
```

In a second terminal:

```bash
cd apps/web/next-operator
corepack enable
pnpm install --frozen-lockfile
pnpm run dev
```

Open `http://127.0.0.1:3000`. The Next.js operator reads the Python gateway
server-side and keeps all accounting, risk, persistence, recovery, replay,
audit, backup, and portfolio inspection authority in Python.

The repository keeps the web operator and Electron shell as independent
JavaScript package roots. Both pin `pnpm@11.25.0` through `packageManager` and
commit a `pnpm-lock.yaml`; there is intentionally no root JavaScript workspace.
See [`docs/JS-PACKAGE-MANAGEMENT.md`](docs/JS-PACKAGE-MANAGEMENT.md) for the
reproducible install, CI, Docker, and desktop workflows.

## Local Electron shell

The desktop slice reuses the built Next.js operator and starts the Python
gateway on loopback; it does not ship a second renderer:

```bash
cd apps/web/next-operator
pnpm install --frozen-lockfile
pnpm run build

cd ../../desktop/electron
pnpm install --frozen-lockfile
pnpm run start
```

Use `pnpm test` in `apps/desktop/electron` for the local lifecycle/security
and U6.4-B release-contract checks. U6.4-A provides the unsigned artifact and
clean-directory smoke; U6.4-B adds external-key signing, hash-gated
current/known-good slot promotion, failed-launch restoration, and explicit
rollback. U6.4-C runs target-native Windows/Linux CI packaging, signed smoke,
and a two-version rollback drill. U7-G adds a deterministic quality-benchmark
reviewer report, U7-H adds a synthetic-session accounting reviewer report, and
U7-I adds a fail-closed local evidence pack index. U7-J adds a synthetic
economic observability report, U7-K adds a typed CLI tool registry audit, and
U7-M adds a fail-closed Windows/Linux release evidence drift audit, U7-N
joins the committed evidence pack with hosted release provenance, and U7-O
catalogs the complete U7-N/J/K/L evidence surface with stable JSON/Markdown
output; real-model
promotion and provider cost reporting remain deferred. Owner-VM
promotion remains a separate U5.5 gate.

## Container quick start

The local container shape keeps Python on loopback inside a shared network
namespace and exposes only the operator on host loopback:

```bash
docker compose up --build
```

Open `http://127.0.0.1:3000`. This is a private development package. It does
not configure Tailscale, public ingress, credentials, live data, or mutation
routes.

For a private Kubernetes development shape, see
[`deploy/k8s/README.md`](deploy/k8s/README.md). For the owner-approved U5.5
Linux/systemd/Tailscale promotion path, see
[`deploy/u5-5/README.md`](deploy/u5-5/README.md).

Infrastructure and operations packaging lives under `deploy/iac/`:
Terraform validates the provider-neutral U5.5 contract and Ansible prepares
the private Linux host. Optional local observability is documented in
[`observability/README.md`](observability/README.md); optional offline MLOps
tracking is documented in [`mlops/README.md`](mlops/README.md).

</details>

<details>
<summary>Research engine, B5 paper derivatives and validation</summary>

## Current Slice

The Phase 0 slice runs a deterministic US equities/ETF workflow:

1. Create a research task.
2. Retrieve timestamped market and document evidence.
3. Produce cited research.
4. Run a reproducible backtest.
5. Create a paper-only order plan.
6. Apply risk checks.
7. Persist events and artifacts.
8. Expose the workflow through the CLI and service API.

Live execution is disabled in `market-os.v1`.

## B5 paper derivatives

The separate B5 slice adds a synthetic BTCUSDT USDT-margined perpetual with
isolated margin, bounded leverage up to 5x, one-way signed long/short
positions, funding, mark/index validation, liquidation, local ledger, and
recovery. Run the reproducible 1,000 USDT paper demonstration with:

```bash
python -m scripts.run_b5_paper_demo
```

The report is written under `.market_os/b5-paper-demo-<date>/`. It never calls
an exchange or provider and cannot submit a live order. Read the [B5 contract](docs/B5-PAPER-DERIVATIVES-CONTRACT.md)
and [B5 decision](docs/decisions/ADR-0062-b5-paper-derivatives-boundary.md)
before changing derivative semantics. B4 Spot remains a separate long-only
surface; the committed [B5 demo evidence](docs/evidence/b5-paper-demo-2026-12-08.json)
records the latest 1,000 USDT run; Jev remains advisory and cannot set
leverage, size, or execution.

Run a bounded realtime paper observation against public BTCUSDT market data
with the local math/risk engine:

```bash
python -m scripts.run_b5_realtime_paper_observer \
  --duration-seconds 1800 --interval-seconds 60
```

The observer reads a public Spot ticker and closed 1m candles, creates
synthetic B5 events locally, and persists a replayable ledger. It never sends
BTC data to Jev and never calls an exchange order endpoint. The latest run is
summarized in [B5 realtime evidence](docs/evidence/b5-realtime-paper-2026-12-09.json).
By default it writes to `.market_os/b5-realtime-paper-<UTC-date>/`.

## Checks

```text
python -m pytest -q market_os/tests
python -m compileall -q market_os
```

See `STRUCTURE.md`, `docs/PRODUCT-VISION.md`, `docs/PHASES.md`, `docs/ROADMAP.md`, `docs/TARGET-STRUCTURE.md`, `docs/APP-SURFACES-CONTRACT.md`, `docs/WEB-STACK-OPTIONS.md`, `docs/U5.5-AUTHENTICATED-CONNECTED-WEB-CONTRACT.md`, `docs/U5.2-STATIC-DEPLOYMENT-READINESS.md`, `docs/FUSION-MAP.md`, `docs/INTEGRATION-GUIDE.md`, and `docs/decisions/ADR-0001-phase-0.md` for the product boundary and next milestone.

The current web surface is a static, read-only paper-only preview. Build it
with `python scripts/build_web_artifact.py --output <new-directory>`; public
deployment and authenticated access remain separate gates.

</details>

<details>
<summary>Maintainer release instructions</summary>

### Publish `market-os` to crates.io (maintainer)

For future releases, sign in to
[crates.io](https://crates.io/), verify the account email, create an API token
from the account settings page, and run these commands from the repository
root. Paste the token only into the local `cargo login` prompt; never commit or
share it.

    cargo login
    cargo publish --dry-run --package market-os
    cargo publish --package market-os

After the upload propagates, verify the public install:

    cargo info market-os --registry crates-io
    cargo install market-os --locked
    market

Crate releases are permanent. For a later release, increment the package
version in `apps/cli-rust/Cargo.toml`, commit and push it, then publish that new
version.

For the controlled CI/CD path, add the `CRATES_IO_TOKEN` repository secret and
use the manual [release workflow](docs/RELEASING-MARKET-OS.md). It runs
formatting, compilation, Clippy, tests and `cargo publish --dry-run` on every
manual run; choose `publish` only when you want to upload the version.

</details>

## Project guidance

- [Contributing](CONTRIBUTING.md)
- [JavaScript package management](docs/JS-PACKAGE-MANAGEMENT.md)
- [Security policy](SECURITY.md)
- [MIT License](LICENSE)
- [DevOps runbook](docs/DEVOPS-RUNBOOK.md)

<details>
<summary>Shared project knowledge</summary>

## Shared project knowledge

Git is the shared memory for contributors and coding agents; project context
should not depend on one person's chat history, account, or local setup. The
project direction is math and probability first: Market OS owns stability,
calibration, risk, and paper decisions, while Jev's intended role is advisory
evidence support, contradiction detection, and abstention. Authentic local Jev
availability and local-use terms remain unverified.

Before taking a slice, start with the [contributor start packet](docs/CONTRIBUTOR-START.md),
then read the [current goal](docs/GOAL-PROMPT.md),
[next-work handoff](docs/NEXT-WORK-HANDOFF.md), and the
[collaborator workflow](docs/COLLABORATION-WORKFLOW.md). Stable decisions live
in [`docs/decisions/`](docs/decisions/); dated findings and reproducible results
live in [`docs/research/`](docs/research/) and [`docs/evidence/`](docs/evidence/).
The committed Understand Anything snapshot at
[`.ua/knowledge-graph.json`](.ua/knowledge-graph.json) gives every collaborator
the same code map, architecture layers, relationships, and guided tour. Its
tracked scan and fingerprint baselines support incremental refreshes. See the
[graph guide](docs/UNDERSTAND-GRAPH.md) and
[knowledge maintenance contract](docs/KNOWLEDGE-MAINTENANCE.md) for exploration,
freshness, refresh, and pull-request checks. CI runs the same dependency-free
shared-knowledge validator used locally.

Quick check for a fresh clone or handoff:

```powershell
python scripts/shared_knowledge_status.py
python scripts/ci_checks.py validate-shared-knowledge
```

The status command reports the graph checkpoint, source drift, inventory, and
the exact next maintenance action. Run it before editing and include its result
in the PR handoff when the graph or canonical knowledge changed. The repository
PR template carries the same knowledge and graph checklist into every review.

</details>
