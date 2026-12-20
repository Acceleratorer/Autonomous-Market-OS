"""Exercise the installed Rust command outside a checkout, without credentials."""

import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def main(binary: Path) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, LOCALAPPDATA=tmp, MARKET_OS_COLOR="0")
        for key in ("MARKET_OS_ROOT", "MARKET_OS_AVATAR_GIF", "MARKET_OS_NO_AVATAR",
                    "MARKET_OS_NO_MOTION", "MARKET_OS_MINIRAG_PYTHON", "TYPESAFE_API_KEY"):
            env.pop(key, None)

        if binary.name not in ("market", "market.exe") or not binary.is_file():
            raise ValueError("expected the installed market executable")

        def run(text: str, *, mcp: bool = False) -> str:
            opts = dict(executable=str(binary), input=text, encoding="utf-8", cwd=tmp,
                        capture_output=True, env=env, check=True, timeout=30)
            if mcp:
                return subprocess.run(["market", "mcp"], **opts).stdout
            return subprocess.run(["market"], **opts).stdout

        state = Path(tmp) / "market-os" / "ai-demo"
        # A checkout-shaped working directory is not consent to run Python.
        (Path(tmp) / "README.md").touch()
        fixture = Path(tmp) / "market_os/tests/fixtures/btc_paper/replay.json"
        fixture.parent.mkdir(parents=True)
        fixture.touch()
        evaluation = subprocess.run([str(binary), "eval"], cwd=tmp, capture_output=True,
                                    env=env, text=True, encoding="utf-8", check=True, timeout=30).stdout
        assert "Top-1  100.0% (9/9)" in evaluation
        assert "Top-3  100.0% (9/9)" in evaluation
        assert "Answerability accuracy  100.0% (12/12)" in evaluation
        assert "Out-of-scope rejection  100.0% (3/3)" in evaluation
        holdout = json.loads(subprocess.run(
            [str(binary), "eval", "--holdout", "--json"], cwd=tmp, capture_output=True,
            env=env, text=True, encoding="utf-8", check=True, timeout=30,
        ).stdout)
        assert holdout["holdout"] and len(holdout["rows"]) == 40
        assert holdout["api_attempts"] == holdout["rag_queries"] == holdout["fallbacks"] == 0
        assert holdout["metrics"] == [
            ["Top-1", 21, 28], ["Top-3", 23, 28],
            ["Out-of-scope rejection", 8, 12], ["Answerability accuracy", 34, 40],
        ]
        answer = run("Phiên trước lời hay lỗ?\n/sources\n/paper nope\n--paper-trade long\n/quit\n")
        assert "998,51" in answer and "bundled://" in answer
        assert "agent-demo-" not in answer and "\x1b" not in answer
        assert not (state / "chart-events.jsonl").exists()
        offline = run("/ai on\n/status\nGiá BTC hôm nay?\n/trace\n/quit\n")
        assert "market setup" in offline and "Ngoại tuyến" in offline
        assert "Keyword" in offline and "Rust" in offline and "Abstain" in offline
        assert "get_market_snapshot" not in offline
        snapshot = json.loads((state / "context.json").read_text(encoding="utf-8"))
        assert snapshot["llm"] == "offline" and not snapshot["rag_citations"]
        trace = run("53,49% có ý nghĩa gì?\n/trace\n/trace\n/status\n/quit\n")
        assert trace.count("Execution trace") == 2
        assert trace.count("run_baseline_evaluation") == 2
        assert "BASELINE" in trace and "Grounded template" in trace
        assert "Live orders" in trace and "Disabled" in trace and tmp not in trace
        latencies = [line.split()[-2] for line in trace.splitlines() if "Latency" in line]
        assert len(latencies) == 2 and latencies[0] == latencies[1] and float(latencies[0]) >= 0
        snapshot = json.loads((state / "context.json").read_text(encoding="utf-8"))
        assert trace.count(snapshot["context_version"]) == 2
        # Oversized input must stay local, even with an optional runtime configured.
        env["MARKET_OS_MINIRAG_PYTHON"] = sys.executable
        fallback = run("/rag on\nbaseline " + "a" * 2050 + "\n/trace\n/status\n/quit\n")
        env.pop("MARKET_OS_MINIRAG_PYTHON")
        assert "Fallback" in fallback and "quá dài" in fallback
        assert "MiniRAG" in fallback and "Keyword" in fallback and "Rust + Python" in fallback
        answer = run("/paper long\n/trace\n/trace\nrui ro khi long BTC\nLệnh gần nhất?\n/quit\n")
        assert answer.count("Local paper event") == 2
        assert "5x" in answer and "simulate_paper_position" in answer
        assert "gần nhất trong phiên này là long BTC" in answer
        assert "bảng giá trực tiếp" in run("What is the current price of BTC?\n/quit\n")
        assert "998,51" not in run("Đòn bẩy?\nSao lại thế?\n/quit\n")
        # Simulate interruption before context publication and verify next-turn recovery.
        logs = [state / name for name in ("memory.jsonl", "catalog.jsonl", "mcp-trace.jsonl", "chart-events.jsonl")]
        (state / ".pending").write_text("unfinished\n" + "".join(f"{p.stat().st_size}\n" for p in logs), encoding="utf-8")
        with logs[-1].open("ab") as stream:
            stream.write(b"interrupted")
        run("BTC\n/quit\n")
        assert not (state / ".pending").exists()
        events = (state / "chart-events.jsonl").read_text(encoding="utf-8").splitlines()
        assert len(events) == 1 and json.loads(events[0])["live_order_submitted"] is False
        for path in state.glob("*.jsonl"):
            for line in path.read_text(encoding="utf-8").splitlines():
                json.loads(line)
        request = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {
            "name": "search_market_research", "arguments": {"query": "Độ chính xác BTC?"}
        }}
        response = json.loads(run(json.dumps(request, ensure_ascii=False) + "\n", mcp=True))
        assert response["result"]["structuredContent"]["hits"][0]["id"] == "B2"
        env["MARKET_OS_COLOR"] = "1"
        env["COLUMNS"] = "100"
        intro = run("/quit\n")
        # Piped stdin/stdout intentionally render a still portrait. The Rust
        # idle_wraps_to_first_frame_without_scrolling test covers animated updates.
        assert "\x1b[48;2;" in intro and not re.search(r"\x1b\[\d+A", intro)
        assert "\x1b[?1049" not in intro and "Market OS" in intro and "Femme" in intro
        env["MARKET_OS_NO_MOTION"] = "1"
        still = run("/quit\n")
        assert still == intro
        env["COLUMNS"] = "46"
        assert "\x1b[48;2;" not in run("/quit\n")
        env["COLUMNS"] = "100"
        env["MARKET_OS_NO_AVATAR"] = "1"
        assert "\x1b[48;2;" not in run("/quit\n")
        print("Installed CLI passed Vietnamese chat, paper, trace, MCP and GIF checks.")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
