# CS311 AI Engineering Demo

## Project direction

**Autonomous Market OS: an evidence-grounded AI assistant for BTC market
research and safe paper simulation.**

The complete project is demonstrated through one user flow:

```text
user question
  -> Jev-backed MarketResearchAgent
  -> MiniRAG local evidence retrieval
  -> MCP tool calls into Market OS
  -> deterministic baseline, risk and replay results
  -> grounded explanation with citations
  -> versioned context, memory, catalog and chart events
```

The deterministic Python engine remains authoritative for market math, PnL,
margin, risk, paper execution and replay. Jev interprets intent, plans tool
calls and explains evidence. It never chooses leverage, size, execution or a
live order.

## Concepts shown in the demo

| AI Engineering concept | Demo implementation |
| --- | --- |
| LLM | Jev recorded adapter (`jev-recorded` in offline mode) |
| RAG | local MiniRAG-style lexical retrieval over reports and evidence |
| Agent | one `MarketResearchAgent` with a crypto profile |
| Memory | append-only session records in `memory.jsonl` |
| MCP | typed tool registry and trace in `mcp-trace.jsonl` |
| Context | versioned `context.json`, catalog entries and chart events |

## Reproducible CLI demo

Install Rustup on Windows from <https://rust-lang.org/tools/install/> and open
a new terminal before running the commands below. Because Cargo compiles the
CLI locally, install Visual Studio Build Tools with the **Desktop development
with C++** workload as well.

```powershell
cargo run --manifest-path apps/cli-rust/Cargo.toml -- demo
cargo run --manifest-path apps/cli-rust/Cargo.toml -- demo --paper-trade long
```

The second command demonstrates the context loop. It appends a paper-only
event, updates the chart event stream and records the event in memory. The
paper event is local synthetic state and does not submit an exchange order.

## Presentation story

1. Ask for a BTC analysis in natural language.
2. Show MiniRAG citations from B2/B5 evidence.
3. Show MCP tools and their structured results.
4. Explain why the baseline leads to HOLD/REVIEW.
5. Confirm a paper-only long or short event.
6. Open `context.json`, `memory.jsonl`, `catalog.jsonl` and
   `chart-events.jsonl` to show the state update.

The UI can later consume these artifacts. The CLI is the first reliable demo
surface because it is local, reproducible and exposes the full trace.

The CLI presentation layer uses a terminal banner, semantic color states and a
short ANSI spinner. These effects are disabled for piped output, `NO_COLOR=1`
and CI, so captured logs stay readable. Use a GIF or screen recording in the
slides when you want to show the interaction visually; keep the executable
surface text-based for portability.

For the interactive presentation mode:

    cargo install --path apps/cli-rust --force
    market

After the repository is pushed, teammates can install it without a checkout:

    cargo install --git https://github.com/Acceleratorer/Autonomous-Market-OS.git --bin market --locked --force market-os
    market

The package name is `market-os`, and both install paths expose the same
`market` binary. After publishing, the short crates.io flow is:

    cargo install market-os
    market

The prompt accepts natural-language questions plus /paper long, /paper short,
/tools, /help and /quit.

The binary also serves the MCP surface over newline-delimited stdio JSON-RPC.
For a quick tool discovery check:

    @('{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}') |
      .\apps\cli-rust\target\debug\market-os-agent.exe mcp
