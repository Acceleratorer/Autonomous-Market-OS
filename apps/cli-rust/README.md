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
cargo run --manifest-path apps/cli-rust/Cargo.toml -- demo
cargo run --manifest-path apps/cli-rust/Cargo.toml -- demo --paper-trade long
cargo run --manifest-path apps/cli-rust/Cargo.toml -- tools
```

The command looks for the repository root, reads local evidence, calls the
Python BTC replay when Python is available, and writes inspectable artifacts to
`.market_os/ai-demo/`:

- `mcp-trace.jsonl`: typed tool trace;
- `memory.jsonl`: session memory;
- `catalog.jsonl`: research artifact catalog;
- `context.json`: latest versioned context snapshot;
- `chart-events.jsonl`: paper event markers for a future UI.

The default mode is offline and paper-only. Jev is represented by a recorded
adapter; no credentials, live order, exchange mutation, or model request is
needed for the demo.

Interactive prompt install:

    cargo install --path apps/cli-rust --force
    market

Codex-style install straight from the GitHub repository (after the commit is
pushed):

    cargo install --git https://github.com/Acceleratorer/Autonomous-Market-OS.git --bin market --locked --force market-os
    market

The final command is always `market`. The package name is `market-os`, so the
crates.io install will be:

    cargo install market-os
    market

The prompt accepts natural-language questions. Use /paper long or /paper
short for a local paper event, /tools to inspect MCP tools, and /quit to exit.
When run from a checkout it uses the repository evidence. A crates.io install
uses bundled fallback evidence and stores state under the user data directory;
set `MARKET_OS_ROOT` to a checkout when you want the full evidence set.

The demo crate includes the FemmeSoule avatar GIF, so a normal `market` install
plays it automatically at startup. To override it with another local GIF:

```powershell
$env:MARKET_OS_AVATAR_GIF = "E:\SteamLibrary\steamapps\common\PUKEY_GODDESS_SHOT_TRICK\DigitalArtbook\GIF\FemmeSoule_Standby_B02.gif"
$env:MARKET_OS_COLOR = "1"
market
```

The CLI downsamples the GIF into ANSI truecolor frames and clears it after the
short intro. Set `MARKET_OS_NO_AVATAR=1` to skip the animation. The bundled
asset is part of this temporary demo release; future mascot work can replace
it with an original project-owned asset.

### Terminal presentation

The interactive prompt uses a small ANSI spinner, semantic colors and section
headers for LLM, RAG, Agent, MCP and Context. It automatically falls back to
plain text when output is piped. Set `NO_COLOR=1` or `MARKET_OS_COLOR=0` to
disable color explicitly; set `MARKET_OS_COLOR=1` to force it in a compatible
terminal. GIF files are better suited to the README or a presentation capture;
the terminal UI uses ANSI frames so it stays portable across PowerShell, CMD
and CI logs.

MCP stdio smoke command:

    @('{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}') |
      .\apps\cli-rust\target\debug\market-os-agent.exe mcp

The server returns tool definitions from tools/list and structured JSON from
tools/call. This is the seam for a future Jev client or web app.
