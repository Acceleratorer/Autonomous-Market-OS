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
        .clamp(20, 111)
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

pub(super) fn welcome(mode: &str) -> Option<Frames> {
    if !ansi_enabled() {
        println!("\n  Market OS · Femme · BTC · Chỉ mô phỏng");
        println!("  Phiên trước lời hay lỗ?    /help    /sources    /quit\n");
        return None;
    }
    let columns = width();
    println!();
    if columns < 39 {
        println!(
            "  {}\n  BTC · Chỉ mô phỏng\n  /help   /quit",
            paint(ROSE, "Femme · Market OS")
        );
        return None;
    }
    let height = terminal_size::terminal_size_of(io::stdout())
        .map(|(_, h)| h.0)
        .unwrap_or(30);
    let animate = io::stdin().is_terminal()
        && io::stdout().is_terminal()
        && env::var_os("MARKET_OS_NO_MOTION").is_none();
    let show = columns >= 61 && height >= 16 && env::var_os("MARKET_OS_NO_AVATAR").is_none();
    let lines = title(columns >= 85 || (!show && columns >= 49), mode);
    if show {
        let custom = env::var_os("MARKET_OS_AVATAR_GIF");
        let bytes = custom.as_ref().and_then(|path| fs::read(path).ok());
        let max_cols = (columns - if columns >= 85 { 51 } else { 38 }).min(60);
        if let Ok(frames) = render(
            bytes.as_deref().unwrap_or(BUNDLED_AVATAR_GIF),
            animate,
            max_cols,
            usize::from(height) - 5,
        ) {
            draw(&lines, &frames[0].1, columns).ok()?;
            return (frames.len() > 1).then_some(frames);
        }
    }
    let _ = draw(&lines, &[], columns);
    None
}

pub(super) fn prompt(ai: bool) {
    if !ansi_enabled() {
        print!("{}", if ai { "market · Jev> " } else { "market> " });
        return;
    }
    let len = width().min(100).saturating_sub(5);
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

pub(super) fn trace_row(label: &str, value: &str) {
    println!("  {}  {value}", paint(MINT, &format!("{label:<16}")));
}

type Frames = Vec<(Duration, Vec<String>)>;

// Two footer lines and two prompt lines separate the cursor from the portrait.
fn updates(frames: &Frames) -> Vec<(Duration, Vec<u8>)> {
    frames
        .iter()
        .zip(frames.iter().cycle().skip(1))
        .map(|((delay, old), (_, next))| {
            let mut bytes = Vec::new();
            for (i, row) in next.iter().enumerate() {
                if old[i] != *row {
                    write!(bytes, "\x1b7\x1b[{}A\x1b[3G{row}\x1b8", next.len() + 4 - i).unwrap();
                }
            }
            (*delay, bytes)
        })
        .collect()
}

pub(super) fn read_line(line: &mut String, idle: Option<Frames>) -> io::Result<usize> {
    let Some(frames) = idle else {
        return io::stdin().read_line(line);
    };
    let size = terminal_size::terminal_size_of(io::stdout());
    let (stop, wait) = std::sync::mpsc::channel::<()>();
    thread::scope(|scope| {
        scope.spawn(move || {
            let changes = updates(&frames);
            for (delay, bytes) in changes.iter().cycle() {
                if wait.recv_timeout(*delay) != Err(std::sync::mpsc::RecvTimeoutError::Timeout)
                    || terminal_size::terminal_size_of(io::stdout()) != size
                {
                    break;
                }
                let mut out = io::stdout().lock();
                if out.write_all(bytes).and_then(|_| out.flush()).is_err() {
                    break;
                }
            }
        });
        let result = io::stdin().read_line(line);
        drop(stop);
        result
    })
}

fn render(bytes: &[u8], animate: bool, max_cols: usize, max_rows: usize) -> AppResult<Frames> {
    let mut options = DecodeOptions::new();
    options.set_color_output(ColorOutput::RGBA);
    let mut decoder = options.read_info(Cursor::new(bytes))?;
    let (width, height) = (decoder.width() as usize, decoder.height() as usize);
    if width == 0 || height == 0 {
        return Err("empty GIF".into());
    }
    let crop = (0, 0, width, height);
    let cols = max_cols.min((max_rows * 2 * width / height).max(1));
    let rows = (cols * height / (width * 2)).clamp(10, max_rows);
    let mut frames = Vec::new();
    let mut pixels = vec![None; cols * rows * 2];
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
        let delay = Duration::from_millis((u64::from(frame.delay) * 10).max(40));
        frames.push((delay, portrait));
        if !animate || frames.len() >= 12 {
            break;
        }
        match frame.dispose {
            gif::DisposalMethod::Previous => pixels = previous,
            gif::DisposalMethod::Background => composite(&mut pixels, cols, crop, frame, true),
            _ => {}
        }
    }
    if frames.is_empty() {
        return Err("no GIF frames".into());
    }
    Ok(frames)
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn idle_wraps_to_first_frame_without_scrolling() {
        let frames = render(BUNDLED_AVATAR_GIF, true, 60, 25).unwrap();
        let changes = updates(&frames);
        assert!(changes.len() > 1);
        assert_eq!(frames[0].1.len(), 22);
        assert!(changes.iter().all(|(_, bytes)| !bytes.contains(&b'\n')));
        let last = String::from_utf8_lossy(&changes.last().unwrap().1);
        assert!(last.starts_with("\x1b7") && last.ends_with("\x1b8"));
        assert!(frames[0].1.iter().any(|row| last.contains(row)));
        assert_eq!(render(BUNDLED_AVATAR_GIF, false, 60, 25).unwrap().len(), 1);
    }
}
