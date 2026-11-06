"""Tests for preflight.decide(). Class C.  py -3 -I -m unittest os/forge/bench/test_preflight.py  (or run the file)"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import preflight as pf  # noqa: E402

FLOOR = 1500


class Decide(unittest.TestCase):
    def test_hold_below_ram_floor(self):
        v, c, r = pf.decide(1200, FLOOR, 70, 9000, 300)
        self.assertEqual((v, c), ("HOLD", 0))
        self.assertIn("floor", r[0])

    def test_hold_on_danger_commit(self):
        self.assertEqual(pf.decide(5000, FLOOR, 93.0, 9000, 300)[:2], ("HOLD", 0))

    def test_hold_on_full_disk(self):
        self.assertEqual(pf.decide(5000, FLOOR, 70, 500, 300)[:2], ("HOLD", 0))

    def test_go_four_with_headroom(self):
        self.assertEqual(pf.decide(4000, FLOOR, 75, 9000, 300)[:2], ("GO", 4))

    def test_go_two_mid_headroom(self):
        self.assertEqual(pf.decide(2200, FLOOR, 84, 4000, 300)[:2], ("GO", 2))

    def test_go_one_at_warn_commit(self):
        v, c, r = pf.decide(4000, FLOOR, 89, 9000, 300)
        self.assertEqual((v, c), ("GO", 1))
        self.assertTrue(any("catchup" in x for x in r))

    def test_degraded_when_cockpit_slow(self):
        v, c, r = pf.decide(4000, FLOOR, 75, 9000, 20600)   # the 2026-11-06 reading
        self.assertEqual((v, c), ("DEGRADED", 1))
        self.assertTrue(any("SLO" in x for x in r))

    def test_degraded_when_cockpit_silent(self):
        self.assertEqual(pf.decide(4000, FLOOR, 75, 9000, -1)[:2], ("DEGRADED", 1))

    def test_not_probed_never_degrades(self):
        self.assertEqual(pf.decide(4000, FLOOR, 75, 9000, None)[:2], ("GO", 4))

    def test_hold_outranks_slow_cockpit(self):
        self.assertEqual(pf.decide(900, FLOOR, 75, 9000, 20600)[0], "HOLD")


if __name__ == "__main__":
    unittest.main()
