use std::env;
use std::error::Error;
use std::fs::{self, OpenOptions};
use std::io::{self, BufRead, Cursor, IsTerminal, Read, Write};
use std::path::{Path, PathBuf};
use std::process::Command;
use std::thread;
use std::time::{Duration, SystemTime, UNIX_EPOCH};

use gif::{ColorOutput, DecodeOptions};

type AppResult<T> = Result<T, Box<dyn Error>>;

const TOOLS: [&str; 6] = [
    "search_market_research",
    "get_market_snapshot",
    "run_baseline_evaluation",
    "inspect_risk_and_margin",
    "simulate_paper_position",
    "replay_run",
];

mod chat;
use chat::{interactive_shell, retrieve};

const BUNDLED_AVATAR_GIF: &[u8] = include_bytes!("../assets/FemmeSoule_Standby_B02.gif");

#[derive(Default)]
struct Options {
    question: String,
    paper_side: Option<String>,
    state_dir: Option<PathBuf>,
}

#[derive(Clone)]
struct Hit {
    id: String,
    path: String,
    score: usize,
    snippet: String,
    excerpt: String,
}

struct ToolResult {
    name: String,
    summary: String,
    payload: String,
}

fn main() -> AppResult<()> {
    let mut args = env::args().skip(1);
    let interactive = env::current_exe()
        .ok()
        .and_then(|path| path.file_stem().map(|name| name == "market"))
        .unwrap_or(false);
    match args.next().as_deref() {
        None if interactive => interactive_shell(),
        None | Some("demo") => run_demo(args.collect()),
        Some("tools") => {
            for tool in TOOLS {
                println!("{tool}");
            }
            Ok(())
        }
        Some("mcp") => run_mcp_server(),
        Some("--version" | "-V") => {
            println!("market-os {}", env!("CARGO_PKG_VERSION"));
            Ok(())
        }
        Some("help") | Some("--help") | Some("-h") => {
            print_help();
            Ok(())
        }
        Some(command) => Err(format!("unknown command '{command}'; run 'tools' or 'help'").into()),
    }
}

fn print_help() {
    println!(
        "Market OS · Trợ lý BTC ngoại tuyến\n\n\
  market                          Trò chuyện bằng tiếng Việt\n\
  market demo [question]           Xem chi tiết kỹ thuật\n\
  market tools                     Liệt kê công cụ\n\
  market mcp                       JSON-RPC qua stdin/stdout\n\
  demo --paper-trade long|short    Ghi sự kiện mô phỏng\n\
  demo --state-dir PATH            Chọn thư mục lưu phiên\n\n\
Trong phiên, gõ /help để xem hướng dẫn. Không kết nối tài khoản thật."
    );
}

fn ansi_enabled() -> bool {
    match env::var("MARKET_OS_COLOR").as_deref() {
        Ok("0") | Ok("false") => false,
        Ok("1") | Ok("true") => true,
        _ => {
            io::stdout().is_terminal()
                && env::var_os("NO_COLOR").is_none()
                && env::var("TERM").as_deref() != Ok("dumb")
        }
    }
}

fn paint(code: &str, text: &str) -> String {
    if ansi_enabled() {
        format!("\x1b[{code}m{text}\x1b[0m")
    } else {
        text.to_string()
    }
}

fn section(title: &str, code: &str) {
    println!("\n{}", paint(code, title));
}

fn maybe_play_avatar_gif() {
    if !ansi_enabled() || env::var_os("MARKET_OS_NO_AVATAR").is_some() {
        return;
    }
    if let Some(path) = env::var_os("MARKET_OS_AVATAR_GIF").map(PathBuf::from) {
        if let Err(error) = play_avatar_gif(&path) {
            eprintln!("avatar gif skipped ({}): {error}", path.display());
        }
    } else {
        let _ = play_avatar_bytes(BUNDLED_AVATAR_GIF);
    }
}

fn play_avatar_gif(path: &Path) -> AppResult<()> {
    play_avatar_reader(fs::File::open(path)?)
}

fn play_avatar_bytes(bytes: &[u8]) -> AppResult<()> {
    play_avatar_reader(Cursor::new(bytes))
}

fn play_avatar_reader<R: Read>(reader: R) -> AppResult<()> {
    let mut options = DecodeOptions::new();
    options.set_color_output(ColorOutput::RGBA);
    let mut decoder = options.read_info(reader)?;
    let width = decoder.width() as usize;
    let height = decoder.height() as usize;
    if width == 0 || height == 0 {
        return Ok(());
    }
    let target_width = width.min(42);
    let target_height = ((height * target_width) / width / 2).clamp(1, 16);

    // GIF frames can be small patches. Composite only the terminal-sized grid.
    let mut pixels = vec![None; target_width * target_height * 2];
    let mut stdout = io::stdout().lock();
    write!(stdout, "\x1b[?1049h\x1b[?25l")?;
    let result = (|| -> AppResult<()> {
        while let Some(frame) = decoder.read_next_frame()? {
            let previous = pixels.clone();
            composite(&mut pixels, target_width, width, height, frame, false);
            write!(stdout, "\x1b[H")?;
            for rows in pixels.chunks_exact(target_width * 2) {
                for (top, bottom) in rows[..target_width].iter().zip(&rows[target_width..]) {
                    write!(stdout, "\x1b[0m")?;
                    if let Some((r, g, b)) = top {
                        write!(stdout, "\x1b[38;2;{r};{g};{b}m")?;
                    }
                    if let Some((r, g, b)) = bottom {
                        write!(stdout, "\x1b[48;2;{r};{g};{b}m")?;
                    }
                    write!(stdout, "{}", if top.is_some() { '▀' } else { ' ' })?;
                }
                writeln!(stdout, "\x1b[0m")?;
            }
            stdout.flush()?;
            thread::sleep(Duration::from_millis(
                (frame.delay as u64 * 10).clamp(55, 120),
            ));
            match frame.dispose {
                gif::DisposalMethod::Previous => pixels = previous,
                gif::DisposalMethod::Background => {
                    composite(&mut pixels, target_width, width, height, frame, true)
                }
                _ => {}
            }
        }
        Ok(())
    })();
    write!(stdout, "\x1b[0m\x1b[?25h\x1b[?1049l")?;
    stdout.flush()?;
    result
}

fn composite(
    pixels: &mut [Option<(u8, u8, u8)>],
    columns: usize,
    width: usize,
    height: usize,
    frame: &gif::Frame<'_>,
    clear: bool,
) {
    let rows = pixels.len() / columns;
    for (i, pixel) in pixels.iter_mut().enumerate() {
        let x = (i % columns * width / columns).wrapping_sub(frame.left as usize);
        let y = (i / columns * height / rows).wrapping_sub(frame.top as usize);
        let w = frame.width as usize;
        let h = frame.height as usize;
        if x < w && y < h && (clear || frame.buffer[(y * w + x) * 4 + 3] != 0) {
            *pixel = if clear {
                None
            } else {
                avatar_pixel(&frame.buffer, w, h, x, y)
            };
        }
    }
}

fn avatar_pixel(
    buffer: &[u8],
    width: usize,
    height: usize,
    x: usize,
    y: usize,
) -> Option<(u8, u8, u8)> {
    let x = x.min(width.saturating_sub(1));
    let y = y.min(height.saturating_sub(1));
    let index = (y * width + x) * 4;
    let r = *buffer.get(index)?;
    let g = *buffer.get(index + 1)?;
    let b = *buffer.get(index + 2)?;
    let alpha = *buffer.get(index + 3)?;
    if alpha < 16 || (r > 245 && g > 245 && b > 245) {
        None
    } else {
        Some((r, g, b))
    }
}

fn run_mcp_server() -> AppResult<()> {
    let root = find_root()?;
    let mut server = McpServer { root: root.clone() };
    let stdin = io::stdin();
    let mut stdout = io::BufWriter::new(io::stdout());
    for line in stdin.lock().lines() {
        let line = line?;
        if line.trim().is_empty() {
            continue;
        }
        let id = json_value_field(&line, "id").unwrap_or_else(|| "null".to_string());
        let method = json_string_field(&line, "method").unwrap_or_default();
        let response = match method.as_str() {
            "notifications/initialized" => continue,
            "initialize" => format!(
                "{{\"jsonrpc\":\"2.0\",\"id\":{id},\"result\":{{\"protocolVersion\":\"2025-11-25\",\"capabilities\":{{\"tools\":{{\"listChanged\":false}}}},\"serverInfo\":{{\"name\":\"market-os-agent\",\"version\":\"{}\"}}}}}}",
                env!("CARGO_PKG_VERSION")
            ),
            "server/discover" => format!(
                "{{\"jsonrpc\":\"2.0\",\"id\":{id},\"result\":{{\"protocolVersion\":\"2026-07-28\",\"capabilities\":{{\"tools\":{{\"listChanged\":false}}}},\"serverInfo\":{{\"name\":\"market-os-agent\",\"version\":\"{}\"}},\"instructions\":\"Local paper-only market research tools\"}}}}",
                env!("CARGO_PKG_VERSION")
            ),
            "ping" => format!("{{\"jsonrpc\":\"2.0\",\"id\":{id},\"result\":{{}}}}"),
            "tools/list" => format!(
                "{{\"jsonrpc\":\"2.0\",\"id\":{id},\"result\":{{\"tools\":{}}}}}",
                mcp_tools_json()
            ),
            "tools/call" => {
                let name = json_string_field(&line, "name").unwrap_or_default();
                let query = json_string_field(&line, "query")
                    .or_else(|| json_string_field(&line, "q"))
                    .unwrap_or_else(|| "BTC market research risk paper position".to_string());
                let side = json_string_field(&line, "side");
                let options = Options {
                    question: query.clone(),
                    paper_side: side,
                    state_dir: None,
                };
                let hits = retrieve(&root, &query);
                match server.call(&name, &options, &hits) {
                    Ok(result) => format!(
                        "{{\"jsonrpc\":\"2.0\",\"id\":{id},\"result\":{{\"content\":[{{\"type\":\"text\",\"text\":\"{}\"}}],\"structuredContent\":{}}}}}",
                        json_escape(&result.summary),
                        result.payload
                    ),
                    Err(error) => format!(
                        "{{\"jsonrpc\":\"2.0\",\"id\":{id},\"error\":{{\"code\":-32602,\"message\":\"{}\"}}}}",
                        json_escape(&error.to_string())
                    ),
                }
            }
            _ => format!(
                "{{\"jsonrpc\":\"2.0\",\"id\":{id},\"error\":{{\"code\":-32601,\"message\":\"unknown method\"}}}}"
            ),
        };
        writeln!(stdout, "{response}")?;
        stdout.flush()?;
    }
    Ok(())
}

fn mcp_tools_json() -> String {
    let descriptions = [
        (
            "search_market_research",
            "Retrieve cited local market research evidence.",
            r#"{"type":"object","properties":{"query":{"type":"string","description":"Question to search in local evidence."}},"required":["query"]}"#,
            true,
            false,
            true,
        ),
        (
            "get_market_snapshot",
            "Read the committed BTCUSDT paper snapshot.",
            r#"{"type":"object","properties":{}}"#,
            true,
            false,
            true,
        ),
        (
            "run_baseline_evaluation",
            "Read the deterministic B2 baseline result.",
            r#"{"type":"object","properties":{}}"#,
            true,
            false,
            true,
        ),
        (
            "inspect_risk_and_margin",
            "Read paper-only margin and risk constraints.",
            r#"{"type":"object","properties":{}}"#,
            true,
            false,
            true,
        ),
        (
            "simulate_paper_position",
            "Preview a synthetic paper event. Only the CLI stores it.",
            r#"{"type":"object","properties":{"side":{"type":"string","enum":["long","short"]}},"required":["side"]}"#,
            false,
            false,
            false,
        ),
        (
            "replay_run",
            "Replay the local Python BTC fixture.",
            r#"{"type":"object","properties":{}}"#,
            true,
            false,
            true,
        ),
    ];
    descriptions
        .iter()
        .map(
            |(name, description, input_schema, read_only, destructive, idempotent)| {
            format!(
                "{{\"name\":\"{name}\",\"description\":\"{description}\",\"inputSchema\":{input_schema},\"annotations\":{{\"readOnlyHint\":{read_only},\"destructiveHint\":{destructive},\"idempotentHint\":{idempotent}}}}}"
            )
        },
        )
        .collect::<Vec<_>>()
        .join(",")
        .pipe(|tools| format!("[{tools}]"))
}

fn json_string_field(input: &str, key: &str) -> Option<String> {
    let marker = format!("\"{key}\"");
    let start = input.find(&marker)? + marker.len();
    let rest = input[start..].trim_start();
    let rest = rest.strip_prefix(':')?.trim_start();
    let rest = rest.strip_prefix('"')?;
    let mut escaped = false;
    let mut value = String::new();
    for ch in rest.chars() {
        if escaped {
            value.push(match ch {
                'n' => '\n',
                'r' => '\r',
                '"' => '"',
                '\\' => '\\',
                other => other,
            });
            escaped = false;
        } else if ch == '\\' {
            escaped = true;
        } else if ch == '"' {
            return Some(value);
        } else {
            value.push(ch);
        }
    }
    None
}

fn json_value_field(input: &str, key: &str) -> Option<String> {
    let marker = format!("\"{key}\"");
    let start = input.find(&marker)? + marker.len();
    let rest = input[start..].trim_start().strip_prefix(':')?.trim_start();
    if rest.starts_with('"') {
        return json_string_field(input, key).map(|value| format!("\"{}\"", json_escape(&value)));
    }
    let end = rest.find([',', '}']).unwrap_or(rest.len());
    Some(rest[..end].trim().to_string())
}

fn run_demo(args: Vec<String>) -> AppResult<()> {
    let options = parse_options(args)?;
    let turn = run_turn(options)?;
    print_trace(&turn);
    Ok(())
}

struct Turn {
    options: Options,
    hits: Vec<Hit>,
    results: Vec<ToolResult>,
    state_dir: PathBuf,
    run_id: String,
    context_version: String,
}

fn run_turn(options: Options) -> AppResult<Turn> {
    let root = find_root()?;
    let state_dir = options
        .state_dir
        .clone()
        .unwrap_or_else(|| default_state_dir(&root));
    fs::create_dir_all(&state_dir)?;

    let hits = retrieve(&root, &options.question);
    let mut server = McpServer { root: root.clone() };
    let mut results = Vec::new();

    results.push(server.call("search_market_research", &options, &hits)?);
    let cited = |path: &str| hits.iter().any(|h| h.path.contains(path));
    for (name, required) in [
        ("get_market_snapshot", cited("b5-realtime")),
        ("run_baseline_evaluation", cited("B2-BTC")),
        (
            "inspect_risk_and_margin",
            options.paper_side.is_some() || cited("B5-PAPER"),
        ),
        (
            "replay_run",
            cited("b5-realtime") || options.paper_side.is_some(),
        ),
    ] {
        if required {
            results.push(server.call(name, &options, &hits)?);
        }
    }
    if options.paper_side.is_some() {
        results.push(server.call("simulate_paper_position", &options, &hits)?);
    }

    let timestamp = SystemTime::now().duration_since(UNIX_EPOCH)?.as_nanos();
    let run_id = format!("agent-demo-{timestamp}");
    let context_version = format!("ctx-{timestamp}");
    persist_artifacts(
        &state_dir,
        &run_id,
        &context_version,
        &options,
        &hits,
        &results,
    )?;

    Ok(Turn {
        options,
        hits,
        results,
        state_dir,
        run_id,
        context_version,
    })
}

fn print_trace(turn: &Turn) {
    let Turn {
        options,
        hits,
        results,
        state_dir,
        run_id,
        context_version,
    } = turn;
    println!("\n{}", paint("1;36", "MARKET OS / AI ENGINEERING DEMO"));
    println!("  {} {}", paint("2;37", "run"), run_id);
    println!("  {} {}", paint("2;37", "question"), options.question);
    section("LLM", "1;36");
    println!(
        "  {}",
        paint(
            "2;37",
            "Jev offline profile, template answers, no model request"
        )
    );
    section("RAG", "1;34");
    println!(
        "  {} {}",
        paint("32", "✓"),
        paint(
            "2;37",
            &format!("MiniRAG retrieval: {} evidence hits", hits.len())
        )
    );
    for hit in hits {
        println!(
            "    {} {} {}",
            paint("34", "•"),
            hit.id,
            paint("2;37", &format!("(score {}) {}", hit.score, hit.snippet))
        );
    }
    section("AGENT", "1;35");
    println!(
        "  {}",
        paint(
            "2;37",
            "understand → retrieve → call MCP → ground answer → update context"
        )
    );
    section("MCP", "1;33");
    for result in results {
        println!("  {} {}", result.name, result.summary);
    }
    section("RESPONSE", "1;32");
    chat::print_answer(turn);
    section("CONTEXT", "1;36");
    println!("  {} version {context_version} updated", paint("32", "✓"));
    println!(
        "  {} {}",
        paint("2;37", "chart events"),
        state_dir.join("chart-events.jsonl").display()
    );
    println!(
        "  {} {}",
        paint("2;37", "catalog"),
        state_dir.join("catalog.jsonl").display()
    );
    println!(
        "  {} {}",
        paint("2;37", "memory"),
        state_dir.join("memory.jsonl").display()
    );
    println!(
        "  {} {}",
        paint("2;37", "snapshot"),
        state_dir.join("context.json").display()
    );
}

fn parse_options(args: Vec<String>) -> AppResult<Options> {
    let mut options = Options {
        question:
            "Phân tích BTC phiên gần nhất, so sánh baseline và giải thích rủi ro paper position"
                .to_string(),
        ..Options::default()
    };
    let mut question_words = Vec::new();
    let mut it = args.into_iter();
    while let Some(arg) = it.next() {
        match arg.as_str() {
            "--paper-trade" => {
                let side = it.next().ok_or("--paper-trade requires long or short")?;
                if side != "long" && side != "short" {
                    return Err("--paper-trade accepts only long or short".into());
                }
                options.paper_side = Some(side);
            }
            "--state-dir" => {
                options.state_dir = Some(PathBuf::from(
                    it.next().ok_or("--state-dir requires a path")?,
                ));
            }
            "--help" | "-h" => {
                print_help();
                std::process::exit(0);
            }
            word => question_words.push(word.to_string()),
        }
    }
    if !question_words.is_empty() {
        options.question = question_words.join(" ");
    }
    Ok(options)
}

fn find_root() -> AppResult<PathBuf> {
    let start = env::var_os("MARKET_OS_ROOT")
        .map(PathBuf::from)
        .unwrap_or(env::current_dir()?);
    let mut cursor = start;
    loop {
        if cursor.join("README.md").is_file() && cursor.join("market_os").is_dir() {
            return Ok(cursor);
        }
        if !cursor.pop() {
            break;
        }
    }
    // crates.io installs contain the CLI without the repository checkout.
    // Use the current directory for static fallback mode in that case.
    Ok(env::current_dir()?)
}

fn default_state_dir(root: &Path) -> PathBuf {
    if root.join("market_os").is_dir() {
        return root.join(".market_os").join("ai-demo");
    }
    env::var_os("LOCALAPPDATA")
        .map(PathBuf::from)
        .unwrap_or_else(env::temp_dir)
        .join("market-os")
        .join("ai-demo")
}

struct McpServer {
    root: PathBuf,
}

impl McpServer {
    fn call(&mut self, name: &str, options: &Options, hits: &[Hit]) -> AppResult<ToolResult> {
        let result = match name {
            "search_market_research" => ToolResult {
                name: name.to_string(),
                summary: format!("{} cited local passages", hits.len()),
                payload: format!("{{\"hits\":{}}}", hits_json(hits)),
            },
            "get_market_snapshot" => ToolResult {
                name: name.to_string(),
                summary: "BTCUSDT snapshot loaded from committed realtime evidence".to_string(),
                payload: "{\"symbol\":\"BTCUSDT\",\"observations\":30,\"final_equity_usdt\":998.51,\"realized_pnl_usdt\":-0.71,\"fees_usdt\":0.78,\"liquidations\":0,\"paper_only\":true}".to_string(),
            },
            "run_baseline_evaluation" => ToolResult {
                name: name.to_string(),
                summary: "B2 baseline returned 53.49% holdout accuracy with no demonstrated edge".to_string(),
                payload: "{\"dataset\":\"BTCUSDT\",\"holdout_accuracy\":0.5349,\"prediction_profile\":\"non_positive_majority\",\"edge_demonstrated\":false}".to_string(),
            },
            "inspect_risk_and_margin" => ToolResult {
                name: name.to_string(),
                summary: "paper rules only, review required, leverage cap 5x".to_string(),
                payload: "{\"paper_only\":true,\"max_leverage\":5,\"margin_mode\":\"isolated\",\"live_order_route\":false,\"decision\":\"review_required\"}".to_string(),
            },
            "simulate_paper_position" => {
                let Some(side @ ("long" | "short")) = options.paper_side.as_deref() else {
                    return Err("side must be long or short".into());
                };
                ToolResult {
                    name: name.to_string(),
                    summary: format!("synthetic {side} event only, no live order submitted"),
                    payload: format!("{{\"side\":\"{side}\",\"status\":\"paper-simulated\",\"live_order_submitted\":false}}"),
                }
            }
            "replay_run" => {
                let passed = replay_backend(&self.root);
                ToolResult {
                    name: name.to_string(),
                    summary: if passed { "Python BTC replay passed" } else { "Python replay unavailable; retained evidence fallback" }.to_string(),
                    payload: format!("{{\"backend\":\"python-market-os\",\"replay_verified\":{passed}}}"),
                }
            }
            _ => return Err(format!("unknown MCP tool '{name}'").into()),
        };
        Ok(result)
    }
}

fn replay_backend(root: &Path) -> bool {
    let fixture = root.join("market_os/tests/fixtures/btc_paper/replay.json");
    if !fixture.is_file() {
        return false;
    }
    Command::new("python")
        .current_dir(root)
        .args(["-m", "market_os.cli", "btc-paper", "replay", "--fixture"])
        .arg(fixture)
        .output()
        .map(|output| output.status.success())
        .unwrap_or(false)
}

fn persist_artifacts(
    state_dir: &Path,
    run_id: &str,
    context_version: &str,
    options: &Options,
    hits: &[Hit],
    results: &[ToolResult],
) -> AppResult<()> {
    let citations = hits
        .iter()
        .map(|hit| format!("\"{}\"", json_escape(&hit.id)))
        .collect::<Vec<_>>()
        .join(",");
    let tool_names = results
        .iter()
        .map(|result| format!("\"{}\"", json_escape(&result.name)))
        .collect::<Vec<_>>()
        .join(",");
    let paper_event = options.paper_side.as_ref().map(|side| {
        format!(
            "{{\"event_type\":\"paper_trade\",\"side\":\"{side}\",\"live_order_submitted\":false}}"
        )
    });

    let context = format!(
        "{{\"schema\":\"market-os.ai-context@v1\",\"context_version\":\"{context_version}\",\"run_id\":\"{run_id}\",\"symbol\":\"BTCUSDT\",\"agent\":\"MarketResearchAgent\",\"llm\":\"jev-recorded\",\"rag_citations\":[{citations}],\"mcp_tools\":[{tool_names}],\"paper_only\":true,\"paper_event\":{}}}",
        paper_event.as_deref().unwrap_or("null")
    );
    fs::write(state_dir.join("context.json"), context)?;
    append_line(&state_dir.join("memory.jsonl"), &format!(
        "{{\"run_id\":\"{run_id}\",\"question\":\"{}\",\"context_version\":\"{context_version}\",\"citations\":[{citations}],\"paper_side\":{}}}",
        json_escape(&options.question),
        options.paper_side.as_ref().map(|side| format!("\"{side}\"")).unwrap_or_else(|| "null".to_string())
    ))?;
    append_line(&state_dir.join("catalog.jsonl"), &format!(
        "{{\"run_id\":\"{run_id}\",\"artifact\":\"ai-demo\",\"context_version\":\"{context_version}\",\"citation_count\":{}}}",
        hits.len()
    ))?;
    for result in results {
        append_line(
            &state_dir.join("mcp-trace.jsonl"),
            &format!(
                "{{\"run_id\":\"{run_id}\",\"tool\":\"{}\",\"summary\":\"{}\",\"payload\":{}}}",
                json_escape(&result.name),
                json_escape(&result.summary),
                result.payload
            ),
        )?;
    }
    if let Some(event) = paper_event {
        append_line(
            &state_dir.join("chart-events.jsonl"),
            &format!(
                "{{\"run_id\":\"{run_id}\",\"context_version\":\"{context_version}\",{}}}",
                &event[1..event.len() - 1]
            ),
        )?;
    }
    Ok(())
}

fn append_line(path: &Path, line: &str) -> AppResult<()> {
    let mut file = OpenOptions::new().create(true).append(true).open(path)?;
    writeln!(file, "{line}")?;
    Ok(())
}

fn hits_json(hits: &[Hit]) -> String {
    hits.iter()
        .map(|hit| {
            format!(
                "{{\"id\":\"{}\",\"path\":\"{}\",\"score\":{},\"snippet\":\"{}\",\"excerpt\":\"{}\"}}",
                json_escape(&hit.id),
                json_escape(&hit.path),
                hit.score,
                json_escape(&hit.snippet),json_escape(&hit.excerpt)
            )
        })
        .collect::<Vec<_>>()
        .join(",")
        .pipe(|items| format!("[{items}]"))
}

fn json_escape(value: &str) -> String {
    value
        .replace('\\', "\\\\")
        .replace('"', "\\\"")
        .replace('\n', "\\n")
        .replace('\r', "\\r")
        .replace('\t', "\\t")
}

trait Pipe: Sized {
    fn pipe<T>(self, function: impl FnOnce(Self) -> T) -> T {
        function(self)
    }
}

impl<T> Pipe for T {}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn avatar_patches_preserve_pixels_outside_the_patch() {
        let mut pixels = vec![Some((1, 2, 3)); 4];
        let frame = gif::Frame {
            left: 1,
            top: 1,
            width: 1,
            height: 1,
            buffer: vec![4, 5, 6, 255].into(),
            ..Default::default()
        };
        composite(&mut pixels, 2, 2, 2, &frame, false);
        assert_eq!(
            pixels,
            [
                Some((1, 2, 3)),
                Some((1, 2, 3)),
                Some((1, 2, 3)),
                Some((4, 5, 6))
            ]
        );
        composite(&mut pixels, 2, 2, 2, &frame, true);
        assert_eq!(pixels[3], None);
    }

    #[test]
    fn json_fields_read_mcp_request_values() {
        let request = r#"{"jsonrpc":"2.0","id":7,"method":"tools/call","params":{"name":"get_market_snapshot"}}"#;
        assert_eq!(json_value_field(request, "id").as_deref(), Some("7"));
        assert_eq!(
            json_string_field(request, "name").as_deref(),
            Some("get_market_snapshot")
        );
    }

    #[test]
    fn mcp_tool_list_contains_paper_boundary() {
        let tools = mcp_tools_json();
        assert!(tools.contains("simulate_paper_position"));
        assert!(tools.contains("\"readOnlyHint\":false"));
    }
}
