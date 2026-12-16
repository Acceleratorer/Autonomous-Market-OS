"""Exercise the installed Rust command outside a checkout, without credentials."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def main(binary: Path) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, LOCALAPPDATA=tmp, MARKET_OS_COLOR="0")
        for key in ("MARKET_OS_ROOT", "MARKET_OS_AVATAR_GIF", "MARKET_OS_NO_AVATAR"):
            env.pop(key, None)

        def run(text: str, *args: str) -> str:
            return subprocess.run(
                [str(binary), *args], input=text, encoding="utf-8", cwd=tmp,
                capture_output=True, env=env, check=True, timeout=30,
            ).stdout

        state = Path(tmp) / "market-os" / "ai-demo"
        answer = run("Phiên trước lời hay lỗ?\n/sources\n/paper nope\n--paper-trade long\n/quit\n")
        assert "998,51" in answer and "bundled://" in answer
        assert "agent-demo-" not in answer and "\x1b" not in answer
        assert not (state / "chart-events.jsonl").exists()
        answer = run("/paper long\n/trace\nrui ro khi long BTC\nLệnh gần nhất?\n/quit\n")
        assert "5x" in answer and "simulate_paper_position" in answer
        assert "gần nhất trong phiên này là long BTC" in answer
        events = (state / "chart-events.jsonl").read_text(encoding="utf-8").splitlines()
        assert len(events) == 1 and json.loads(events[0])["live_order_submitted"] is False
        for path in state.glob("*.jsonl"):
            for line in path.read_text(encoding="utf-8").splitlines():
                json.loads(line)
        request = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {
            "name": "search_market_research", "arguments": {"query": "Độ chính xác BTC?"}
        }}
        response = json.loads(run(json.dumps(request, ensure_ascii=False) + "\n", "mcp"))
        assert response["result"]["structuredContent"]["hits"][0]["id"] == "B2"
        env["MARKET_OS_COLOR"] = "1"
        intro = run("/quit\n")
        assert intro.count("\x1b[H") > 1 and "\x1b[38;2;" in intro
        assert "\x1b[?1049l" in intro and "Market OS" in intro
        env["MARKET_OS_NO_AVATAR"] = "1"
        assert "\x1b[38;2;" not in run("/quit\n")
        print("Installed CLI passed Vietnamese chat, paper, trace, MCP and GIF checks.")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
