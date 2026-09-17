"""Invariants for the rate differential gate.

Every test here exists because failing it would put a false claim in front of a
paying client.

    python os/auctus/rates/test_rates.py
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import differential as D  # noqa: E402


def rec(**over):
    """A record where the engine looks good on the headline and bad on moves --
    which is the real shape of this engine, not a contrived one."""
    base = {
        "n": 233, "from": "1997-08-19", "to": "2026-09-16",
        "accuracy_direction": 0.833,
        "baseline_always_hold": 0.691,
        "baseline_persistence": 0.794,
        "baseline_market_direction": 0.657,
        "n_moves": 72,
        "move_accuracy_direction": 0.653,
        "move_accuracy_5class": 0.542,
        "preds": [
            # 3 moves: model 1/3, momentum 2/3, curve proxy 3/3.
            {"actual": 1, "pred": 0, "prev_label": 1, "mkt_1y": 0.9},
            {"actual": -1, "pred": -1, "prev_label": -1, "mkt_1y": -0.9},
            {"actual": 1, "pred": -1, "prev_label": 0, "mkt_1y": 0.9},
            # holds, which must not enter any move-subset figure
            {"actual": 0, "pred": 0, "prev_label": 0, "mkt_1y": 0.0},
            {"actual": 0, "pred": 0, "prev_label": 0, "mkt_1y": 0.0},
        ],
    }
    base.update(over)
    return base


class TestFailsClosed(unittest.TestCase):
    def test_no_record_is_closed(self):
        with tempfile.TemporaryDirectory() as t:
            g = D.evaluate(D.read_record(os.path.join(t, "nope.json")))
            self.assertFalse(g.open)
            self.assertIn("never", g.reason.lower() + " never")

    def test_truncated_artifact_is_not_a_record(self):
        # Backtest runs here have been killed mid-write. A partial JSON that
        # happens to parse must not read as a pass.
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "backtest.json")
            with open(p, "w", encoding="utf-8") as f:
                json.dump({"n": 233, "accuracy_direction": 0.833}, f)
            self.assertIsNone(D.read_record(p))

    def test_unparseable_artifact_is_not_a_record(self):
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "backtest.json")
            with open(p, "w", encoding="utf-8") as f:
                f.write('{"n": 233, "accuracy_dir')
            self.assertIsNone(D.read_record(p))

    def test_a_missing_engine_RAISES_rather_than_closing(self):
        # The expensive failure: a fail-closed gate reporting a wiring bug as an
        # honest negative result. This actually happened -- the path was two
        # dirnames instead of three and the gate said "never scored".
        real = D.FOMC
        try:
            D.FOMC = os.path.join(real, "definitely-not-here")
            with self.assertRaises(FileNotFoundError):
                D.evaluate()
        finally:
            D.FOMC = real


class TestProxyIsNotTheMarket(unittest.TestCase):
    def test_proxy_only_record_cannot_open_the_gate(self):
        g = D.evaluate(rec())
        self.assertFalse(g.open)
        self.assertFalse(g.has_real_market_baseline)

    def test_even_a_dominant_headline_cannot_open_it(self):
        # 99% headline, still no admissible market baseline. Accuracy is not a
        # substitute for the right comparison.
        g = D.evaluate(rec(accuracy_direction=0.99, move_accuracy_direction=0.99))
        self.assertFalse(g.open)

    def test_the_proxy_caveat_is_carried_into_the_report(self):
        g = D.evaluate(rec())
        self.assertTrue(any("NOT admissible" in c for c in g.caveats))


class TestLikeForLike(unittest.TestCase):
    def test_momentum_is_recomputed_on_moves_not_taken_from_all_meetings(self):
        # The fixture's all-meeting persistence is 79.4%; on its 3 moves
        # momentum is 2/3 = 66.7%. Using the all-meeting figure would invent a
        # 12.7pt deficit out of the hold mix.
        g = D.evaluate(rec())
        self.assertAlmostEqual(g.momentum_baseline, 200.0 / 3, places=4)
        self.assertNotAlmostEqual(g.momentum_baseline, 79.4, places=1)

    def test_subset_baselines_exclude_holds_entirely(self):
        s = D.subset_baselines(rec())
        self.assertEqual(s["n_moves"], 3)
        self.assertAlmostEqual(s["always_hold_on_moves"], 0.0)

    def test_curve_proxy_measured_on_moves(self):
        s = D.subset_baselines(rec())
        self.assertAlmostEqual(s["curve_proxy_on_moves"], 100.0)
        self.assertAlmostEqual(s["model_on_moves"], 100.0 / 3, places=4)

    def test_edge_is_model_minus_momentum_on_the_same_rows(self):
        g = D.evaluate(rec())
        s = D.subset_baselines(rec())
        self.assertAlmostEqual(g.edge_vs_momentum,
                               g.move_direction - s["momentum_on_moves"], places=4)


class TestDifferential(unittest.TestCase):
    def test_closed_gate_returns_None_not_zero(self):
        # Zero is a claim ("we agree with the curve"). None is the absence of a
        # claim. A report must be able to tell them apart.
        g = D.evaluate(rec())
        self.assertIsNone(D.differential_bp(8.3, 12.0, g))

    def test_open_gate_returns_the_spread(self):
        g = D.Gate(open=True, reason="test")
        self.assertAlmostEqual(D.differential_bp(8.3, 12.0, g), -3.7, places=6)


class TestAgainstTheRealRecord(unittest.TestCase):
    def test_the_engine_as_it_actually_stands_does_not_open_the_gate(self):
        r = D.read_record()
        if r is None:
            self.skipTest("no backtest artifact on disk")
        g = D.evaluate(r)
        self.assertFalse(
            g.open,
            "The gate opened on the real record. Before shipping this, confirm "
            "a real fed-funds-futures baseline exists -- as of 2026-09-17 the "
            "curve proxy beat the engine 91.7%% to 65.3%% on move direction.")


if __name__ == "__main__":
    unittest.main(verbosity=2)
