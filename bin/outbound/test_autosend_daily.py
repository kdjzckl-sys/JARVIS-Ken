"""Tests for autosend_daily: window, cap clock, kill conditions, queue pick.
Synthetic data only."""
import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import autosend_daily as d  # noqa: E402

UTC = dt.timezone.utc


class Window(unittest.TestCase):
    def test_tuesday_morning_et_is_open(self):
        self.assertTrue(d.in_window(dt.datetime(2026, 10, 27, 14, 0, tzinfo=UTC)))   # 10:00 EDT Tue

    def test_after_1730_et_closed(self):
        self.assertFalse(d.in_window(dt.datetime(2026, 10, 27, 21, 45, tzinfo=UTC)))  # 17:45 EDT

    def test_friday_closed(self):
        self.assertFalse(d.in_window(dt.datetime(2026, 10, 30, 14, 0, tzinfo=UTC)))

    def test_after_dst_ends_uses_est(self):
        # Mon 2026-11-02 13:45 UTC = 08:45 EST (open); 13:15 UTC = 08:15 EST (closed)
        self.assertTrue(d.in_window(dt.datetime(2026, 11, 2, 13, 45, tzinfo=UTC)))
        self.assertFalse(d.in_window(dt.datetime(2026, 11, 2, 13, 15, tzinfo=UTC)))


class Cap(unittest.TestCase):
    def test_counts_transport_records_today_by_utc_day(self):
        rows = [{"decision": "SENT", "to": "a@x.example", "ts": "2026-10-27T15:00:00+00:00"},
                {"decision": "CLICKING", "to": "a@x.example", "ts": "2026-10-27T15:00:00+00:00"},
                {"decision": "UNCONFIRMED", "to": "b@x.example", "ts": "2026-10-27T15:05:00+00:00"},
                {"decision": "ALLOW", "to": "c@x.example", "ts": "2026-10-27T15:05:00+00:00"},
                {"decision": "SENT", "to": "d@x.example", "ts": "2026-10-26T15:05:00+00:00"}]
        self.assertEqual(d.cap_used_today(rows, dt.datetime(2026, 10, 27, 18, 0, tzinfo=UTC)), 2)


class Kill(unittest.TestCase):
    def sent(self, n):
        return {f"p{i}@x.example" for i in range(n)}

    def test_clean(self):
        self.assertEqual(d.kill_reason(self.sent(50), "", 1), "")

    def test_bounce_rate_over_3_percent(self):
        supp = "p1@x.example  # bounced 2026-10-27 (mail-triage th=1)\np2@x.example # bounced\n"
        self.assertIn("hard-bounce", d.kill_reason(self.sent(50), supp, 1))   # 2/50 = 4%

    def test_bounce_rate_at_3_percent_holds(self):
        supp = "p1@x.example # bounced\n"
        self.assertEqual(d.kill_reason(self.sent(40), supp, 1), "")          # 1/40 = 2.5%

    def test_opt_out_is_not_a_bounce(self):
        supp = "p1@x.example  # opt-out reply 2026-10-27\np2@x.example # opt-out\n"
        self.assertEqual(d.kill_reason(self.sent(50), supp, 1), "")

    def test_bounce_of_unsent_address_ignored(self):
        self.assertEqual(d.kill_reason(self.sent(10), "zz@y.example # bounced\n", 0), "")

    def test_zero_replies_after_200(self):
        self.assertIn("0 replies", d.kill_reason(self.sent(200), "", 0))
        self.assertEqual(d.kill_reason(self.sent(199), "", 0), "")


class Pick(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=str(d.REPO / "runtime"))
        self.root = Path(self.tmp.name)
        self.old_repo = d.REPO

    def tearDown(self):
        self.tmp.cleanup()

    def make(self, name, tos, hold=False):
        folder = self.root / name
        folder.mkdir()
        (folder / "outbox.json").write_text(json.dumps({"messages": [{"to": t} for t in tos]}), encoding="utf-8")
        if hold:
            (folder / "DO-NOT-SEND.md").write_text("held", encoding="utf-8")
        return str((folder / "outbox.json").relative_to(d.REPO))

    def test_picks_first_with_eligible(self):
        a = self.make("a", ["x@a.example"])
        b = self.make("b", ["y@b.example"])
        p, notes = d.pick_outbox([a, b], {"x@a.example"}, set())
        self.assertEqual(p, (d.REPO / b).resolve())
        self.assertTrue(notes[0].endswith("exhausted"))

    def test_held_batch_never_picked(self):
        a = self.make("a", ["x@a.example"], hold=True)
        p, notes = d.pick_outbox([a], set(), set())
        self.assertIsNone(p)
        self.assertIn("DO-NOT-SEND", notes[0])

    def test_suppressed_counts_as_ineligible(self):
        a = self.make("a", ["x@a.example"])
        self.assertIsNone(d.pick_outbox([a], set(), {"x@a.example"})[0])

    def test_path_outside_repo_refused(self):
        p, notes = d.pick_outbox(["../../outside.json"], set(), set())
        self.assertIsNone(p)
        self.assertIn("outside", notes[0])


if __name__ == "__main__":
    unittest.main()
