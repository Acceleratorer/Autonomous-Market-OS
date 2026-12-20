use super::*;
use serde_json::{json, Value};
use std::process::{Child, Stdio};
use std::sync::mpsc::{self, Receiver};

const WORKER: &str = include_str!("assistant.py");

#[derive(Default)]
pub(super) struct Assistant {
    pub live: bool,
    pub rag: bool,
    worker: Option<Worker>,
}

pub(super) struct Evidence {
    pub router: &'static str,
    pub retrieval: &'static str,
    pub fallback: bool,
    pub api_attempted: bool,
    pub input_tokens: Option<u64>,
    pub hits: Vec<Hit>,
    pub model: String,
    pub source: &'static str,
    pub decision: String,
}

fn config_path() -> AppResult<PathBuf> {
    Ok(default_state_dir(Path::new(""))?.with_file_name("minirag-python.txt"))
}

fn python() -> AppResult<PathBuf> {
    let path = match env::var_os("MARKET_OS_MINIRAG_PYTHON") {
        Some(path) => PathBuf::from(path),
        None => PathBuf::from(
            fs::read_to_string(config_path()?)
                .unwrap_or_default()
                .trim(),
        ),
    };
    if !path.is_absolute() || !path.is_file() {
        return Err("Chọn Python đã cài MiniRAG bằng market setup <đường dẫn tuyệt đối>".into());
    }
    Ok(path)
}

pub(super) fn setup(path: PathBuf) -> AppResult<()> {
    if !path.is_absolute() || !path.is_file() {
        return Err("Cần đường dẫn tuyệt đối tới Python.".into());
    }
    // Retain the venv launcher path even when it is a symlink to system Python.
    let config = config_path()?;
    fs::create_dir_all(config.parent().unwrap())?;
    let mut worker = Worker::start(&path, false)?;
    let result = worker.query(&json!({
        "action": "search",
        "documents": chat::documents(),
        "topics": ["MARGIN"],
        "question": "Đòn bẩy"
    }))?;
    if result["hits"][0] != "MARGIN" {
        return Err("MiniRAG chưa truy hồi được nguồn ký quỹ.".into());
    }
    fs::write(config, path.to_str().ok_or("invalid path")?)?;
    println!("  MiniRAG ✓  Đã kiểm tra nguồn ký quỹ. Vào market và gõ /ai on.");
    Ok(())
}

struct Worker {
    child: Child,
    lines: Receiver<String>,
}

impl Worker {
    fn start(path: &Path, hosted: bool) -> AppResult<Self> {
        let mut cmd = Command::new(path);
        cmd.env_clear().current_dir(env::temp_dir());
        for key in [
            "SYSTEMROOT",
            "WINDIR",
            "TEMP",
            "TMP",
            "PATH",
            "HOME",
            "USERPROFILE",
            "LANG",
        ] {
            if let Some(value) = env::var_os(key) {
                cmd.env(key, value);
            }
        }
        if hosted {
            cmd.arg("-S")
                .env("TYPESAFE_API_KEY", env::var("TYPESAFE_API_KEY")?);
        }
        let mut child = cmd
            .args(["-I", "-X", "utf8", "-c", WORKER])
            .stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(Stdio::null())
            .spawn()?;
        let stdout = child.stdout.take().unwrap();
        let (tx, lines) = mpsc::channel();
        thread::spawn(move || {
            for line in io::BufReader::new(stdout).lines().map_while(Result::ok) {
                if tx.send(line).is_err() {
                    break;
                }
            }
        });
        Ok(Self { child, lines })
    }

    fn query(&mut self, request: &Value) -> AppResult<Value> {
        writeln!(
            self.child.stdin.as_mut().ok_or("worker closed")?,
            "{request}"
        )?;
        let reply = self.lines.recv_timeout(Duration::from_secs(65))?;
        let data: Value = serde_json::from_str(&reply)?;
        if let Some(err) = data["error"].as_str() {
            return Err(err.to_string().into());
        }
        Ok(data)
    }
}

impl Drop for Worker {
    fn drop(&mut self) {
        drop(self.child.stdin.take());
        for _ in 0..30 {
            if let Ok(Some(_)) = self.child.try_wait() {
                return;
            }
            thread::sleep(Duration::from_millis(25));
        }
        let _ = self.child.kill();
        let _ = self.child.wait();
    }
}

impl Assistant {
    pub fn enable(&mut self, live: bool) -> AppResult<()> {
        self.live = false;
        self.rag = false;
        python()?;
        if live
            && env::var("TYPESAFE_API_KEY")
                .unwrap_or_default()
                .trim()
                .is_empty()
        {
            return Err("Chưa có TYPESAFE_API_KEY. Dùng /rag on để tìm nguồn cục bộ.".into());
        }
        self.live = live;
        self.rag = true;
        Ok(())
    }

    pub fn label(&self) -> &'static str {
        if self.live {
            "Jev + MiniRAG"
        } else if self.rag {
            "MiniRAG cục bộ"
        } else {
            "Ngoại tuyến"
        }
    }

    pub fn lookup(&mut self, root: &Path, options: &Options) -> Evidence {
        let q = &options.question;
        let mut evidence = Evidence {
            router: "Local",
            retrieval: "Keyword",
            fallback: false,
            api_attempted: false,
            input_tokens: None,
            hits: retrieve(root, q),
            model: "offline".into(),
            source: "Từ khóa cục bộ",
            decision: String::new(),
        };
        if chat::out_of_scope(q) {
            evidence.router = "Scope guard";
            evidence.retrieval = "Skipped";
            evidence.source = "Ngoài phạm vi";
            return evidence;
        }
        if !self.rag || options.paper_side.is_some() {
            return evidence;
        }
        if q.len() > 2048 {
            evidence.fallback = true;
            evidence.decision = "Câu hỏi quá dài, chỉ tìm cục bộ.".into();
            return evidence;
        }
        let Ok(path) = python() else {
            evidence.fallback = true;
            evidence.decision = "MiniRAG không khả dụng. Kiểm tra market setup.".into();
            return evidence;
        };
        let mut topics: Vec<&str> = evidence.hits.iter().map(|hit| hit.topic).collect();
        if self.live {
            evidence.api_attempted = true;
            let result = Worker::start(&path, true)
                .and_then(|mut w| w.query(&json!({"action":"route","question":q})));
            match result {
                Ok(data) => {
                    let Some(model) = data["model"].as_str().filter(|m| {
                        m.starts_with("jev-")
                            && m[4..].chars().all(|c| c.is_ascii_digit() || c == '.')
                    }) else {
                        evidence.fallback = true;
                        evidence.decision = "Jev không khả dụng (model).".into();
                        return evidence;
                    };
                    evidence.model = model.to_owned();
                    evidence.router = "Jev";
                    evidence.input_tokens = data["input_tokens"].as_u64();
                    let topic = data["topic"].as_str().unwrap_or("OTHER");
                    let confidence = data["confidence"].as_f64().unwrap_or_default();
                    evidence.decision = format!(
                        "{topic} · {confidence:.0}%",
                        confidence = 100.0 * confidence
                    );
                    if topic == "OTHER" || confidence < 0.45 {
                        evidence.retrieval = "Skipped";
                        evidence.source = "Ngoài phạm vi";
                        evidence.hits.clear();
                        evidence.source = "Không đủ cơ sở để chọn nguồn";
                        return evidence;
                    }
                    topics.clear();
                    if let Some(name) = chat::topic_name(topic) {
                        topics.insert(0, name);
                    }
                }
                Err(err) => {
                    evidence.fallback = true;
                    evidence.decision =
                        format!("Jev không khả dụng ({err}). Dùng tìm kiếm cục bộ.");
                }
            }
        }
        if topics.is_empty() {
            evidence.retrieval = "Skipped";
            evidence.source = "Ngoài phạm vi";
            return evidence;
        }
        let response = (|| -> AppResult<Value> {
            if self.worker.is_none() {
                self.worker = Some(Worker::start(&path, false)?);
            }
            self.worker.as_mut().unwrap().query(&json!({
                "action": "search",
                "question": q,
                "documents": chat::documents(),
                "topics": topics,
            }))
        })();
        match response {
            Ok(data) => {
                evidence.retrieval = "MiniRAG";
                evidence.source = "MiniRAG · mini";
                evidence.hits = data["hits"]
                    .as_array()
                    .into_iter()
                    .flatten()
                    .filter_map(|key| chat::topic_hit(root, key.as_str()?))
                    .collect();
            }
            Err(err) => {
                evidence.fallback = true;
                self.worker = None;
                evidence
                    .decision
                    .push_str(&format!(" MiniRAG không khả dụng ({err}). Dùng từ khóa."));
            }
        }
        evidence
    }
}
