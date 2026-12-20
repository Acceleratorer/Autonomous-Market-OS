from datetime import UTC, datetime, timedelta
from types import SimpleNamespace

import pytest

from market_os import cli_live as live


def bars(end):
    return [
        SimpleNamespace(
            open_time=(end - timedelta(minutes=i + 1)).isoformat(),
            close_time=(end - timedelta(minutes=i)).isoformat(),
            close=100 - i,
        )
        for i in reversed(range(31))
    ]


def test_forecast_uses_closed_anchor():
    stamp = datetime.now(UTC)
    model = {
        "train": 99,
        "groups": {
            "1": {
                "up": 48,
                "n": 50,
                "blocks": [50, 47, 49],
                "returns": [[-0.01, 0, 0.02]] * 5,
            }
        },
    }
    stats = live.forecast(bars(stamp), model, stamp)
    assert stats["target"] == (stamp + timedelta(minutes=5)).isoformat()
    assert stats["points"][-1] == [99, 100, 102]
    assert stats["up_pct"] == 48
    assert len(stats["history"]) == 20
    assert "48.00%" in live.describe(stats)
    for offset in [-90, 2]:
        with pytest.raises(ValueError):
            live.forecast(bars(stamp + timedelta(seconds=offset)), model, stamp)
    bad = bars(stamp)
    bad[3].open_time = bad[1].close_time
    with pytest.raises(ValueError):
        live.forecast(bad, model, stamp)


class FakeFeed:
    price = 100
    age = 0

    def ticker(self, max_attempts):
        return SimpleNamespace(
            symbol="BTCUSDT",
            price=str(self.price),
            received_at=(live.now() - timedelta(seconds=self.age)).isoformat(),
        ), 1


@pytest.mark.parametrize(("side", "price"), [("long", 101), ("short", 99)])
def test_round_trip(tmp_path, side, price):
    feed = FakeFeed()

    def call(action, **kw):
        return live.run(tmp_path, "demo", action, adapter=feed, **kw)[1]

    assert "preview" in call("paper", side=side, preview=True)
    assert not call("pnl")
    assert not call("paper", side=side)["live_order_submitted"]
    assert not call("paper", side=side)
    assert not live.run(tmp_path, "other", "pnl", adapter=feed)[1]
    assert call("pnl")["valuation"]["pnl"] == pytest.approx(-0.22, abs=0.0001)
    feed.age = 60
    with pytest.raises(ValueError):
        call("close")
    feed.age = 0
    feed.price = price
    val = call("close")["valuation"]
    assert val["closed"] and 0.77 < val["pnl"] < 0.79
    assert not call("pnl")
