# Rust AI demo CLI

This is the Rust-first presentation surface for the CS311 AI Engineering
project. It keeps the Python Market OS engine as the source of truth and adds a
small offline orchestration demo for Jev, MiniRAG, Agent, Memory, MCP and
Context.

## Run

Install Rust with Rustup first. On Windows, use the official installer at
<https://rust-lang.org/tools/install/>, then open a new terminal. From the
repository root. The MSVC target also needs Visual Studio Build Tools with the
**Desktop development with C++** workload; VS Code alone is not enough.
With `winget`, start the installer using
`winget install -e --id Microsoft.VisualStudio.BuildTools`, select that
workload, finish installation, and open a new terminal.

```powershell
cargo run --locked --bin market -- demo
cargo run --locked --bin market -- demo --paper-trade long
cargo run --locked --bin market -- tools
```

With MARKET_OS_ROOT set to a trusted checkout, the command reads local evidence, runs Python BTC replay with an eight-second timeout and writes artifacts to
`.market_os/ai-demo/`:

- `mcp-trace.jsonl`: typed tool trace;
- `memory.jsonl`: session memory;
- `catalog.jsonl`: research artifact catalog;
- `context.json`: latest versioned context snapshot;
- `chart-events.jsonl`: paper event markers for a future UI.

The default mode runs offline without credentials. It matches phrases
against bundled passages. Hosted Jev routing is opt-in. All examples use
paper data and never submit orders.

Interactive prompt install:

    cargo install --path apps/cli-rust --locked --bin market --force
    market

Codex-style install straight from the GitHub repository (after the commit is
pushed):

    cargo install --git https://github.com/Acceleratorer/Autonomous-Market-OS.git --bin market --locked --force market-os
    market

The final command is always `market`. The package name is `market-os`, so the
crates.io install is:

    cargo install market-os
    market

Ask “Phiên trước lời hay lỗ?” or “Rủi ro khi dùng đòn bẩy là gì?”.
Open `/sources` for the evidence behind the last answer and `/trace` for
the technical breakdown. Only `/paper long` and `/paper short` create local
chart events in chat. Ask “Lệnh gần nhất là gì?” to recall the last example
in this session. Use `/status`, `/tools`, `/help`, `/clear` and `/quit` as needed.

The default mode uses templates and phrase matching over six B2–B5
summaries. `market eval` runs the 12-case CS311 retrieval set and reports
Top-1, Top-3, rejection and answerability accuracy. `market eval --rag` repeats the same
set through local MiniRAG. `--jev` is available only for a rehearsed,
credentialed run because each supported question can incur provider usage. Set `$env:MARKET_OS_ROOT = (Get-Location).Path` in a trusted checkout for source excerpts and Python replay. By default,
the CLI uses bundled excerpts and saves questions and traces to
`%LOCALAPPDATA%/market-os/ai-demo` on Windows, or in the user state
directory under XDG_STATE_HOME or ~/.local/state on Unix.

## Femme, Jev and MiniRAG (0.1.4)

The default prompt runs without Python or credentials. To opt into the
local MiniRAG index, select a trusted Python 3.12 environment containing
HKUDS MiniRAG and its cached tokenizer. The checkout's prepared runtime
can be selected once in PowerShell.

    market setup (Resolve-Path .market_os/runtimes/minirag-btc-py312/Scripts/python.exe).Path
    market

Setup checks local retrieval before saving the interpreter path in the
user state directory. MARKET_OS_MINIRAG_PYTHON overrides it for a session.
See the [CS311 guide](https://github.com/Acceleratorer/Autonomous-Market-OS/blob/main/docs/CS311-AI-ENGINEERING-DEMO.md)
for a fresh environment. Only use a trusted Python executable.

- /rag on uses local MiniRAG with deterministic topic extraction.
- /ai on also sends each new supported question to TypeSafe Jev for topic
  selection. Requires TYPESAFE_API_KEY. API usage may incur charges. Use
  synthetic questions. Never paste credentials, packets or personal data.
- /ai off returns to the offline keyword mode. The next session starts offline.
- /trace shows the actual model, topic, confidence and retrieval path.
  Confidence describes routing, never the probability of a price move.

The temporary FemmeSoule demo GIF loops while the interactive welcome prompt waits for input.
Submitting a line or resizing stops playback. Use /clear to restart it. Set MARKET_OS_NO_MOTION=1 to show a still.
Set `MARKET_OS_NO_AVATAR=1` to skip it or `MARKET_OS_AVATAR_GIF` to a local
GIF path. Piped output is plain by default. Use `MARKET_OS_COLOR=0` or
`NO_COLOR=1` to disable color and `MARKET_OS_COLOR=1` to force it.

For detailed output use `market demo`. The MCP server speaks newline-delimited
JSON-RPC. Try this in PowerShell after installation.

    '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}' | market mcp

## Retrieval evaluation

Run `market eval` for 12 development cases or `market eval --holdout` for
40 separate Vietnamese questions. Add `--json` for actual routes and latency.
Optional `--rag` checks local MiniRAG. Optional `--jev` sends supported synthetic
questions to TypeSafe and may incur charges. Top-k uses only answerable cases.
Rejection uses unsupported cases. Fallbacks receive no credit.
