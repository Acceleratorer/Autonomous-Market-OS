import unittest
from datetime import UTC, datetime
from unittest.mock import patch

try:
    import numpy as np
except ImportError:
    raise unittest.SkipTest("Install the b3 extra to test ridge forecasts")

if __package__:
    from . import b3, backtest
else:
    import b3
    import backtest


class TestB3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        n = 160000
        t = b3.START + (np.arange(n) - (n - 210)) * b3.MIN
        price = 100 + np.sin(np.arange(n) / 20)
        cls.bars = np.column_stack([t, price, price + 1, price - 1, price, np.ones(n)])
        cls.addClassCleanup(b3.history.cache_clear)
        cls.addClassCleanup(b3.fit.cache_clear)
        b3.fit.cache_clear()
        b3.history.cache_clear()
        with patch.object(b3.np, "loadtxt", return_value=cls.bars):
            b3.history()
        cls.start = int(np.searchsorted(cls.bars[:, 0], b3.START))

    def test_features_and_time(self):
        j = self.start
        before = self.bars[j - 121 : j]
        whole = b3.features(self.bars[j - 500 : j + 15])
        np.testing.assert_allclose(whole[-16], b3.features(before)[-1], atol=1e-12)
        self.assertLess(self.bars[j - 2, 0] + b3.MIN, b3.START)
        self.assertEqual(len(b3.history()[1]), j - b3.WARM - 1)
        with self.assertRaises(ValueError):
            b3.forecast(self.bars[: j - 1])
        with self.assertRaises(ValueError):
            b3.forecast(np.delete(self.bars[-122:], 12, 0))

    def test_rolling_window(self):
        from lab import walk_forward as wf

        row = wf.evaluate_window(self.bars[: wf.WINDOW], 1)
        self.assertEqual((row["train"], row["validation"]), (149659, 10000))
        self.assertEqual(row["last"], wf.local(b3.START - 6 * b3.MIN))
        self.assertAlmostEqual(row["brier"], b3.fit(5)[-1])
        with self.assertRaises(ValueError):
            wf.evaluate_window(self.bars[1 : wf.WINDOW + 1], 1)

    def test_minutes(self):
        for h in [1, 5, 15, 60, 90, 120, 1440]:
            d = b3.forecast(self.bars[-121:].tolist(), h)
            self.assertEqual(
                d["train_size"], self.start - 1 - b3.WARM - b3.VALID - 2 * h
            )
            self.assertGreater(d["train_size"], 100000)
            self.assertLess(d["q25"], d["q75"])
            self.assertTrue(0 <= d["up_pct"] <= 100)
            self.assertTrue(0 <= d["brier"] <= 1)
        for h in [0, -1, True, 2.5, 1441]:
            with self.assertRaises(ValueError):
                b3.forecast(self.bars, h)

    def test_filter(self):
        for p, est, action in [
            (51, 100.22, "WAIT"),
            (51, 100.23, "LONG"),
            (49, 99.79, "WAIT"),
            (49, 99.78, "SHORT"),
            (49, 101, "WAIT"),
            (51, 99, "WAIT"),
        ]:
            self.assertEqual(b3.decision(p, est, 100)[0], action)

    def test_pairing(self):
        def iso(t):
            return datetime.fromtimestamp(t / 1000, UTC).isoformat()

        records = []
        for i in range(42):
            t = b3.START + 5 * i * b3.MIN
            j = self.start + 5 * i
            a, b = self.bars[j - 1, 4], self.bars[j + 4, 4]
            records.append(
                {
                    "mode": "LIVE" if i < 34 else "REPLAY",
                    "start": iso(t),
                    "target": iso(t + 5 * b3.MIN),
                    "received": iso(t),
                    "recorded": iso(t),
                    "exit_received": iso(t + 5 * b3.MIN),
                    "price": a,
                    "anchor": a,
                    "exit": b,
                    "target_close": b,
                    "up_pct": 49,
                    "quartiles": [a, a, a],
                }
            )
        rows = backtest.pair(self.bars, records)
        self.assertEqual(len(rows), 84)
        summary = list(backtest.summarize(rows))
        self.assertEqual([r["windows"] for r in summary], [34] * 4 + [8] * 4)
        self.assertEqual(summary[1]["win_pct"], "N/A")
        records[0]["recorded"] = records[0]["target"]
        with self.assertRaises(ValueError):
            backtest.pair(self.bars, records)

    def test_download_preserves_files(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory

        from lab import download

        with TemporaryDirectory() as folder:
            path = Path(folder) / "bars.csv"
            with patch.object(download, "page", side_effect=OSError("offline")):
                with self.assertRaises(OSError):
                    download.download(path)
                self.assertEqual(list(path.parent.iterdir()), [])
                path.write_text("keep", encoding="utf8")
                with self.assertRaises(FileExistsError):
                    download.download(path)
                self.assertEqual(path.read_text(encoding="utf8"), "keep")
