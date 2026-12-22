# Market CLI

[Classic](#run) · [MiniRAG and Jev](#femme-jev-and-minirag-014) · [Qwen chat](#local-qwen-conversation-on-windows) · [Binance paper mode](#on-demand-binance-spot-and-paper-positions)

The Rust CLI bundles an offline research assistant and an MCP server. A configured Windows installation adds local Qwen chat, historical replay and on-demand BTCUSDT quotes. All trading examples are simulated.

## Run

Install Rust with Rustup first. On Windows, use the official installer at
<https://rust-lang.org/tools/install/>, then open a new terminal. The MSVC target also needs Visual Studio Build Tools with the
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

The classic prompt runs without Python or credentials. To opt into the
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

## Local Qwen conversation on Windows

A configured installation opens Qwen with `market` or `market chat`. Use
`market classic` for the original CS311 prompt. Unconfigured installations
keep the classic default. Keep the standalone presentation executable separate.

The local Python 3.12 chat client starts the packaged Rust MCP server over
stdio and a loopback-only llama.cpp server with a new session key. Run
`market setup <absolute-minirag-python>` for the local MiniRAG environment.
Set up a trusted runtime in `%LOCALAPPDATA%\market-os\conversation\config.json`
with two absolute paths, `python` (python.exe) and `runtime` (containing
`engine/llama-server.exe` and `models/Qwen3-4B-Q4_K_M.gguf`). The package
does not ship weights, Python, candle archives or a TypeSafe key.

For example, adapt these absolute paths to your own installation. Keep
this configuration outside the repository. Only point `backend` at code
you trust. Start with `market chat`, then select a data mode below.

```json
{
  "python": "C:/Market/venv/Scripts/python.exe",
  "runtime": "C:/Market/qwen",
  "backend": "C:/Market/Autonomous-Market-OS",
  "live": false
}
```

### Historical replay

Build the replay from a completed chronological B2 training run and a JSON
array of 36–1440 consecutive BTCUSDT minute klines in Binance column order.
Use a separate output outside the checkout. The analysis is computed locally
at preparation time. Rebuild it to change the underlying dataset.

```powershell
python -m scripts.prepare_chat_replay <b2-run-dir> <klines.json> "$env:LOCALAPPDATA\market-os\conversation\replay.json"
```

Use `/at HH:MM` in UTC, then ask “Dự đoán giá BTC”. Each frame withholds the
last five closes. The conditional frequency and median five-minute return
use training samples with the same previous one-minute return sign.
Three chronological blocks describe variability, not a significance test.
SMA and volatility are descriptive. The price estimate is an experimental
baseline with no claim of live predictive performance.

“Thử long” and “thử short” preview five-minute scenarios. `/paper long`
or `/paper short` records a scenario in this chat only. Each uses 100 USDT
notional, 10 bp fee and 1 bp adverse slippage per fill. No order, funding,
liquidation or exchange account is involved.

`/ai on` opts into paid Jev topic routing for research queries. Normal
research sends the current question, while replay and paper send a standard
intent query. No chat history or candles go to Jev. Its confidence concerns
topic selection only. `/ai off` returns to local MiniRAG. `/rag off` uses
keywords. Inspect `/trace` and `/sources`. Local model text can be wrong.

`/chat name` opens an isolated conversation, `/chats` lists them and
`/history` prints recent turns. Each chat retains up to 100 turns in a
plain JSON file under the conversation directory in `chats`. The model
uses up to five recent turns for ordinary replies. Replay explanations omit
older prompts to avoid revealing future prices. `/clear` only clears the
screen. `/forget` empties the selected chat. Avoid entering credentials.

### On-demand Binance Spot and paper positions

From the trusted checkout named by `backend`, use the Python environment configured for chat. Build the Rust CLI from the same revision. The optional B3 extra installs NumPy. The download contacts Binance public endpoints and saves 160,000 one-minute BTCUSDT bars to `lab/bars.csv`. It refuses to overwrite an existing file.

```powershell
python -m pip install -e ".[b3]"
python -m lab.download
cargo run --locked --release --bin market -- chat
```

The chat uses isolated Python (`-I`). Install dependencies in that environment, not the per-user site. For a separate setup, set `MARKET_B3_HOME` to an absolute state directory containing `conversation/config.json` and the MiniRAG runtime pointer. Otherwise the existing per-user directory is used. Keep data and credentials out of Git.

Enter `/live on` to enable public data, or set the JSON boolean `live` to true. `/live off` or a valid `/at HH:MM` switches to B2 replay. Use `/help` for controls.

- `/price` reads the latest BTCUSDT quote. `/chart 3` displays closed one-minute candles. `/livetrade 3` also marks any open paper position. The number is the delay between requests in seconds (1–300). Press Q or Esc in Windows Terminal. Redirected output prints one frame.
- `/forecast 5` accepts a whole number of minutes from 1 to 1440. B3 fits each horizon separately on the frozen training period. The estimated probability is a clipped linear prediction. The band adds training residual quartiles to the projected return. Coverage on new data is uncertain.
- `WAIT` means the projected return in the selected direction does not cover costs. Forecasts never modify the ledger. `/sources` and `/trace` reveal the actual tool path. Jev can be enabled with `/ai on` and a key. A hosted call can incur charges.
- `/paper long` or `/paper short` opens one simulated 100 USDT position per chat. `/pnl` marks it to a new ticker and `/close` realizes the result. Both legs assume 10 bps fees and 1 bp adverse slippage. No leverage, funding or automatic exit. Use one writer per chat. The separate paper ledger survives `/forget`.

The Rust tool `btc_candles` uses system curl for public HTTPS GET requests. It accepts only a candle count and returns the ticker, receive time and closed OHLCV rows in chronological order. Try it without Qwen from PowerShell.

```powershell
'{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"btc_candles","arguments":{"limit":3}}}' | market mcp
```

### Reproducing the comparison

Run `python -m pytest -q lab` from the project root with pytest and the B3 extra. The tests synthesize candles and quotes locally. The benchmark itself uses a private observation log. With the original `lab/session.json` and public bars available, `python -m lab.backtest` writes `lab/comparison.csv` and `lab/summary.csv`. Exact LIVE results require the recorded ticker prices.

The session contains 42 consecutive five-minute rows beginning 2026-12-21 13:30 UTC+7. Each row records offset-aware start and target times, mode, anchor and target closes, entry and exit prices, B2 up_pct and three price quartiles. LIVE rows include quote, forecast and exit timestamps. REPLAY rows use the candle closes. The filter compares the B2 median or B3 expected price with entry after costs. The two training histories differ and consecutive training windows overlap.

### Reading the forecast

After the divider, blue and orange bodies connect successive B3 estimates (up and down). Wicks show training residual quartiles. Each horizon uses the same closed history. The [rolling evaluation](../../README.md#b2-vs-b3) scores five-minute forecasts separately from the afternoon paper session.
