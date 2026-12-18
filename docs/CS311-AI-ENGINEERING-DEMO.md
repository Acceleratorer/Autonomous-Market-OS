# CS311 AI Engineering demo

## Two-minute rehearsal

Use Windows Terminal with Rust and MSVC C++ Build Tools. Run
`cargo run --locked --bin market` in this checkout or install the candidate
with `cargo install --path apps/cli-rust --locked --force`. Once 0.1.4 is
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

## Frozen offline rehearsal on this Windows machine

The presentation path is offline by design. It does not need Python, a
network connection, a TypeSafe key or a repository checkout at runtime.
The release binary was rebuilt and exercised on 2026-12-17.

    cargo test -p market-os --locked
    cargo build --release --locked
    python scripts/smoke_market_cli.py (Resolve-Path target/release/market.exe).Path

The three checks passed with eight Rust tests. The smoke check covered
Vietnamese chat, paper-only events, trace, the stdio MCP surface and the
bundled Femme GIF. Verify the local artifact before leaving for class.

    market --version
    market

Use this sequence in the prompt.

    53,49% có ý nghĩa gì?
    /sources
    /trace
    /paper long
    Lệnh gần nhất là gì?
    /quit

For the retrieval evaluation, run `market eval` offline. It uses 12 frozen
questions with expected B2/B5 sources plus three out-of-scope questions. The
current result is Top-1 75%, Top-3 75% and abstention accuracy 100%.
`market eval --rag` runs the same set through MiniRAG locally. Do not run
`market eval --jev` during the talk unless the provider runtime and cost have
already been rehearsed.

The captured fallback is [the offline transcript](evidence/cs311-offline-demo-transcript-2026-12-17.txt).
Its release binary hash and check results are in [the demo manifest](evidence/cs311-offline-demo-manifest-2026-12-17.json).
Keep the shell in offline mode for the main talk. `/rag on` and `/ai on`
are optional follow-up demonstrations after a rehearsal on the same machine.

## Real Jev and MiniRAG rehearsal

The optional runtime is separate from the Rust package. From a trusted
checkout with Python 3.12 and Git installed, reproduce the pinned development
environment below. If the runtime and tokenizer already exist, set `$venv`
and skip to `market setup`. The initial install and tokenizer download
require a network.

    $venv = ".market_os/runtimes/minirag-btc-py312"
    py -3.12 -m venv $venv
    & "$venv/Scripts/python.exe" -m pip install --no-deps -r docs/evidence/btc-minirag-runtime-freeze-2026-11-19.txt
    $env:TIKTOKEN_CACHE_DIR = "$((Resolve-Path $venv).Path)/tiktoken-cache"
    & "$venv/Scripts/python.exe" -c "import tiktoken; tiktoken.encoding_for_model('gpt-4o')"
    market setup (Resolve-Path "$venv/Scripts/python.exe").Path
    market

1. Try /rag on and ask “Phiên trước mất bao nhiêu phí?”. MiniRAG builds a
   temporary index and reuses it for the session. A cold start took about
   27 seconds on the demo machine. Run this first question before presenting,
   check for the B5 session citation, then use /clear and keep the same
   shell open. Switching from /rag on to /ai on reuses the index.
2. With TYPESAFE_API_KEY set in the calling environment, use /ai on.
   Only the new question and fixed routing instructions go to TypeSafe.
   Use synthetic questions only. Usage can be billed. Local commands,
   evidence, session history and chart events stay on the machine.
3. Ask “Nếu cứ đoán một phía thì làm sao biết máy có giỏi không?” and
   inspect /trace. The rehearsal returned jev-1.14.0, BASELINE and B2.
   A different live model or question can give a different routing decision.
4. Use /sources to inspect the passage. Use /ai off to end hosted routing.
   A new session defaults to local keyword search.

The CLI uses [Jev Choice](https://docs.typesafe.ai/primitives/choice.md)
for read-only help topics. An OTHER decision or confidence below 0.45
leads to abstention. This demo threshold has not been calibrated. MiniRAG
uses the upstream mini query mode with local hashed token vectors and a
four-topic graph. Answers use prepared Vietnamese text for returned source
IDs. If Jev times out, the CLI uses local phrases to choose topics for
MiniRAG. If MiniRAG fails, the CLI falls back to phrase matches. Check
`/trace` to see which path ran. These calls never assess BTC
packets or trigger a paper event. The separate BTC assessment gates remain.

## What the demo establishes

| Concept | Implementation and limits |
| --- | --- |
| LLM | Optional hosted Jev selects the question topic. Rust presents the answer. |
| RAG | Optional MiniRAG over four B2/B5 summaries. The offline fallback ranks Vietnamese phrases. `market eval` reports retrieval and abstention metrics. |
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
