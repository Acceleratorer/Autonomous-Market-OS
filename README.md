# Autonomous Market OS

Synthetic, paper-only market research and portfolio inspection workspace.
The default product boundary is read-only and paper-only. The repository does
not store provider credentials or expose exchange-account access. Public
Binance market-data and hosted Jev requests are available only through bounded,
explicit opt-in flows; BTC evidence packets remain local. The Python gateway
is private/loopback-only, and there is no public HTTP/CLI mutation route or live
trading path.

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

## Workspace layout

This repository is the separate fusion project. The original HKUDS repositories live under `company-projects/` and remain independent Git repositories with their own histories, branches, dependencies, and working changes.

```text
HKUDS/
├── company-projects/        # Original repositories; do not merge into this Git history
│   ├── AI-Trader/
│   ├── ClawWork/
│   ├── CLI-Anything/
│   ├── DeepCode/
│   ├── DeepTutor/
│   ├── LightRAG/
│   ├── MiniRAG/
│   ├── nanobot/
│   ├── OpenHarness/
│   ├── Paper2Slides/
│   ├── RAG-Anything/
│   ├── Vibe-Trading/
│   └── ViMax/
├── market_os/               # Fusion product implementation; see STRUCTURE.md
├── apps/                    # thin web, CLI, and gateway surfaces
├── docs/                    # Fusion plans, decisions, and evidence
└── pyproject.toml
```

The fusion project consumes the original repositories through adapters and documented contracts. It does not own their source trees.

This is a personal project for market research, reproducible backtesting, paper trading, and later controlled execution.

This repository owns the shared contracts, workflow orchestration boundary, persistence model, CLI, and service API. The source projects remain independent repositories and are connected through narrow adapters:

- `Vibe-Trading`: research and backtesting
- `LightRAG` / `RAG-Anything`: retrieval and document understanding
- `AI-Trader`: signals and paper execution
- `OpenHarness`: proposed orchestration runtime
- `nanobot` / `DeepCode`: future runtime and channel adapters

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

## CS311 AI Engineering demo

Run the Vietnamese BTC assistant with Rust and Cargo. Windows MSVC also
requires the C++ Build Tools described below.

    cargo install market-os --locked
    market --version
    market

For the 0.1.4 preview, run `cargo run --locked --bin market` from this
checkout or install it with `cargo install --path apps/cli-rust --locked --force`.
The bundled FemmeSoule GIF plays once and stays beside the title in a
compatible color terminal. Set `MARKET_OS_NO_MOTION=1` for a still portrait
or `MARKET_OS_NO_AVATAR=1` to hide it.

    Phiên trước lời hay lỗ?
    53,49% có ý nghĩa gì?
    /sources
    /paper long
    Lệnh gần nhất là gì?
    /trace
    /quit

The default chat uses offline phrase matching. Follow the
[CS311 setup guide](docs/CS311-AI-ENGINEERING-DEMO.md) to enable local
MiniRAG with `/rag on`. With `TYPESAFE_API_KEY` set, `/ai on` also sends
new questions to hosted Jev for topic selection. Use synthetic questions
only. API usage may incur charges. Rust displays prepared answers grounded
in four B2/B5 summaries. No mode submits orders.

[CS311 theory and report](docs/CS311-AI-ENGINEERING-REPORT.md) explains the
architecture, evidence, verification, and remaining work in Vietnamese.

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

### Fastest teammate test

Rust/Cargo is required first. On Windows, install Rustup from
<https://rust-lang.org/tools/install/> (choose the default stable toolchain),
then close and reopen PowerShell or CMD so `%USERPROFILE%\.cargo\bin` is added
to `PATH`.

The Rust MSVC build also needs the free Visual Studio Build Tools. In the
installer, select **Desktop development with C++**. VS Code alone does not
include `link.exe`. If a normal PowerShell still cannot find the linker, open
**Developer PowerShell for Visual Studio** and rerun the install command.

If `winget` is available, start the installer with:

    winget install -e --id Microsoft.VisualStudio.BuildTools

Then select **Desktop development with C++**, finish the installation, and
open a new terminal.

Verify the toolchain:

    cargo --version

Then, from any directory, install the GitHub build:

    cargo install --git https://github.com/Acceleratorer/Autonomous-Market-OS.git --bin market --locked --force market-os

Or, from a checkout, run:

    cargo install --path apps/cli-rust --force

Open a new terminal and run:

    market

Use the walkthrough above. Run `market demo` for the detailed trace.

If Windows reports that market is not recognized, close and reopen the
terminal so the Cargo bin directory is reloaded into PATH.

## Project guidance

- [Contributing](CONTRIBUTING.md)
- [JavaScript package management](docs/JS-PACKAGE-MANAGEMENT.md)
- [Security policy](SECURITY.md)
- [MIT License](LICENSE)
- [DevOps runbook](docs/DEVOPS-RUNBOOK.md)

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
