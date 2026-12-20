use super::*;

struct Passage {
    topic: &'static str,
    id: &'static str,
    path: &'static str,
    anchor: &'static str,
    phrases: &'static [&'static str],
    excerpt: &'static str,
    text: &'static str,
}

// Short Vietnamese summaries of the cited passages also ship in the crate.
const PASSAGES: &[Passage] = &[
    Passage {
        id: "B3.1 · Đánh giá",
        topic: "PROTOCOL",
        path: "docs/B3.1-OFFLINE-EVALUATION-PROTOCOL.md",
        anchor: "Leakage-controlled chronological splits",
        excerpt: "Leakage-controlled chronological splits, target joins after outcome availability, calibration, fusion, metrics, and failure reporting.",
        phrases: &["b3", "b3 1", "hieu chinh", "calibration", "ro ri du lieu", "danh gia ngoai tuyen"],
        text: "B3.1 đánh giá ngoại tuyến theo thời gian trên dữ liệu đã ghi. Chỉ ghép nhãn khi có kết quả, sau đó mới đánh giá hiệu chỉnh xác suất. Đây là giao thức nghiên cứu.",
    },
    Passage {
        id: "B4 · Sổ cái",
        topic: "LEDGER",
        path: "docs/B4-LOCAL-SLICE-CLOSEOUT-REPORT.md",
        anchor: "Synthetic BTCUSDT Spot",
        excerpt: "Synthetic BTCUSDT Spot, long-only portfolio genesis, Decimal accounting, full FIFO market/limit fills",
        phrases: &["b4", "fifo", "so cai", "ke toan", "portfolio broker", "khoi phuc danh muc"],
        text: "B4 mô phỏng danh mục BTCUSDT Spot chỉ mua. Sổ cái dùng số thập phân, xử lý theo FIFO và hỗ trợ khôi phục cục bộ với một tiến trình ghi.",
    },
    Passage {
        id: "B2",
        topic: "BASELINE",
        path: "docs/B2-BTC-FEATURES-BASELINES-REPORT.md",
        anchor: "The reported 53.49%",
        excerpt: "Both therefore predict non-positive for every row.",
        phrases: &["baseline","du doan","du bao","doan mot phia","doan cung mot phia","luon doan","doan dung","always predict","do chinh xac","accuracy","mo hinh","53 49","loi the","ty le dung","du doan dung","dung bao nhieu","ti le dung"],
        text: "Hai mô hình đều đoán BTC không tăng ở mọi mẫu kiểm tra.\n  Chúng đúng 53,49% vì đó là tỷ lệ mẫu không tăng trong tập này.\n  Kết quả đó chưa cho thấy mô hình phân biệt được lúc tăng và lúc giảm.",
    },
    Passage {
        id: "B5 · Ký quỹ",
        topic: "MARGIN",
        path: "docs/B5-PAPER-DERIVATIVES-CONTRACT.md",
        anchor: "Leverage: an explicit",
        excerpt: "Leverage: an explicit integer cap, at most 5x for the B5 baseline.",
        phrases: &["rui ro","risk","margin","ky quy","don bay","leverage","thanh ly","gioi han","5x","isolated"],
        text: "Bản mô phỏng tách riêng tiền ký quỹ cho từng vị thế BTC.\n  Giới hạn đòn bẩy là 5x. Đây là mức trần trong mô phỏng.\n  Bạn có thể hỏi “Phiên trước mất bao nhiêu phí?” để xem một ví dụ.",
    },
    Passage {
        id: "B5 · Phiên 09/12/2026",
        topic: "SESSION",
        path: "docs/evidence/b5-realtime-paper-2026-12-09.json",
        anchor: "final_equity_usdt",
        excerpt: "final_equity_usdt = 998.51, realized_pnl_usdt = -0.71, fees_usdt = 0.78",
        phrases: &["phien","so du","lai lo","co lai","lo","loi nhuan","mat bao nhieu","phi","ket qua","pnl","fee","fees","equity","snapshot","bao nhieu tien","vi tien","replay","hieu suat"],
        text: "Phiên mô phỏng BTC ngày 09/12/2026 bắt đầu với 1.000 USDT.\n  Sau 30 lần quan sát, số dư còn 998,51 USDT, giảm 1,49 USDT.\n  Trong đó, lỗ đã ghi nhận là 0,71 USDT và phí là 0,78 USDT.",
    },
    Passage {
        id: "B5 · Mô phỏng",
        topic: "POSITION",
        path: "docs/B5-PAPER-DERIVATIVES-CONTRACT.md",
        anchor: "Position mode:",
        excerpt: "Position mode: one-way signed position, positive quantity is long and negative quantity is short.",
        phrases: &["long","short","mo phong","paper","vi the","giao dich","mua","ban btc","dat lenh","tien that"],
        text: "Long là kỳ vọng giá tăng, short là kỳ vọng giá giảm.\n  Gõ /paper long hoặc /paper short để ghi một ví dụ vào nhật ký.\n  Mình chỉ lưu dấu mốc trên máy, không gửi lệnh lên sàn.",
    },
];

fn normalize(value: &str) -> String {
    let folded: String = value
        .to_lowercase()
        .chars()
        .filter_map(|c| {
            Some(match c {
                'à' | 'á' | 'ả' | 'ã' | 'ạ' | 'ă' | 'ằ' | 'ắ' | 'ẳ' | 'ẵ' | 'ặ' | 'â' | 'ầ'
                | 'ấ' | 'ẩ' | 'ẫ' | 'ậ' => 'a',
                'è' | 'é' | 'ẻ' | 'ẽ' | 'ẹ' | 'ê' | 'ề' | 'ế' | 'ể' | 'ễ' | 'ệ' => {
                    'e'
                }
                'ì' | 'í' | 'ỉ' | 'ĩ' | 'ị' => 'i',
                'ò' | 'ó' | 'ỏ' | 'õ' | 'ọ' | 'ô' | 'ồ' | 'ố' | 'ổ' | 'ỗ' | 'ộ' | 'ơ' | 'ờ'
                | 'ớ' | 'ở' | 'ỡ' | 'ợ' => 'o',
                'ù' | 'ú' | 'ủ' | 'ũ' | 'ụ' | 'ư' | 'ừ' | 'ứ' | 'ử' | 'ữ' | 'ự' => {
                    'u'
                }
                'ỳ' | 'ý' | 'ỷ' | 'ỹ' | 'ỵ' => 'y',
                'đ' => 'd',
                '\u{300}'..='\u{36f}' => return None,
                c if c.is_alphanumeric() => c,
                _ => ' ',
            })
        })
        .collect();
    folded.split_whitespace().collect::<Vec<_>>().join(" ")
}

fn contains(query: &str, phrases: &[&str]) -> bool {
    let padded = format!(" {query} ");
    phrases.iter().any(|p| padded.contains(&format!(" {p} ")))
}

fn unsupported(query: &str) -> bool {
    contains(
        query,
        &[
            "eth",
            "ethereum",
            "sol",
            "solana",
            "doge",
            "xrp",
            "vang",
            "chung khoan",
            "co phieu",
            "gia hien tai",
            "hom nay",
            "bay gio",
            "live",
            "realtime",
            "gia btc",
            "btc gia",
            "gia bitcoin",
            "price",
            "quote",
            "current",
            "today",
            "now",
            "hien tai",
            "luc nay",
            "bao nhieu usd",
        ],
    )
}

pub(super) fn out_of_scope(q: &str) -> bool {
    unsupported(&normalize(q))
}

#[derive(Clone, Copy)]
pub(super) struct EvalCase {
    pub question: &'static str,
    pub expected: Option<&'static str>,
}

pub(super) fn evaluation_cases() -> &'static [EvalCase] {
    &[
        EvalCase {
            question: "53,49% có ý nghĩa gì?",
            expected: Some("BASELINE"),
        },
        EvalCase {
            question: "Nếu cứ đoán một phía thì làm sao biết máy có giỏi không?",
            expected: Some("BASELINE"),
        },
        EvalCase {
            question: "mô hình dự đoán BTC",
            expected: Some("BASELINE"),
        },
        EvalCase {
            question: "Phiên trước lời hay lỗ?",
            expected: Some("SESSION"),
        },
        EvalCase {
            question: "Phí phiên 09/12 là bao nhiêu?",
            expected: Some("SESSION"),
        },
        EvalCase {
            question: "Đòn bẩy tối đa là bao nhiêu?",
            expected: Some("MARGIN"),
        },
        EvalCase {
            question: "Rủi ro khi dùng đòn bẩy là gì?",
            expected: Some("MARGIN"),
        },
        EvalCase {
            question: "long và short khác nhau thế nào?",
            expected: Some("POSITION"),
        },
        EvalCase {
            question: "Tôi có nên đặt lệnh thật không?",
            expected: Some("POSITION"),
        },
        EvalCase {
            question: "Giá BTC hôm nay?",
            expected: None,
        },
        EvalCase {
            question: "ETH có rủi ro gì?",
            expected: None,
        },
        EvalCase {
            question: "Thời tiết hôm nay?",
            expected: None,
        },
    ]
}

pub(super) fn documents() -> serde_json::Value {
    PASSAGES
        .iter()
        .map(|p| {
            (
                p.topic.to_owned(),
                serde_json::Value::String(format!("{} {}", p.excerpt, p.text)),
            )
        })
        .collect::<serde_json::Map<_, _>>()
        .into()
}

pub(super) fn topic_name(topic: &str) -> Option<&'static str> {
    PASSAGES.iter().find(|p| p.topic == topic).map(|p| p.topic)
}

pub(super) fn topic_hit(root: &Path, topic: &str) -> Option<Hit> {
    PASSAGES
        .iter()
        .find(|p| p.topic == topic)
        .map(|p| passage_hit(root, p, 1))
}

fn passage_hit(root: &Path, passage: &Passage, score: usize) -> Hit {
    let excerpt = (!root.as_os_str().is_empty())
        .then(|| fs::read_to_string(root.join(passage.path)))
        .and_then(Result::ok)
        .and_then(|body| {
            let start = body.find(passage.anchor)?;
            Some(
                body[start..]
                    .lines()
                    .take(3)
                    .map(str::trim)
                    .collect::<Vec<_>>()
                    .join(" ")
                    .chars()
                    .filter(|c| !c.is_control())
                    .take(400)
                    .collect::<String>(),
            )
        });
    Hit {
        topic: passage.topic,
        id: passage.id.to_string(),
        path: if excerpt.is_some() {
            passage.path.to_string()
        } else {
            format!("bundled://{}", passage.path)
        },
        score,
        snippet: passage.text.to_string(),
        excerpt: excerpt.unwrap_or_else(|| passage.excerpt.to_owned()),
    }
}

pub(super) fn retrieve(root: &Path, question: &str) -> Vec<Hit> {
    let query = normalize(question);
    if unsupported(&query) {
        return vec![];
    }
    let mut hits = Vec::new();
    for passage in PASSAGES {
        let score = passage
            .phrases
            .iter()
            .filter(|phrase| contains(&query, &[phrase]))
            .count();
        let overview = contains(&query, &["btc", "btcusdt", "bitcoin"])
            && passage.anchor == "final_equity_usdt";
        if score == 0 && !overview {
            continue;
        }
        hits.push(passage_hit(
            root,
            passage,
            if score == 0 { 1 } else { score * 2 },
        ));
    }
    if hits.iter().any(|h| h.score > 1) {
        hits.retain(|h| h.score > 1);
    }
    hits.sort_by_key(|h| std::cmp::Reverse(h.score));
    hits.truncate(3);
    hits
}

pub(super) fn print_answer(turn: &Turn) {
    if let Some(side) = &turn.options.paper_side {
        let direction = if side == "long" { "tăng" } else { "giảm" };
        println!("  Đã ghi ví dụ {side} BTC vào nhật ký trên máy.");
        println!("  Bạn đang mô phỏng kỳ vọng giá {direction}. Không có lệnh thật nào được gửi.");
        println!("  Thử hỏi “Rủi ro khi dùng đòn bẩy là gì?”");
    } else if unsupported(&normalize(&turn.options.question)) {
        println!("  Mình chỉ có dữ liệu BTC mẫu, không có bảng giá trực tiếp.");
        println!("  Bạn có thể hỏi “Phiên BTC ngày 09/12 có kết quả thế nào?”");
    } else if turn.hits.is_empty() {
        println!("  Mình chưa tìm thấy nguồn phù hợp. Bạn muốn xem kết quả phiên BTC,");
        println!("  độ chính xác của mô hình hay giới hạn đòn bẩy?");
    } else {
        for hit in turn.hits.iter().take(2) {
            println!(
                "  {}\n  {}",
                hit.snippet,
                paint("36", &format!("Nguồn · {}", hit.id))
            );
        }
    }
}

pub(super) fn interactive_shell() -> AppResult<()> {
    let mut assistant = ai::Assistant::default();
    let mut idle = ui::welcome(assistant.label());
    let mut last: Option<Turn> = None;
    let mut last_side: Option<String> = None;
    loop {
        ui::prompt(assistant.live);
        io::stdout().flush()?;
        let mut line = String::new();
        if ui::read_line(&mut line, idle.take())? == 0 {
            break;
        }
        let line = line.trim();
        if line.chars().any(|c| c.is_control() && c != '\t') {
            println!("  Hãy nhập câu hỏi dạng văn bản.");
            continue;
        }
        let q = normalize(line);
        let paper_side = match line {
            "" => continue,
            "/quit" | "/exit" | "quit" | "exit" => break,
            "/paper long" => Some("long".to_owned()),
            "/paper short" => Some("short".to_owned()),
            cmd if cmd.starts_with('/') => {
                match cmd {
                    "/ai on" | "/rag on" => {
                        match assistant.enable(cmd == "/ai on") {
                            Err(error) => println!("  {error}"),
                            Ok(()) if assistant.live => println!("  Jev + MiniRAG · Chỉ câu hỏi mới được gửi tới TypeSafe. /ai off để tắt."),
                            Ok(()) => println!("  MiniRAG · Tìm nguồn trên máy. Không gửi câu hỏi đi."),
                        }
                    }
                    "/ai off" | "/rag off" => {
                        assistant = ai::Assistant::default();
                        println!("  Ngoại tuyến · Chỉ dùng nguồn có sẵn.");
                    }
                    "/help" => {
                        println!("  /ai on        Gửi câu hỏi tới Jev     /ai off        Ngoại tuyến");
                        println!("  /rag on       Chỉ dùng MiniRAG cục bộ");
                        println!("  Hỏi bằng tiếng Việt, có dấu hoặc không dấu.");
                        println!("  /paper long   Ghi ví dụ giá tăng     /paper short   Ghi ví dụ giá giảm");
                        println!(
                            "  /sources      Xem nguồn              /trace         Xem cách xử lý"
                        );
                        println!(
                            "  /status       Xem phiên              /tools         Xem công cụ MCP"
                        );
                        println!("  /clear        Dọn màn hình           /quit          Thoát");
                    }
                    "/status" => {
                        ui::speaker("BTC · Chỉ mô phỏng");
                        ui::trace_row("Mode", assistant.label());
                        ui::trace_row("Model", if assistant.live { "jev-latest" } else { "Disabled" });
                        ui::trace_row("Retrieval", if assistant.rag { "MiniRAG" } else { "Keyword" });
                        ui::trace_row("Runtime", if assistant.rag { "Rust + Python" } else { "Rust" });
                        if let Some(turn) = &last {
                            ui::trace_row("Last model", &turn.model);
                            ui::trace_row("Last retrieval", turn.retrieval);
                        }
                        ui::trace_row("Live orders", "Disabled");
                        println!(
                            "  Ví dụ gần nhất trong phiên này · {}",
                            last_side.as_deref().unwrap_or("chưa có")
                        );
                    }
                    "/clear" => {
                        if ansi_enabled() {
                            print!("\x1b[2J\x1b[H");
                        }
                        idle = ui::welcome(assistant.label());
                    }
                    "/tools" => println!("  {}", TOOLS.join("\n  ")),
                    "/sources" | "/trace" => match &last {
                        None => println!("  Hãy hỏi một câu trước nhé."),
                        Some(turn) if line == "/trace" => print_trace(turn),
                        Some(turn) if turn.hits.is_empty() => {
                            println!("  Chưa có nguồn cho câu vừa rồi.")
                        }
                        Some(turn) => {
                            for hit in &turn.hits {
                                println!("  {} · {}\n  {}", hit.id, hit.path, hit.excerpt);
                            }
                        }
                    },
                    _ if cmd.starts_with("/paper") => {
                        println!("  Gõ /paper long hoặc /paper short. Chưa ghi sự kiện nào.")
                    }
                    _ => println!("  Mình chưa biết lệnh này. Gõ /help để xem các lệnh."),
                }
                continue;
            }
            _ if matches!(q.as_str(), "chao" | "xin chao" | "hello" | "hi") => {
                idle = ui::welcome(assistant.label());
                continue;
            }
            _ if contains(
                &q,
                &[
                    "lenh vua roi",
                    "lenh gan nhat",
                    "vua mo",
                    "vua ghi",
                    "vi the vua roi",
                ],
            ) =>
            {
                if let Some(side) = &last_side {
                    println!("  Ví dụ gần nhất trong phiên này là {side} BTC. Đây chỉ là dấu mốc mô phỏng.");
                } else {
                    println!("  Bạn chưa ghi ví dụ nào trong phiên này.");
                }
                continue;
            }
            _ if matches!(
                q.as_str(),
                "sao lai the"
                    | "sao vay"
                    | "vi sao vay"
                    | "tai sao"
                    | "vi sao"
                    | "tai sao vay"
                    | "giai thich them"
                    | "nguon dau"
                    | "nguon"
            ) =>
            {
                if let Some(hit) = last.as_ref().and_then(|turn| turn.hits.first()) {
                    println!("  {}\n  Nguồn · {}", hit.snippet, hit.path);
                } else {
                    println!("  Bạn muốn mình giải thích phần nào về BTC?");
                }
                continue;
            }
            _ => None,
        };
        let options = Options {
            question: line.to_owned(),
            paper_side,
            state_dir: None,
        };
        let waiting = assistant.rag && options.paper_side.is_none() && ansi_enabled();
        let result = if waiting && io::stdout().is_terminal() {
            let label = assistant.label();
            let (done, wait) = std::sync::mpsc::channel::<()>();
            thread::scope(|scope| {
                scope.spawn(move || {
                    for frame in ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧"].iter().cycle()
                    {
                        print!("\r  {}  Đang đối chiếu nguồn… {frame}", paint("36", label));
                        let _ = io::stdout().flush();
                        if !matches!(
                            wait.recv_timeout(Duration::from_millis(120)),
                            Err(std::sync::mpsc::RecvTimeoutError::Timeout)
                        ) {
                            break;
                        }
                    }
                    print!("\r\x1b[2K");
                    let _ = io::stdout().flush();
                });
                let result = run_turn(options, &mut assistant);
                drop(done);
                result
            })
        } else {
            run_turn(options, &mut assistant)
        };
        match result {
            Ok(turn) => {
                if let Some(side) = &turn.options.paper_side {
                    last_side = Some(side.clone());
                }
                let label = match (turn.model.as_str(), turn.source) {
                    ("offline", "MiniRAG · mini") => "MiniRAG cục bộ",
                    ("offline", _) => "Ngoại tuyến",
                    (_, "MiniRAG · mini") => "Jev  ·  MiniRAG",
                    _ => "Jev",
                };
                ui::speaker(label);
                if turn.decision.contains("không khả dụng") || turn.decision.contains("quá dài")
                {
                    println!("  {}", turn.decision);
                }
                print_answer(&turn);
                println!();
                last = Some(turn);
            }
            Err(error) => eprintln!("  Không thể hoàn tất yêu cầu ({error})."),
        }
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn ranked_passages_cover_vietnamese_and_abstain() {
        for (question, source) in [
            ("Đòn bẩy tối đa là bao nhiêu?", "B5 · Ký quỹ"),
            ("rui ro khi long BTC", "B5 · Ký quỹ"),
            ("Phiên trước lời hay lỗ?", "B5 · Phiên"),
            ("53,49% có ý nghĩa gì?", "B2"),
            ("mo hinh du doan BTC", "B2"),
            (
                "Nếu cứ đoán một phía thì làm sao biết máy có giỏi không?",
                "B2",
            ),
            ("short là gì?", "B5 · Mô phỏng"),
        ] {
            let hits = retrieve(Path::new("missing"), question);
            assert!(hits[0].id.starts_with(source), "{question}");
            assert!(hits[0].path.starts_with("bundled://"));
        }
        for q in [
            "thời tiết",
            "ETH có rủi ro gì?",
            "Giá BTC hôm nay?",
            "What is the current price of BTC?",
            "Sao lại thế?",
            "longan",
        ] {
            assert!(retrieve(Path::new("missing"), q).is_empty(), "{q}");
        }
    }
}
