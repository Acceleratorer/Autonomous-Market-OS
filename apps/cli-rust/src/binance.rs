use serde_json::{json, Value};
use std::process::Command;
use std::time::{SystemTime, UNIX_EPOCH};

type Result<T> = std::result::Result<T, &'static str>;
const MINUTE: u64 = 60_000;
const HOSTS: [&str; 2] = ["data-api.binance.vision", "api.binance.com"];

fn now() -> Result<u64> {
    SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map(|t| t.as_millis() as u64)
        .map_err(|_| "Check the system clock.")
}

fn limit(args: Option<&Value>) -> Result<usize> {
    let Some(args) = args else { return Ok(60) };
    let args = args.as_object().ok_or("Expected an arguments object.")?;
    if args.keys().any(|k| k != "limit") {
        return Err("Only limit is supported.");
    }
    match args.get("limit") {
        None => Ok(60),
        Some(n) => n
            .as_u64()
            .filter(|n| (1..=1000).contains(n))
            .map(|v| v as usize)
            .ok_or("Use an integer limit between 1 and 1000."),
    }
}

// Use the system HTTPS transport without shell expansion, user curl settings,
// redirects or credentials. Hosts, symbol and endpoints are fixed by this tool.
fn get(host: &str, path: &str) -> Result<Value> {
    #[cfg(windows)]
    let curl =
        std::path::PathBuf::from(std::env::var_os("SystemRoot").ok_or("Missing SystemRoot.")?)
            .join("System32/curl.exe");
    #[cfg(not(windows))]
    let curl = "curl";
    let output = Command::new(curl)
        .args([
            "-q",
            "-fsS",
            "--connect-timeout",
            "3",
            "--max-time",
            "5",
            "--max-filesize",
            "1048576",
            "--proto",
            "=https",
        ])
        .arg(format!("https://{host}/api/v3/{path}"))
        .output()
        .map_err(|_| "Install system curl for Binance public data.")?;
    if !output.status.success() {
        return Err("Binance public data unavailable. Retry or use replay.");
    }
    serde_json::from_slice(&output.stdout).map_err(|_| "Invalid JSON from Binance.")
}

fn number(v: &Value) -> Result<f64> {
    v.as_str()
        .and_then(|s| s.parse::<f64>().ok())
        .filter(|v| v.is_finite())
        .ok_or("Invalid Binance price or volume.")
}

fn parse(rows: &Value, ticker: &Value, count: usize, received: u64) -> Result<Value> {
    let rows = rows
        .as_array()
        .filter(|r| r.len() == count)
        .ok_or("Incomplete Binance series.")?;
    let current = received / MINUTE * MINUTE;
    let start = current
        .checked_sub(count as u64 * MINUTE)
        .ok_or("Check the system clock.")?;
    let mut candles = Vec::with_capacity(count);
    for (i, r) in rows.iter().enumerate() {
        let t = start + i as u64 * MINUTE;
        if r[0].as_u64() != Some(t) || r[6].as_u64() != Some(t + MINUTE - 1) {
            return Err("Stale or incomplete one-minute Binance candles. Retry.");
        }
        let (o, h, l, c, v) = (
            number(&r[1])?,
            number(&r[2])?,
            number(&r[3])?,
            number(&r[4])?,
            number(&r[5])?,
        );
        if l <= 0. || o < l || c < l || h < o || h < c || v < 0. {
            return Err("Invalid Binance OHLCV.");
        }
        candles.push(json!([t, o, h, l, c, v]));
    }
    let price = number(&ticker["price"])?;
    if ticker["symbol"] != "BTCUSDT" || price <= 0. {
        return Err("Invalid BTCUSDT ticker.");
    }
    Ok(
        json!({"symbol":"BTCUSDT","interval":"1m","candles":candles,"price":price,"received_ms":received}),
    )
}

fn fetch(host: &str, count: usize) -> Result<Value> {
    let end = (now()? / MINUTE * MINUTE)
        .checked_sub(1)
        .ok_or("Check the system clock.")?;
    let rows = get(
        host,
        &format!("klines?symbol=BTCUSDT&interval=1m&limit={count}&endTime={end}"),
    )?;
    let ticker = get(host, "ticker/price?symbol=BTCUSDT")?;
    parse(&rows, &ticker, count, now()?)
}

pub fn call(request: &str) -> Value {
    let result = serde_json::from_str::<Value>(request)
        .map_err(|_| "Invalid JSON.")
        .and_then(|r| limit(r["params"].get("arguments")))
        .and_then(|count| fetch(HOSTS[0], count).or_else(|_| fetch(HOSTS[1], count)));
    match result {
        Ok(data) => {
            json!({"structuredContent":data,"content":[{"type":"text","text":data.to_string()}]})
        }
        Err(message) => json!({"isError":true,"content":[{"type":"text","text":message}]}),
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn public_fixed_parameters() {
        assert_eq!(limit(None), Ok(60));
        assert_eq!(limit(Some(&json!({"limit":1000}))), Ok(1000));
        for bad in [
            json!({"limit":0}),
            json!({"limit":1001}),
            json!({"limit":"3"}),
            json!({"url":"other"}),
        ] {
            assert!(limit(Some(&bad)).is_err());
        }
    }
    #[test]
    fn only_complete_closed_candles() {
        let rows = json!([[60000, "20", "23", "19", "21", "0", 119999]]);
        let ticker = json!({"price":"21","symbol":"BTCUSDT"});
        assert_eq!(
            parse(&rows, &ticker, 1, 120001).unwrap()["candles"][0][4],
            21.
        );
        for t in [119999, 180000] {
            assert!(parse(&rows, &ticker, 1, t).is_err());
        }
        assert!(parse(&rows, &ticker, 2, 120001).is_err());
        let mut malformed = rows.clone();
        malformed[0][4] = json!("24");
        assert!(parse(&malformed, &ticker, 1, 120001).is_err());
    }
}
