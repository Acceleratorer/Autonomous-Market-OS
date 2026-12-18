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

const TOOLS: [&str; 6] = [
    "search_market_research",
    "get_market_snapshot",
    "run_baseline_evaluation",
    "inspect_risk_and_margin",
    "simulate_paper_position",
    "replay_run",
];

mod ai;
mod chat;
mod ui;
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

fn main() -> AppResult<()> {
    let mut args = env::args().skip(1);
    let interactive = env::current_exe()
        .ok()
        .and_then(|path| path.file_stem().map(|name| name == "market"))
        .unwrap_or(false);
    match args.next().as_deref() {
        None if interactive => interactive_shell(),
        None | Some("demo") => run_demo(args.collect()),
        Some("setup") => ai::setup(PathBuf::from(args.next().ok_or("market setup <python>")?)),
        Some("eval") => run_eval(args.collect()),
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
        "Market OS · Femme · Trợ lý BTC\n\n\
  market                          Trò chuyện bằng tiếng Việt\n\
  market demo [question]           Xem chi tiết kỹ thuật\n\
  market setup <python>            Chọn runtime MiniRAG\n\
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

/// Downsample each terminal cell from a small 3x3 grid. A large blur kernel
/// makes the ink and silhouette look soft. Sparse sampling keeps line art sharp
/// while still retaining a stroke that crosses a cell boundary.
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
    let mut rgb = [0u32; 3];
    let mut count = 0u32;
    for gy in 0..3 {
        let y = y0 + gy * (y1 - y0 - 1) / 2;
        for gx in 0..3 {
            let x = x0 + gx * (x1 - x0 - 1) / 2;
            if let Some((r, g, b)) = avatar_pixel(buffer, width, height, x, y) {
                rgb[0] += r as u32;
                rgb[1] += g as u32;
                rgb[2] += b as u32;
                count += 1;
            }
        }
    }
    (count >= 2).then(|| {
        (
            (rgb[0] / count) as u8,
            (rgb[1] / count) as u8,
            (rgb[2] / count) as u8,
        )
    })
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

fn run_eval(args: Vec<String>) -> AppResult<()> {
    let use_rag = args.iter().any(|arg| arg == "--rag" || arg == "--jev");
    let use_jev = args.iter().any(|arg| arg == "--jev");
    if args
        .iter()
        .any(|arg| !matches!(arg.as_str(), "--rag" | "--jev"))
    {
        return Err("Dùng market eval, market eval --rag hoặc market eval --jev".into());
    }
    let root = find_root()?;
    let mut assistant = ai::Assistant::default();
    if use_rag {
        assistant.enable(use_jev)?;
    }
    let mut top1 = 0usize;
    let mut top3 = 0usize;
    let mut abstain = 0usize;
    let cases = chat::evaluation_cases();
    println!("CS311 retrieval evaluation · {} mode", assistant.label());
    println!("  {:<4} {:<8} {:<8} Câu hỏi", "#", "expected", "result");
    for (index, case) in cases.iter().enumerate() {
        let options = Options {
            question: case.question.to_owned(),
            ..Options::default()
        };
        let evidence = assistant.lookup(&root, &options);
        let matches = |hit: &Hit| {
            case.expected
                .map(|expected| hit.id.starts_with(expected))
                .unwrap_or(false)
        };
        let first = evidence.hits.first().is_some_and(matches);
        let within_three = evidence.hits.iter().take(3).any(matches);
        let expected_abstain = case.expected.is_none();
        let got_abstain = evidence.hits.is_empty();
        if first {
            top1 += 1;
        }
        if within_three {
            top3 += 1;
        }
        if expected_abstain == got_abstain {
            abstain += 1;
        }
        let result = if expected_abstain {
            if got_abstain {
                "abstain"
            } else {
                "miss"
            }
        } else if first {
            "top-1"
        } else if within_three {
            "top-3"
        } else {
            "miss"
        };
        println!(
            "  {:<4} {:<8} {:<8} {}",
            index + 1,
            case.expected.unwrap_or("NONE"),
            result,
            case.question
        );
    }
    let total = cases.len() as f64;
    println!(
        "\n  Top-1  {:.1}% ({top1}/{})",
        100.0 * top1 as f64 / total,
        cases.len()
    );
    println!(
        "  Top-3  {:.1}% ({top3}/{})",
        100.0 * top3 as f64 / total,
        cases.len()
    );
    println!(
        "  Abstention accuracy  {:.1}% ({abstain}/{})",
        100.0 * abstain as f64 / total,
        cases.len()
    );
    if use_jev {
        println!("  Jev was called for each supported case. Usage may incur charges.");
    } else if use_rag {
        println!("  MiniRAG ran locally. No question was sent to a provider.");
    } else {
        println!("  Offline phrase retrieval only. Use --rag to evaluate MiniRAG locally.");
    }
    Ok(())
}

fn run_demo(args: Vec<String>) -> AppResult<()> {
    let options = parse_options(args)?;
    let turn = run_turn(options, &mut ai::Assistant::default())?;
    print_trace(&turn);
    Ok(())
}

struct Turn {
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
