use std::env;
use std::error::Error;
use std::fs::{self, OpenOptions};
use std::io::{self, BufRead, Cursor, IsTerminal, Write};
use std::path::{Path, PathBuf};
use std::process::Command;
use std::thread;
use std::time::{Duration, SystemTime, UNIX_EPOCH};

use gif::{ColorOutput, DecodeOptions};

type AppResult<T> = Result<T, Box<dyn Error>>;

mod binance;

const TOOLS: [&str; 7] = [
    "btc_candles",
    "search_market_research",
    "get_market_snapshot",
    "run_baseline_evaluation",
    "inspect_risk_and_margin",
    "simulate_paper_position",
    "replay_run",
];

mod ai;
mod chat;
mod evaluation;
mod ui;
use chat::{interactive_shell, retrieve};

const BUNDLED_AVATAR_GIF: &[u8] = include_bytes!("../assets/FemmeSoule_Standby_C011.gif");

#[derive(Default)]
struct Options {
    question: String,
    paper_side: Option<String>,
    state_dir: Option<PathBuf>,
}

#[derive(Clone)]
struct Hit {
    topic: &'static str,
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

fn conversation(required: bool) -> AppResult<()> {
    let home = default_state_dir(Path::new(""))?.with_file_name("conversation");
    let config = home.join("config.json");
    if !config.is_file() && !required {
        return interactive_shell();
    }
    let settings: serde_json::Value = serde_json::from_str(
        &fs::read_to_string(config).map_err(|_| "Chưa cấu hình Qwen. Dùng market classic.")?,
    )?;
    let python = PathBuf::from(settings["python"].as_str().ok_or("missing python")?);
    if !python.is_absolute() || !python.is_file() {
        return Err("Cần đường dẫn Python tuyệt đối".into());
    }
    // Keep stdin interactive and stay below the Windows command-line limit.
    let stamp = SystemTime::now().duration_since(UNIX_EPOCH)?.as_nanos();
    let script = home.join(format!("chat-{}-{stamp}.py", std::process::id()));
    let mut file = OpenOptions::new()
        .write(true)
        .create_new(true)
        .open(&script)?;
    let written = file.write_all(include_bytes!("conversation.py"));
    drop(file);
    let result = written.and_then(|_| {
        Command::new(python)
            .args(["-I", "-X", "utf8"])
            .arg(&script)
            .arg(env::current_exe()?)
            .arg(home)
            .env_remove("MARKET_OS_ROOT")
            .status()
    });
    fs::remove_file(script)?;
    let status = result?;
    if !status.success() {
        return Err("Qwen chưa sẵn sàng. Dùng market classic.".into());
    }
    Ok(())
}

fn main() -> AppResult<()> {
    let mut args = env::args().skip(1);
    let interactive = env::current_exe()
        .ok()
        .and_then(|path| path.file_stem().map(|name| name == "market"))
        .unwrap_or(false);
    match args.next().as_deref() {
        None if interactive => conversation(false),
        Some("classic") => interactive_shell(),
        Some("chat") => conversation(true),
        None | Some("demo") => run_demo(args.collect()),
        Some("setup") => ai::setup(PathBuf::from(args.next().ok_or("market setup <python>")?)),
        Some("eval") => run_eval(args.collect()),
        Some("tools") => {
            for tool in TOOLS {
                println!("{tool}");
            }
            Ok(())
        }
        Some("mcp") => run_mcp_server(args.next()),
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
        "Market OS · Femme B3 · BTCUSDT · chỉ mô phỏng\n\n\
  market                          Trò chuyện bằng tiếng Việt\n\
  market chat | classic           Qwen hoặc giao diện CS311 cũ\n\
  market demo [question]           Xem chi tiết kỹ thuật\n\
  market setup <python>            Chọn runtime MiniRAG\n\
  market eval [--rag | --jev] [--holdout] [--json]    Đánh giá truy hồi\n\
  market tools                     Liệt kê công cụ\n\
  market mcp                       JSON-RPC qua stdin/stdout\n\
  demo --paper-trade long|short    Ghi sự kiện mô phỏng\n\
  demo --state-dir PATH            Chọn thư mục lưu phiên\n\n\
Trong phiên · /help để xem tất cả lệnh\n\
/livetrade 3   Nến Binance MCP và PnL paper, nhấn Q để trở về\n\
/forecast 5    Dự báo B3 theo phút (1–1440)\n\
/paper long    Mở LONG mô phỏng · /pnl xem lãi lỗ · /close đóng vị thế"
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

fn composite(
    pixels: &mut [Option<(u8, u8, u8)>],
    columns: usize,
    (left, top, width, height): (usize, usize, usize, usize),
    frame: &gif::Frame<'_>,
    clear: bool,
) {
    let rows = pixels.len() / columns;
    let frame_left = frame.left as usize;
    let frame_top = frame.top as usize;
    let frame_width = frame.width as usize;
    let frame_height = frame.height as usize;
    for (i, pixel) in pixels.iter_mut().enumerate() {
        let column = i % columns;
        let row = i / columns;
        let x0 = left + column * width / columns;
        let x1 = left + (column + 1) * width / columns;
        let y0 = top + row * height / rows;
        let y1 = top + (row + 1) * height / rows;
        let overlaps = x0 < frame_left + frame_width
            && x1 > frame_left
            && y0 < frame_top + frame_height
            && y1 > frame_top;
        if !overlaps {
            continue;
        }
        if clear {
            *pixel = None;
            continue;
        }
        let source_x0 = x0.saturating_sub(frame_left).min(frame_width);
        let source_x1 = x1.saturating_sub(frame_left).min(frame_width);
        let source_y0 = y0.saturating_sub(frame_top).min(frame_height);
        let source_y1 = y1.saturating_sub(frame_top).min(frame_height);
        *pixel = sample_avatar(
            &frame.buffer,
            frame_width,
            frame_height,
            source_x0,
            source_y0,
            source_x1.max(source_x0 + 1).min(frame_width),
            source_y1.max(source_y0 + 1).min(frame_height),
        );
    }
}

/// Pick the source pixel nearest the cell centre. Averaging the GIF's ink,
/// hair, and transparent background turns the portrait muddy at terminal size.
fn sample_avatar(
    buffer: &[u8],
    width: usize,
    height: usize,
    x0: usize,
    y0: usize,
    x1: usize,
    y1: usize,
) -> Option<(u8, u8, u8)> {
    if width == 0 || height == 0 || x0 >= x1 || y0 >= y1 {
        return None;
    }
    let center_x = (x0 + x1 - 1) / 2;
    let center_y = (y0 + y1 - 1) / 2;
    let mut best = None;
    let mut best_distance = usize::MAX;
    for y in y0..y1 {
        for x in x0..x1 {
            if let Some(rgb) = avatar_pixel(buffer, width, height, x, y) {
                let distance = x.abs_diff(center_x) + y.abs_diff(center_y);
                if distance < best_distance {
                    best = Some(rgb);
                    best_distance = distance;
                }
            }
        }
    }
    best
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
    let brightest = r.max(g).max(b);
    let darkest = r.min(g).min(b);
    // The bundled art is opaque white, so remove only near-neutral paper.
    // Keep pale pink highlights whose channels are visibly warmer.
    if alpha < 16 || (brightest > 228 && brightest - darkest < 12) {
        None
    } else {
        Some((r, g, b))
    }
}

fn run_mcp_server(mode: Option<String>) -> AppResult<()> {
    let mut assistant = ai::Assistant::default();
    match mode.as_deref() {
        Some("--jev") => assistant.enable(true)?,
        Some("--mini") => assistant.enable(false)?,
        None => (),
        _ => return Err("market mcp [--mini | --jev]".into()),
    }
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
                if name == "btc_candles" {
                    let reply = serde_json::json!({"jsonrpc":"2.0","id":serde_json::from_str::<serde_json::Value>(&id)?,
                        "result":binance::call(&line)});
                    writeln!(stdout,"{reply}")?;
                    stdout.flush()?;
                    continue;
                }
                let query = json_string_field(&line, "query")
                    .or_else(|| json_string_field(&line, "q"))
                    .unwrap_or_else(|| "BTC market research risk paper position".to_string());
                let side = json_string_field(&line, "side");
                let options = Options {
                    question: query.clone(),
                    paper_side: side,
                    state_dir: None,
                };
                if name == "search_market_research" && mode.is_some() {
                    let evidence = assistant.lookup(&root, &options);
                    let hits: serde_json::Value = serde_json::from_str(&hits_json(&evidence.hits))?;
                    let data=serde_json::json!({"hits":hits,"router":evidence.router,
                        "model":evidence.model,"decision":evidence.decision,"retrieval":evidence.retrieval,
                        "fallback":evidence.fallback,"api_attempted":evidence.api_attempted});
                    let reply=serde_json::json!({"jsonrpc":"2.0","id":serde_json::from_str::<serde_json::Value>(&id)?,
                        "result":{"structuredContent":data,"content":[{"type":"text","text":data.to_string()}]}});
                    writeln!(stdout,"{reply}")?;
                    stdout.flush()?;
                    continue;
                }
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
            "btc_candles",
            "Read Binance Spot BTCUSDT ticker and closed one-minute candles [open_ms,open,high,low,close,volume], oldest first. Public data only.",
            r#"{"type":"object","properties":{"limit":{"type":"integer","minimum":1,"maximum":1000,"default":60}},"additionalProperties":false}"#,
            true,
            false,
            true,
        ),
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

fn run_eval(args: Vec<String>) -> AppResult<()> {
    let flag = |s: &str| args.iter().any(|x| x == s);
    let hosted = flag("--jev");
    if (hosted && flag("--rag"))
        || args
            .iter()
            .any(|x| !matches!(x.as_str(), "--json" | "--holdout" | "--rag" | "--jev"))
    {
        return Err("market eval [--rag | --jev] [--holdout] [--json]".into());
    }
    let mut assistant = ai::Assistant::default();
    if hosted || flag("--rag") {
        assistant.enable(hosted)?;
    }
    evaluation::run(assistant, hosted, flag("--holdout"), flag("--json"))
}

fn run_demo(args: Vec<String>) -> AppResult<()> {
    let options = parse_options(args)?;
    let turn = run_turn(options, &mut ai::Assistant::default())?;
    print_demo(&turn);
    Ok(())
}

struct Turn {
    router: &'static str,
    retrieval: &'static str,
    fallback: bool,
    elapsed: Duration,
    model: String,
    source: &'static str,
    decision: String,
    options: Options,
    hits: Vec<Hit>,
    results: Vec<ToolResult>,
    state_dir: PathBuf,
    run_id: String,
    context_version: String,
}

fn run_turn(options: Options, assistant: &mut ai::Assistant) -> AppResult<Turn> {
    let started = std::time::Instant::now();
    let root = find_root()?;
    let state_dir = match &options.state_dir {
        Some(path) => path.clone(),
        None => default_state_dir(&root)?,
    };
    let mut directory = fs::DirBuilder::new();
    #[cfg(unix)]
    {
        use std::os::unix::fs::DirBuilderExt;
        directory.mode(0o700);
    }
    directory.recursive(true).create(&state_dir)?;
    #[cfg(unix)]
    if options.state_dir.is_none() {
        use std::os::unix::fs::PermissionsExt;
        fs::set_permissions(&state_dir, fs::Permissions::from_mode(0o700))?;
    }

    let ai::Evidence {
        hits,
        model,
        source,
        decision,
        router,
        retrieval,
        fallback,
        ..
    } = assistant.lookup(&root, &options);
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

    // Serialize publication. The snapshot rename commits all four logs.
    let lock = OpenOptions::new()
        .create(true)
        .append(true)
        .read(true)
        .open(state_dir.join(".lock"))?;
    lock.lock()?;
    recover_turn(&state_dir)?;
    let snapshot = state_dir.join("context.json");
    let previous = match fs::read_to_string(&snapshot) {
        Ok(data) => json_string_field(&data, "context_version")
            .and_then(|v| v.strip_prefix("ctx-")?.parse::<u128>().ok())
            .unwrap_or(0),
        Err(e) if e.kind() == io::ErrorKind::NotFound => 0,
        Err(e) => return Err(e.into()),
    };
    let timestamp = SystemTime::now()
        .duration_since(UNIX_EPOCH)?
        .as_nanos()
        .max(previous.checked_add(1).ok_or("invalid context version")?);
    let run_id = format!("agent-demo-{timestamp}");
    let context_version = format!("ctx-{timestamp}");
    let mut journal = format!("{run_id}\n");
    for name in LOGS {
        let length = match fs::metadata(state_dir.join(name)) {
            Ok(meta) if meta.is_file() => meta.len(),
            Ok(_) => return Err(format!("invalid session log {name}").into()),
            Err(e) if e.kind() == io::ErrorKind::NotFound => 0,
            Err(e) => return Err(e.into()),
        };
        journal.push_str(&format!("{length}\n"));
    }
    atomic_write(&state_dir, ".pending", &journal)?;
    if let Err(error) = persist_artifacts(
        &state_dir,
        &run_id,
        &context_version,
        &options,
        &hits,
        &results,
        (&model, source),
    ) {
        recover_turn(&state_dir)?;
        return Err(error);
    }
    // A committed journal left here after interruption is safe to remove next time.
    let _ = fs::remove_file(state_dir.join(".pending"));
    drop(lock);
    Ok(Turn {
        router,
        retrieval,
        fallback,
        elapsed: started.elapsed(),
        model,
        source,
        decision,
        options,
        hits,
        results,
        state_dir,
        run_id,
        context_version,
    })
}

fn print_trace(turn: &Turn) {
    // Inspect the last committed turn. Never rerun a tool or publish an event.
    let (intent, response) = match (&turn.options.paper_side, turn.hits.first()) {
        (Some(side), _) => (format!("Paper {side}"), "Local paper event"),
        (None, Some(hit)) => (hit.topic.to_owned(), "Grounded template"),
        (None, None) => ("No supported source".into(), "Abstain"),
    };
    ui::speaker("Execution trace");
    ui::trace_row("01  Intent", &intent);
    ui::trace_row("02  Router", turn.router);
    if turn.model != "offline" {
        ui::trace_row("    Model", &turn.model);
    }
    if !turn.decision.trim().is_empty() {
        ui::trace_row(
            if turn.fallback {
                "    Fallback"
            } else {
                "    Decision"
            },
            turn.decision.trim(),
        );
    }
    ui::trace_row("03  Retrieval", turn.retrieval);
    if turn.hits.is_empty() {
        ui::trace_row("04  Evidence", "None");
    }
    for (i, hit) in turn.hits.iter().enumerate() {
        ui::trace_row(if i == 0 { "04  Evidence" } else { "" }, &hit.id);
    }
    for (i, tool) in turn.results.iter().enumerate() {
        ui::trace_row(if i == 0 { "05  Rust tools" } else { "" }, &tool.name);
        if tool.name == "replay_run" {
            ui::trace_row("", &tool.summary);
        }
    }
    ui::trace_row("06  Response", response);
    ui::trace_row("07  Context", &format!("Saved · {}", turn.context_version));
    println!();
    ui::trace_row(
        "    Latency",
        &format!("{:.2} ms", turn.elapsed.as_secs_f64() * 1000.0),
    );
    ui::trace_row("    Live orders", "Disabled");
}

fn print_demo(turn: &Turn) {
    let Turn {
        model,
        source,
        decision,
        options,
        hits,
        results,
        state_dir,
        run_id,
        context_version,
        ..
    } = turn;
    println!("\n{}", paint("1;36", "MARKET OS / AI ENGINEERING DEMO"));
    println!("  {} {}", paint("2;37", "run"), run_id);
    println!("  {} {}", paint("2;37", "question"), options.question);
    section("LLM", "1;36");
    println!("  {}", paint("2;37", &format!("{model}  {decision}")));
    section("RAG", "1;34");
    println!(
        "  {} {}",
        paint("32", "✓"),
        paint("2;37", &format!("{source} · {} evidence hits", hits.len()))
    );
    for hit in hits {
        println!(
            "    {} {} {}",
            paint("34", "•"),
            hit.id,
            paint("2;37", &hit.snippet)
        );
    }
    section("AGENT", "1;35");
    println!(
        "  {}",
        paint(
            "2;37",
            "Deterministic routing · in-process Rust handlers shared with MCP"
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
    let Some(path) = env::var_os("MARKET_OS_ROOT") else {
        return Ok(PathBuf::new());
    };
    let path = PathBuf::from(path);
    if !path.is_absolute() || !path.join("market_os").is_dir() || !path.join("README.md").is_file()
    {
        return Err("MARKET_OS_ROOT must be an absolute path to a trusted checkout".into());
    }
    Ok(path.canonicalize()?)
}

fn default_state_dir(root: &Path) -> AppResult<PathBuf> {
    if !root.as_os_str().is_empty() {
        return Ok(root.join(".market_os").join("ai-demo"));
    }
    if let Some(home) = env::var_os("MARKET_B3_HOME") {
        let base = PathBuf::from(home);
        if !base.is_absolute() {
            return Err("MARKET_B3_HOME must be absolute".into());
        }
        return Ok(base.join("ai-demo"));
    }
    let base = env::var_os("LOCALAPPDATA")
        .map(PathBuf::from)
        .filter(|p| p.is_absolute())
        .or_else(|| {
            env::var_os("XDG_STATE_HOME")
                .map(PathBuf::from)
                .filter(|p| p.is_absolute())
        })
        .or_else(|| {
            env::var_os("HOME")
                .map(PathBuf::from)
                .filter(|p| p.is_absolute())
                .map(|p| p.join(".local/state"))
        })
        .ok_or("no user state directory available")?;
    Ok(base.join("market-os").join("ai-demo"))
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
    if root.as_os_str().is_empty() || !fixture.is_file() {
        return false;
    }
    let Ok(mut child) = Command::new("python")
        .current_dir(root)
        .env_remove("TYPESAFE_API_KEY")
        .args(["-m", "market_os.cli", "btc-paper", "replay", "--fixture"])
        .arg(fixture)
        .stdin(std::process::Stdio::null())
        .stdout(std::process::Stdio::null())
        .stderr(std::process::Stdio::null())
        .spawn()
    else {
        return false;
    };
    let deadline = std::time::Instant::now() + Duration::from_secs(8);
    loop {
        match child.try_wait() {
            Ok(Some(status)) => return status.success(),
            Ok(None) if std::time::Instant::now() < deadline => {
                thread::sleep(Duration::from_millis(30))
            }
            _ => {
                let _ = child.kill();
                let _ = child.wait();
                return false;
            }
        }
    }
}

const LOGS: [&str; 4] = [
    "memory.jsonl",
    "catalog.jsonl",
    "mcp-trace.jsonl",
    "chart-events.jsonl",
];

fn atomic_write(dir: &Path, name: &str, text: &str) -> io::Result<()> {
    let staging = dir.join(format!("{name}.tmp"));
    fs::write(&staging, text)?;
    fs::rename(staging, dir.join(name))
}

fn recover_turn(dir: &Path) -> AppResult<()> {
    let journal = dir.join(".pending");
    let data = match fs::read_to_string(&journal) {
        Ok(data) => data,
        Err(e) if e.kind() == io::ErrorKind::NotFound => return Ok(()),
        Err(e) => return Err(e.into()),
    };
    let mut lines = data.lines();
    let run_id = lines.next().ok_or("missing pending run")?;
    let committed = match fs::read_to_string(dir.join("context.json")) {
        Ok(text) => json_string_field(&text, "run_id").as_deref() == Some(run_id),
        Err(e) if e.kind() == io::ErrorKind::NotFound => false,
        Err(e) => return Err(e.into()),
    };
    if !committed {
        for name in LOGS {
            let length = lines
                .next()
                .ok_or("missing pending length")?
                .parse::<u64>()?;
            let path = dir.join(name);
            if !path.exists() && length == 0 {
                continue;
            }
            let file = OpenOptions::new().write(true).open(path)?;
            if file.metadata()?.len() < length {
                return Err("truncated session log".into());
            }
            file.set_len(length)?;
        }
    }
    fs::remove_file(journal)?;
    Ok(())
}

fn persist_artifacts(
    state_dir: &Path,
    run_id: &str,
    context_version: &str,
    options: &Options,
    hits: &[Hit],
    results: &[ToolResult],
    (model, source): (&str, &str),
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
        "{{\"schema\":\"market-os.ai-context@v1\",\"context_version\":\"{context_version}\",\"run_id\":\"{run_id}\",\"symbol\":\"BTCUSDT\",\"agent\":\"MarketResearchAgent\",\"llm\":\"{model}\",\"retrieval\":\"{source}\",\"rag_citations\":[{citations}],\"mcp_tools\":[{tool_names}],\"paper_only\":true,\"paper_event\":{}}}",
        paper_event.as_deref().unwrap_or("null")
    );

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
    atomic_write(state_dir, "context.json", &context)?;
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
    let mut escaped = String::new();
    for ch in value.chars() {
        match ch {
            '"' => escaped.push_str("\\\""),
            '\\' => escaped.push_str("\\\\"),
            c if c.is_control() => escaped.push_str(&format!("\\u{:04x}", c as u32)),
            c => escaped.push(c),
        }
    }
    escaped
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
        composite(&mut pixels, 2, (0, 0, 2, 2), &frame, false);
        assert_eq!(
            pixels,
            [
                Some((1, 2, 3)),
                Some((1, 2, 3)),
                Some((1, 2, 3)),
                Some((4, 5, 6))
            ]
        );
        composite(&mut pixels, 2, (0, 0, 2, 2), &frame, true);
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
