use super::*;

const ROSE: &str = "1;38;2;255;146;170";
const MINT: &str = "1;38;2;119;225;202";
const MUTED: &str = "38;2;149;159;182";
const RULE: &str = "38;2;85;93;116";

fn width() -> usize {
    terminal_size::terminal_size_of(io::stdout())
        .map(|(w, _)| usize::from(w.0))
        .or_else(|| env::var("COLUMNS").ok()?.parse().ok())
        .unwrap_or(88)
        .clamp(20, 100)
}

fn title(wide: bool, mode: &str) -> Vec<String> {
    let mut lines = if wide {
        vec![
            paint(ROSE, "█▄ ▄█ ▄▀▀▄ █▀▀▄ █ ▄▀ █▀▀▀ ▀▀█▀▀   ▄▀▀▄ ▄▀▀▀"),
            paint(ROSE, "█ ▀ █ █▄▄█ █▄▄▀ █▀▄  █▀▀    █     █  █ ▀▀▀▄"),
            paint(ROSE, "▀   ▀ ▀  ▀ ▀  ▀ ▀  ▀ ▀▀▀▀   ▀     ▀▄▄▀ ▀▄▄▀"),
            String::new(),
        ]
    } else {
        vec![paint(ROSE, "Market OS")]
    };
    lines.extend([
        format!(
            "{}  {}  {}",
            paint(MINT, "Femme"),
            paint(MUTED, "/"),
            paint(
                MUTED,
                if wide {
                    concat!("Market OS   v", env!("CARGO_PKG_VERSION"))
                } else {
                    concat!("Trợ lý BTC   v", env!("CARGO_PKG_VERSION"))
                }
            )
        ),
        format!(
            "{}  {}",
            paint(MINT, "● BTCUSDT"),
            paint(MUTED, "Chỉ mô phỏng")
        ),
        paint(
            MUTED,
            if mode == "Ngoại tuyến" {
                "Ngoại tuyến   /ai on  Bật AI"
            } else {
                mode
            },
        ),
        String::new(),
        format!("{}  Phiên trước lời hay lỗ?", paint(ROSE, "›")),
        format!("{}  Vì sao mô hình đúng 53,49%?", paint(ROSE, "›")),
    ]);
    lines
}

fn draw(lines: &[String], portrait: &[String], columns: usize) -> io::Result<()> {
    let mut screen = String::new();
    let offset = portrait.len().saturating_sub(lines.len()) / 2;
    for row in 0..lines.len().max(portrait.len()) {
        screen.push_str("  ");
        if let Some(pixels) = portrait.get(row) {
            screen.push_str(pixels);
            screen.push_str(&paint(RULE, "  │  "));
        }
        if let Some(line) = row.checked_sub(offset).and_then(|i| lines.get(i)) {
            screen.push_str(line);
        }
        screen.push_str("\x1b[K\r\n");
    }
    if columns > 54 {
        screen.push_str(&format!(
            "\r\n  {}    {}    {}\r\n",
            paint(MUTED, "/help  Lệnh"),
            paint(MUTED, "/sources  Nguồn"),
            paint(MUTED, "/quit  Thoát")
        ));
    }
    let mut out = io::stdout().lock();
    out.write_all(screen.as_bytes())?;
    out.flush()
}

pub(super) fn welcome(animate: bool, mode: &str) {
    if !ansi_enabled() {
        println!("\n  Market OS · Femme · BTC · Chỉ mô phỏng");
        println!("  Phiên trước lời hay lỗ?    /help    /sources    /quit\n");
        return;
    }
    let columns = width();
    println!();
    if columns < 39 {
        println!(
            "  {}\n  BTC · Chỉ mô phỏng\n  /help   /quit",
            paint(ROSE, "Femme · Market OS")
        );
        return;
    }
    let height = terminal_size::terminal_size_of(io::stdout())
        .map(|(_, h)| h.0)
        .unwrap_or(30);
    let animate = animate && height >= 20 && env::var_os("MARKET_OS_NO_MOTION").is_none();
    let show = columns >= 61 && height >= 16 && env::var_os("MARKET_OS_NO_AVATAR").is_none();
    let lines = title(columns >= 85 || (!show && columns >= 49), mode);
    if show {
        let custom = env::var_os("MARKET_OS_AVATAR_GIF");
        let bytes = custom.as_ref().and_then(|path| fs::read(path).ok());
        let bundled = bytes.is_none();
        if render(
            bytes.as_deref().unwrap_or(BUNDLED_AVATAR_GIF),
            bundled,
            animate,
            &lines,
            columns,
        )
        .is_ok()
        {
            return;
        }
    }
    let _ = draw(&lines, &[], columns);
}

pub(super) fn prompt(ai: bool) {
    if !ansi_enabled() {
        print!("{}", if ai { "market · Jev> " } else { "market> " });
        return;
    }
    let len = width().saturating_sub(5);
    if ai {
        println!(
            "\n  {}{}",
            paint(MINT, "Jev  "),
            paint(RULE, &"─".repeat(len.saturating_sub(5)))
        );
    } else {
        println!("\n  {}", paint(RULE, &"─".repeat(len)));
    }
    print!("  {} ", paint(if ai { MINT } else { ROSE }, "❯"));
}

pub(super) fn speaker(label: &str) {
    println!("\n  {}  {}", paint(ROSE, "◆ Femme"), paint(MUTED, label));
}

fn render(
    bytes: &[u8],
    bundled: bool,
    animate: bool,
    lines: &[String],
    columns: usize,
) -> AppResult<()> {
    let mut options = DecodeOptions::new();
    options.set_color_output(ColorOutput::RGBA);
    let mut decoder = options.read_info(Cursor::new(bytes))?;
    let (width, height) = (decoder.width() as usize, decoder.height() as usize);
    if width == 0 || height == 0 {
        return Err("empty GIF".into());
    }
    // A terminal cell is two vertical pixels when using ▀/▄. Keep enough
    // samples for the face and ink to read as a portrait instead of a blur.
    let cols = if columns >= 85 { 40 } else { 28 };
    let rows = if cols == 40 { 18 } else { 14 };
    // Frame the face and upper silhouette in the 1280x720 artbook canvas.
    let crop = if bundled {
        (370, 24, 594, 520)
    } else {
        (0, 0, width, height)
    };
    let mut pixels = vec![None; cols * rows * 2];
    let mut count = 0;
    while let Some(frame) = decoder.read_next_frame()? {
        let previous = pixels.clone();
        composite(&mut pixels, cols, crop, frame, false);
        let mut portrait = Vec::new();
        for pair in pixels.chunks_exact(cols * 2) {
            let mut cell = Vec::new();
            for (top, bottom) in pair[..cols].iter().zip(&pair[cols..]) {
                write!(cell, "\x1b[0m")?;
                match (top, bottom) {
                    (Some((r, g, b)), Some((x, y, z))) => {
                        write!(cell, "\x1b[38;2;{r};{g};{b}m\x1b[48;2;{x};{y};{z}m▀")?
                    }
                    (Some((r, g, b)), None) => write!(cell, "\x1b[38;2;{r};{g};{b}m▀")?,
                    (None, Some((r, g, b))) => write!(cell, "\x1b[38;2;{r};{g};{b}m▄")?,
                    _ => write!(cell, " ")?,
                }
            }
            portrait.push(String::from_utf8(cell)? + "\x1b[0m");
        }
        if count > 0 {
            let footer = if columns > 54 { 2 } else { 0 };
            print!("\r\x1b[{}A", rows + footer);
        }
        draw(lines, &portrait, columns)?;
        count += 1;
        if !animate || count >= 12 {
            break;
        }
        thread::sleep(Duration::from_millis(
            (frame.delay as u64 * 10).clamp(40, 90),
        ));
        match frame.dispose {
            gif::DisposalMethod::Previous => pixels = previous,
            gif::DisposalMethod::Background => composite(&mut pixels, cols, crop, frame, true),
            _ => {}
        }
    }
    if count == 0 {
        return Err("no GIF frames".into());
    }
    Ok(())
}
