use super::*;
use serde_json::json;
use std::time::Instant;

fn holdout() -> Vec<chat::EvalCase> {
    // Embedded fixture only. Each row is validated in tests, no quoted fields.
    include_str!("holdout.csv")
        .lines()
        .skip(1)
        .map(|line| {
            let mut fields = line.split(',');
            let question = fields.next().unwrap();
            let label = fields.next().unwrap();
            chat::EvalCase {
                question,
                expected: (label != "NONE").then_some(label),
            }
        })
        .collect()
}

#[derive(Default)]
struct Scores {
    total: usize,
    supported: usize,
    first: usize,
    three: usize,
    rejected: usize,
    answerable: usize,
}

impl Scores {
    fn record(&mut self, expected: Option<&str>, topics: &[&str], fallback: bool) {
        self.total += 1;
        self.supported += usize::from(expected.is_some());
        // Keep failed requests in the denominator without crediting a substitute.
        if fallback {
            return;
        }
        self.answerable += usize::from(expected.is_none() == topics.is_empty());
        if let Some(target) = expected {
            self.first += usize::from(topics.first() == Some(&target));
            self.three += usize::from(topics.iter().take(3).any(|&t| t == target));
        } else {
            self.rejected += usize::from(topics.is_empty());
        }
    }
}

pub(super) fn run(args: Vec<String>) -> AppResult<()> {
    let flag = |s: &str| args.iter().any(|x| x == s);
    let hosted = flag("--jev");
    if (hosted && flag("--rag"))
        || args
            .iter()
            .any(|x| !matches!(x.as_str(), "--json" | "--holdout" | "--rag" | "--jev"))
    {
        return Err("market eval [--rag | --jev] [--holdout] [--json]".into());
    }
    let root = find_root()?;
    let mut assistant = ai::Assistant::default();
    if hosted || flag("--rag") {
        assistant.enable(hosted)?;
    }
    let cases = if flag("--holdout") {
        holdout()
    } else {
        chat::evaluation_cases().to_vec()
    };
    let mut scores = Scores::default();
    let mut rows = Vec::new();
    let mut failures = 0;
    let mut calls = 0;
    let mut rag = 0;
    if !flag("--json") {
        println!(
            "CS311 retrieval evaluation · {} · expected / retrieved",
            assistant.label()
        );
    }
    for (i, case) in cases.iter().enumerate() {
        let start = Instant::now();
        let e = assistant.lookup(
            &root,
            &Options {
                question: case.question.into(),
                ..Options::default()
            },
        );
        let us = start.elapsed().as_micros() as u64;
        let topics: Vec<_> = e.hits.iter().map(|h| h.topic).collect();
        scores.record(case.expected, &topics, e.fallback);
        failures += usize::from(e.fallback);
        calls += usize::from(e.api_attempted);
        rag += usize::from(e.retrieval == "MiniRAG");
        let expected = case.expected.unwrap_or("NONE");
        if !flag("--json") {
            println!(
                "{:>2} {:<9} / {:<18} {:>9.3} ms  {}{}",
                i + 1,
                expected,
                if topics.is_empty() {
                    "NONE".into()
                } else {
                    topics.join(",")
                },
                us as f64 / 1000.,
                if e.fallback { "[fallback] " } else { "" },
                case.question
            );
        }
        rows.push(json!({"question":case.question,"expected":expected,"retrieved":topics,
            "router":e.router,"retrieval":e.retrieval,"model":e.model,"decision":e.decision,
            "fallback":e.fallback,"api_attempted":e.api_attempted,"input_tokens":e.input_tokens,"latency_us":us}));
    }
    let n = scores.total;
    let m = scores.supported;
    let metrics = [
        ("Top-1", scores.first, m),
        ("Top-3", scores.three, m),
        ("Out-of-scope rejection", scores.rejected, n - m),
        ("Answerability accuracy", scores.answerable, n),
    ];
    if flag("--json") {
        println!(
            "{}",
            json!({"mode":assistant.label(),"holdout":flag("--holdout"),"metrics":metrics,"fallbacks":failures,"api_attempts":calls,"rag_queries":rag,"rows":rows})
        );
    } else {
        for (name, x, y) in metrics {
            println!("  {name}  {:.1}% ({x}/{y})", 100. * x as f64 / y as f64);
        }
        let mut us: Vec<_> = rows
            .iter()
            .filter_map(|r| r["latency_us"].as_u64())
            .collect();
        us.sort_unstable();
        let mid = us.len() / 2;
        let median = (us[mid] + us[(us.len() - 1) / 2]) as f64 / 2000.;
        println!(
            "  Median lookup {median:.3} ms · max {:.3} ms",
            us[us.len() - 1] as f64 / 1000.
        );
        if hosted {
            let tokens: Option<u64> = rows
                .iter()
                .filter(|r| r["api_attempted"] == true)
                .map(|r| r["input_tokens"].as_u64())
                .sum();
            match tokens {
                Some(n) => println!("  Jev input tokens: {n}"),
                None => println!("  Incomplete API usage data"),
            }
        }
        println!("  MiniRAG: {rag} · Jev attempts: {calls} · Fallbacks: {failures} (no credit)");
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn conditional_metrics_and_fallback() {
        let mut s = Scores::default();
        s.record(Some("MARGIN"), &["POSITION", "MARGIN"], false);
        s.record(Some("MARGIN"), &["MARGIN"], true);
        s.record(None, &[], false);
        s.record(None, &["SESSION"], false);
        assert_eq!(
            (
                s.total,
                s.supported,
                s.first,
                s.three,
                s.rejected,
                s.answerable
            ),
            (4, 2, 0, 1, 1, 2)
        );
    }
    #[test]
    fn fixture_is_separate() {
        let mut seen = std::collections::HashSet::new();
        for c in chat::evaluation_cases().iter().copied().chain(holdout()) {
            assert!(seen.insert(c.question.trim().to_lowercase()));
            if let Some(t) = c.expected {
                assert!(chat::topic_name(t).is_some());
            }
        }
        assert_eq!(holdout().len(), 40);
        assert_eq!(
            holdout().iter().filter(|c| c.expected.is_some()).count(),
            28
        );
        assert!(include_str!("holdout.csv")
            .lines()
            .all(|l| l.split(',').count() == 3));
    }
}
