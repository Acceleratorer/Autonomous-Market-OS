"""Regression tests for local conversation, with no online requests or model weights."""

import importlib.util
import json
from pathlib import Path

import pytest

from scripts.prepare_chat_replay import replay

src = Path(__file__).resolve().parents[2] / "apps/cli-rust/src/conversation.py"
spec = importlib.util.spec_from_file_location("conversation", src)
chat = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chat)


def samples():
    return [
        {
            "feature_values": {"log_return_1m": 1},
            "direction": "up" if i % 2 else "down",
            "forward_return": 0.01 if i % 2 else -0.01,
        }
        for i in range(300)
    ]


def test_future_does_not_change_estimate():
    bars = [[i * 60000, None, None, None, 100 + i] for i in range(36)]
    first = replay(bars, samples())
    bars[-1][4] = 90
    second = replay(bars, samples())
    assert first["stats"] == second["stats"]
    assert first["stats"]["up_pct"] == 50
    assert first["paper"]["long"]["pnl"] > 0 > second["paper"]["long"]["pnl"]
    assert first["paper"]["short"]["pnl"] < 0 < second["paper"]["short"]["pnl"]
    bars[-1][4] = 130
    flat = replay(bars, samples())
    assert all(t["pnl"] < 0 for t in flat["paper"].values())
    bars[-1][0] += 60000
    with pytest.raises(ValueError):
        replay(bars, samples())


def test_routes_and_context(tmp_path):
    assert chat.classify("dự đoán giá BTC") == "forecast"
    assert chat.classify("gia btc hom nay") == "live"
    assert chat.classify("đặt lệnh thật") == "unsupported"
    assert chat.classify("tôi yêu bạn") == "chat"
    path = tmp_path / "a.json"
    chat.save(path, list(range(110)))
    assert json.loads(path.read_text()) == list(range(10, 110))


def test_replay_does_not_prompt_with_future_prices():
    def request(_, payload):
        assert "LEAK" not in json.dumps(payload)
        return 200, {"choices": [{"message": {"content": "Giá hiện tại là 123456."}}]}

    result = chat.answer(
        request,
        [{"question": "LEAK", "answer": "LEAK"}],
        "BTC",
        {
            "replay": {"sma5": 1, "sma20": 2, "blocks_pct": [48, 52, 49]},
            "tools": {"bad": "LEAK"},
        },
    )
    assert "123456" not in result and "thấp hơn" in result


@pytest.mark.parametrize(
    ("q", "expected"),
    [
        ("giá BTC hiện tại", "price"),
        ("dự đoán 5 phút tiếp theo", "forecast"),
        ("lệnh vừa rồi", "pnl"),
        ("vừa trade gì", "pnl"),
        ("dự đoán BTC 1 giờ", "forecast"),
        ("dự báo BTC 15p", "forecast"),
        ("dự đoán thời tiết", None),
        ("5p nữa", "forecast"),
        ("long hay short", "forecast"),
        ("mua ETH ngay", None),
        ("đặt lệnh thật BTC", None),
        ("thử long", "forecast"),
        ("/close", "close"),
        ("đóng lệnh", None),
    ],
)
def test_live_route(q, expected):
    assert chat.live_action(q, chat.classify(q), None) == expected


def test_live_jev_abstention_preserves_trace(monkeypatch):
    class Local:
        def __init__(self, exe):
            self.exe = exe

        def call(self, name, query):
            assert name == "search_market_research" and "B2" in query
            return {
                "retrieval": "MiniRAG",
                "hits": [{"id": "B2", "path": "b2.md", "snippet": "B2"}],
            }

        def close(self):
            pass

    monkeypatch.setattr(chat, "Tools", Local)
    monkeypatch.setattr(
        chat,
        "research",
        lambda *_: {
            "router": "Jev",
            "decision": "BASELINE · 44%",
            "hits": [],
            "tools": {},
            "retrieval": "Skipped",
        },
    )
    monkeypatch.setattr(chat, "answer", lambda *_: "ok")
    trace = {"stats": {}, "sources": []}
    assert chat.explain_live(None, Local("market"), trace) == "ok"
    assert trace["sources"] == ["b2.md"]
    assert trace["retrieval"] == "Skipped"
    assert trace["local_lookup"]["retrieval"] == "MiniRAG"


def test_live_preview_follow_up(tmp_path, monkeypatch, capsys):
    from lab import desk

    (tmp_path / "config.json").write_text(
        json.dumps({"live": True, "backend": str(src.parents[3])})
    )
    calls = []

    def predict(tools, minutes):
        calls.append(minutes)
        return "chart", "B3", {"sources": []}

    monkeypatch.setattr(desk, "predict", predict)
    monkeypatch.setattr(desk, "explain", lambda *args: "local")
    chats = tmp_path / "chats"
    chats.mkdir()
    chat.save(
        chats / "main.json",
        [
            {
                "trace": {
                    "kind": "live_paper",
                    "preview": {"side": "long", "price": 100, "at": "now"},
                }
            }
        ],
    )
    prompts = iter(
        [
            "phí bao nhiêu",
            "dự báo BTC 1 giờ",
            "/forecast 15",
            "/forcast 1",
            "/forecast",
            "/forecast 0",
            "/forecast 1441",
            "/forecast -1",
            "/live off",
            "dự báo BTC 1 giờ",
            "/quit",
        ]
    )
    monkeypatch.setattr("builtins.input", lambda _: next(prompts))
    chat.talk(None, chat.Tools("market"), tmp_path)
    out = capsys.readouterr().out
    assert "0,1%" in out and "Phát lại B2 chỉ hỗ trợ 5 phút" in out
    assert calls == [60, 15, 1, 5]
    assert out.count("Chọn từ 1 đến 1440") == 2


def test_replay_without_live_backend(tmp_path, monkeypatch, capsys):
    prompts = iter(
        ["dự đoán BTC ngày mai", "dự đoán BTC 1 giờ", "dự đoán BTC 5 phút", "/quit"]
    )
    monkeypatch.setattr("builtins.input", lambda _: next(prompts))
    monkeypatch.delenv("MARKET_CHAT_LIVE", raising=False)
    chat.talk(None, chat.Tools("market"), tmp_path)
    out = capsys.readouterr().out
    assert out.count("Phát lại B2 chỉ hỗ trợ 5 phút") == 2
    assert "Chưa có dữ liệu phát lại" in out
