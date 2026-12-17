# CS311 AI Engineering demo

## Two-minute rehearsal

Use Windows Terminal with Rust and MSVC C++ Build Tools. Run
`cargo run --locked --bin market` in this checkout or install the candidate
with `cargo install --path apps/cli-rust --locked --force`. Once 0.1.2 is
published, `cargo install market-os --locked --force` installs it from crates.io.
Check `market --version` before presenting. The startup GIF is optional.
Set `$env:MARKET_OS_NO_AVATAR = "1"` to skip it.

| Type in `market` | What to show |
| --- | --- |
| Phiên trước lời hay lỗ? | The 9 December 2026 B5 fixture ended at 998.51 USDT after 0.71 loss and 0.78 fees. |
| 53,49% có ý nghĩa gì? | Both B2 models predicted the non-positive class every time. Accuracy reflects its frequency. |
| /sources | Compare the retrieved excerpt with the [B2 report](B2-BTC-FEATURES-BASELINES-REPORT.md). |
| rui ro khi long BTC | Accent-insensitive retrieval points to the [B5 contract](B5-PAPER-DERIVATIVES-CONTRACT.md). |
| /paper long | Append one synthetic chart marker. No exchange or ledger fill occurs. |
| Lệnh gần nhất là gì? | Recall the side from this session. |
| /trace | Inspect the previous turn without replaying it or writing a second event. |
| Giá BTC hôm nay? | The assistant has no current quotes. |
| /quit | End the session. |

## What the demo establishes

| Concept | Implementation and limits |
| --- | --- |
| LLM | Jev is an offline profile. This CLI uses prepared answers and makes no inference request. |
| RAG | Vietnamese phrase ranking over four curated summaries, with repository or bundled excerpts. No vector index or generative synthesis. |
| Agent | A deterministic router selects local tools from retrieved topics and explicit paper commands. |
| Memory | In-process recall of the last turn and side. Questions are logged to memory.jsonl. Restarting clears recall. |
| MCP | The chat uses the same Rust handlers as the standalone stdio server. The trace shows in-process calls. |
| Context | Each persisted turn updates context.json, catalog.jsonl and mcp-trace.jsonl. Only explicit paper events append chart-events.jsonl. |

The [B5 session](evidence/b5-realtime-paper-2026-12-09.json) is historical.
Baseline, risk and balance tools expose recorded values. To enable Python replay and checkout evidence, run `$env:MARKET_OS_ROOT = (Get-Location).Path` from a trusted repository root. Replay times out after eight seconds. The standalone crate reports when replay is unavailable.
The CLI produces chart data. The web preview is separate.

Run `market demo --paper-trade long` for technical output. For an independent
MCP demonstration in PowerShell, run the following after installation.

    '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}' | market mcp
    '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_market_research","arguments":{"query":"baseline BTC"}}}' | market mcp

State lives in `.market_os/ai-demo` with MARKET_OS_ROOT set. Otherwise the CLI uses XDG_STATE_HOME or ~/.local/state on Unix and
`%LOCALAPPDATA%/market-os/ai-demo` for a standalone Windows installation.
Use synthetic questions. Avoid displaying personal paths during the talk.
