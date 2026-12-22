"""Run from the repository root with python -m unittest lab.test_chart."""

import io
import re
import unittest
from unittest.mock import patch

if __package__:
    from . import chart
else:
    import chart


def sample():
    return {
        "candles": [[i * 60_000, 45001, 45005, 44998, 45003 - i, 4] for i in range(6)],
        "received_ms": 360_000,
        "price": 45003,
    }


class TestChart(unittest.TestCase):
    def test_color_and_ohlc(self):
        with patch("sys.stdout", io.StringIO()):
            s = chart.render(sample(), width=90, color=True)
        self.assertIn("\033[92m", s)
        self.assertIn("\033[91m", s)
        self.assertIn("45,005.00", s)
        self.assertIn("44,998.00", s)
        self.assertIn("07:06:00 VN", s)
        body = s.splitlines()[2:-2]
        self.assertIn("█", "".join(body))
        self.assertIn("░", "".join(body))
        self.assertIn("─", "".join(body))
        self.assertIn("│", "".join(body))

    def test_widths(self):
        with patch("sys.stdout", io.StringIO()):
            for width in range(19, 141):
                for color in (False, True):
                    for s in (
                        chart.render(sample(), width=width, color=color),
                        chart.forecast(
                            sample(),
                            1440,
                            45005,
                            low=45002,
                            high=45008,
                            width=width,
                            color=color,
                        ),
                    ):
                        if not color:
                            self.assertNotIn("\033", s)
                        for line in s.splitlines():
                            self.assertLessEqual(
                                len(re.sub(r"\033\[[0-9;]+m", "", line)), width, line
                            )

    def test_projected_candles(self):
        path = [(1, 45004, 45000, 45006), (2, 45001, 44997, 45005)]
        for width in (35, 80, 120):
            s = chart.forecast(
                sample(),
                2,
                45001,
                low=44997,
                high=45005,
                estimates=path,
                width=width,
                color=True,
            )
            for line in s.splitlines():
                self.assertLessEqual(len(re.sub(r"\033\[[0-9;]+m", "", line)), width)
        self.assertIn("38;5;208", s)
        self.assertIn("Q25", s)

    def test_forecast(self):
        s = chart.forecast(sample(), 5, 45100, low=45060, high=45140, width=80)
        for x in ("07:11 VN", "45,100.00", "45,060.00", "45,140.00"):
            self.assertIn(x, s)
        with self.assertRaises(ValueError):
            chart.forecast(sample(), 5, 45100, low=45140, high=45060)

    def test_redirect(self):
        with patch("sys.stdout", io.StringIO()) as out:
            chart.live(lambda _: sample())
        self.assertEqual(out.getvalue().count("BTCUSDT"), 1)
        self.assertNotIn("\033", out.getvalue())

    def test_refresh_and_cleanup(self):
        frames = iter([sample(), sample()])
        with (
            patch("sys.stdout", io.StringIO()) as out,
            patch.object(chart, "_vt", return_value=True),
            patch.object(chart, "_wait", side_effect=[False, KeyboardInterrupt]),
        ):
            out.isatty = lambda: True
            chart.live(lambda _: next(frames))
        self.assertEqual(out.getvalue().count("BTCUSDT"), 2)
        self.assertTrue(out.getvalue().endswith("\033[?25h\033[?1049l"))
        with self.assertRaises(ValueError):
            chart.live(lambda _: sample(), 0)

    def test_paper_overlay(self):
        import json
        from pathlib import Path
        from tempfile import TemporaryDirectory

        from lab.desk import paper_view

        with TemporaryDirectory() as tmp:
            home = Path(tmp)
            status = paper_view(home, "demo")
            self.assertIn("Chưa mở", status(sample()))
            p = home / "paper-live" / "demo.json"
            p.parent.mkdir()
            p.write_text(json.dumps({"open": {"side": "long", "price": 45003}}))
            self.assertIn("-0.2200", status(sample()))
            self.assertIn("+", status(dict(sample(), price=46000)))
            with patch("sys.stdout", io.StringIO()) as out:
                chart.live(lambda _: sample(), 3, status)
            self.assertIn("PAPER LONG", out.getvalue())
            self.assertIn("Chưa mở", paper_view(home, "other")(sample()))

    def test_snapshot_is_read_only_and_rejects_stale_data(self):
        from unittest.mock import Mock

        from lab import desk

        tools = Mock()
        tools.call.return_value = sample()
        with patch.object(desk.time, "time", return_value=360):
            self.assertEqual(desk.fetch(tools, 6)["price"], 45003)
        tools.call.assert_called_once_with("btc_candles", limit=6)
        with (
            patch.object(desk.time, "time", return_value=400),
            patch.object(desk.time, "sleep"),
            self.assertRaises(ValueError),
        ):
            desk.fetch(tools, 6)
        self.assertEqual(tools.close.call_count, 2)
