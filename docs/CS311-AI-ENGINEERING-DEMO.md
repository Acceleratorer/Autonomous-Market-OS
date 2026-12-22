# CS311 AI Engineering demo

## Fifteen minutes, one terminal

| Time | Focus | Evidence |
| --- | --- | --- |
| 0–3 min | Why 53.49% can be misleading | Both baselines always predict the non-positive class. |
| 3–7 min | Follow a Vietnamese question | Scope check, local retrieval, Rust tools, cited response. |
| 7–10:45 | Compare the B5 session and the retrieval study | Separate trading results from the [40-question evaluation](CS311-AI-ENGINEERING-REPORT.md). |
| 10:45–13:45 | Choose the live sequence or offline fallback | Show the source and trace before recording a paper example. |
| 13:45–15 min | Discuss limits | Public quotes only in live mode, simulated fills, small authored test set. |

## Live sequence on the configured Windows machine

Follow the [chat setup](../apps/cli-rust/README.md#local-qwen-conversation-on-windows) before class. Start `market chat`, choose a fresh `/chat` name and enter `/live on`. Enable `/ai on` only for an approved, potentially paid Jev demonstration.

1. Type `/help` and `/livetrade 3`. Compare the ticker with the last closed BTCUSDT candle. Press Q on Windows.
2. Ask “Dự đoán BTC 5 phút tiếp theo đi”. Point out the B3 probability, projected price and estimate after costs. Explain why WAIT is possible.
3. Check `/sources` and `/trace`. Rust fetches candles, Python computes the projection and Qwen explains costs. Jev is optional.
4. Preview “Thử long nhé”, then type `/paper long` and `/livetrade 3`. Press Q, run `/pnl`, `/close` and `/pnl`. This manual experiment checks accounting even when the model would wait.

Compare [recorded quotes and replay separately](../README.md#b2-vs-b3). If Binance is unavailable, use a configured B2 replay or the classic example below. Label historical data explicitly.

## Offline fallback

Build once before class with Rust and, on Windows MSVC, the Visual Studio C++ Build Tools.
In PowerShell at the repository root, run the exact binary you rehearsed.

```powershell
cargo build --release --locked --bin market
.\target\release\market.exe classic
```

The default CLI needs no Python, network, web server or credentials. Leave
`MARKET_OS_ROOT` unset for bundled evidence. Set `MARKET_OS_NO_MOTION=1` for a still portrait.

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

## Rehearse the offline build

    cargo test -p market-os --locked
    python scripts/smoke_market_cli.py (Resolve-Path target/release/market.exe).Path
    .\target\release\market.exe eval
    .\target\release\market.exe eval --holdout

Use this sequence in the prompt.

    53,49% có ý nghĩa gì?
    /sources
    /trace
    /paper long
    Lệnh gần nhất là gì?
    Giá BTC hôm nay?
    /quit

Use `market eval` for 12 development questions (offline Top-1 and Top-3 9/9, rejection 3/3, answerability 12/12). Use `market eval --holdout` for 40 separate cases. Add `--rag` for local MiniRAG, or `--jev` for paid topic routing plus local MiniRAG. Use `--json` for per-case timing, actual paths, token counts and fallbacks. The [current experiment](CS311-AI-ENGINEERING-REPORT.md) separates the three modes. Keep the live demonstration offline unless rehearsed on the presentation machine.

The historical fallback is [the offline transcript](evidence/cs311-offline-demo-transcript-2026-12-17.txt).
Its release binary hash and check results are in [the demo manifest](evidence/cs311-offline-demo-manifest-2026-12-17.json).
That older build counted three unsupported questions in its retrieval denominator. Use 9/9 for development Top-1 and 21/28 for offline holdout Top-1.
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
six-topic graph. Answers use prepared Vietnamese text for returned source
IDs. If Jev times out, the CLI uses local phrases to choose topics for
MiniRAG. If MiniRAG fails, the CLI falls back to phrase matches. Check
`/trace` to see which path ran. These calls never assess BTC
packets or trigger a paper event. The separate BTC assessment gates remain.

## What the demo establishes

| Concept | Implementation and limits |
| --- | --- |
| LLM | Optional hosted Jev selects the question topic. Rust presents the answer. |
| RAG | Optional MiniRAG over six B2–B5 summaries. The offline fallback ranks Vietnamese phrases. `market eval` reports retrieval and abstention metrics. |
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

### Reading the forecast

After the divider, blue and orange bodies connect successive B3 estimates (up and down). Wicks show training residual quartiles. Each horizon uses the same closed history. The [rolling evaluation](../README.md#b2-vs-b3) scores five-minute forecasts separately from the afternoon paper session.
