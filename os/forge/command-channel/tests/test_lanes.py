"""A3: kill switches, caps from the ledger, kill conditions, fail-closed state."""
from __future__ import annotations

import datetime as dt
import json
import os
import unittest
from pathlib import Path
from unittest import mock

from _util import StateTest, c
from command_channel import lanes, ledger

H = dt.timedelta(hours=1)


def sent(lane, approval_id=None, outcome="SENT", **kw):
    r = {"lane": lane, "channel": c.LANE_CHANNEL[lane], "actor": "t", "recipient": "pat@example.com",
         "text": "x", "trigger": "t", "approved_by": f"policy:{lane}", "approval_id": approval_id,
         "outcome": outcome}
    r.update(kw)
    return ledger.append(r)


class Base(StateTest):
    def setUp(self):
        super().setUp()
        for lane in c.LANES:
            self.enable_lane(lane)
        self.write_lane_config({"linkedin-exec": {"manual_baseline_per_day": 8,
                                                  "baseline_source": "test fixture: 8/day manual average"}})
        self.decisions = self.tmp / "decisions"
        self.decisions.mkdir()
        self._dec = lanes.DECISIONS
        lanes.DECISIONS = self.decisions

    def tearDown(self):
        lanes.DECISIONS = self._dec
        super().tearDown()

    def pings(self):
        d = self.state() / "outbox" / "pings"
        return [json.loads(p.read_text("utf-8")) for p in sorted(d.glob("*.json"))] if d.exists() else []


class TestCheck(Base):
    def test_live_when_clean(self):
        ch = lanes.check("autoreply-email")
        self.assertTrue(ch.allowed, ch.reasons)
        self.assertEqual((ch.count_today, ch.cap), (0, 10))

    def test_unknown_lane(self):
        with self.assertRaises(lanes.LaneError):
            lanes.check("email-blast")

    def test_not_enabled_refuses(self):
        lanes.disable("autoreply-teams", "t")
        ch = lanes.check("autoreply-teams")
        self.assertFalse(ch.allowed)
        self.assertIn("not enabled", ch.reasons[0])

    def test_enable_requires_audit_under_audit_dirs(self):
        stray = self.tmp / "not-an-audit.md"
        stray.write_text("x", "utf-8")
        with self.assertRaises(lanes.LaneError):
            lanes.enable("autoreply-email", str(stray))

    def test_kill_switch_present(self):
        lanes.trip("autoreply-email", "unit")
        ch = lanes.check("autoreply-email")
        self.assertFalse(ch.allowed)
        self.assertEqual(ch.mode, "drafts-only")
        self.assertEqual(lanes.check("linkedin-exec").allowed, True)

    def test_unreadable_kill_state_is_killed(self):
        real = os.stat

        def deny(p, *a, **k):
            if str(p).endswith(".kill"):
                raise PermissionError("denied")
            return real(p, *a, **k)
        with mock.patch.object(lanes.os, "stat", deny):
            ch = lanes.check("autoreply-email")
        self.assertFalse(ch.allowed)
        self.assertIn("unreadable", ch.reasons[0])

    def test_unresolvable_state_dir_is_killed(self):
        with mock.patch.object(lanes.c, "sub", side_effect=c.StateError("no state")):
            killed, why = lanes.is_killed("linkedin-exec")
        self.assertTrue(killed)

    def test_corrupt_lane_config_refuses_not_raises(self):
        (self.state() / "lanes" / "config.json").write_text("{not json", "utf-8")
        ch = lanes.check("autoreply-email")
        self.assertFalse(ch.allowed)
        self.assertIn("lane state error", ch.reasons[0])

    def test_kill_file_with_garbage_still_kills(self):
        p = lanes.kill_path("autoreply-teams")
        p.write_bytes(b"\x00\xff garbage")
        self.assertFalse(lanes.check("autoreply-teams").allowed)

    def test_autoreply_cap_is_combined_email_and_teams(self):
        for i in range(6):
            sent("autoreply-email", f"e{i}")
        for i in range(4):
            sent("autoreply-teams", f"t{i}")
        for lane in ("autoreply-email", "autoreply-teams"):
            ch = lanes.check(lane)
            self.assertFalse(ch.allowed, lane)
            self.assertIn("daily cap", ch.reasons[0])
        self.assertTrue(lanes.check("linkedin-exec").allowed)

    def test_clicking_then_sent_counts_once(self):
        for i in range(9):
            sent("autoreply-email", f"a{i}", outcome="CLICKING")
            sent("autoreply-email", f"a{i}", outcome="SENT")
        ch = lanes.check("autoreply-email")
        self.assertTrue(ch.allowed)
        self.assertEqual(ch.count_today, 9)

    def test_failed_and_refused_do_not_count(self):
        for i in range(12):
            sent("autoreply-email", f"f{i}", outcome="FAILED")
        self.assertTrue(lanes.check("autoreply-email").allowed)

    def test_config_can_lower_never_raise_autoreply_cap(self):
        self.write_lane_config({"autoreply": {"daily_cap": 50},
                                "linkedin-exec": {"manual_baseline_per_day": 8, "baseline_source": "fixture text"}})
        self.assertEqual(lanes.check("autoreply-email").cap, 10)
        self.write_lane_config({"autoreply": {"daily_cap": 3},
                                "linkedin-exec": {"manual_baseline_per_day": 8, "baseline_source": "fixture text"}})
        self.assertEqual(lanes.check("autoreply-email").cap, 3)

    def test_cap_uses_new_york_day(self):
        # 2026-10-22 03:30 UTC is still 2026-10-21 23:30 ET
        self.now = dt.datetime(2026, 10, 22, 3, 30, tzinfo=dt.timezone.utc)
        for i in range(10):
            sent("autoreply-email", f"d{i}")
        self.assertFalse(lanes.check("autoreply-email").allowed)
        self.now = dt.datetime(2026, 10, 22, 4, 30, tzinfo=dt.timezone.utc)   # 00:30 ET next day
        self.assertTrue(lanes.check("autoreply-email").allowed)

    def test_linkedin_cap_five_and_baseline(self):
        for i in range(5):
            sent("linkedin-exec", f"l{i}")
        ch = lanes.check("linkedin-exec")
        self.assertFalse(ch.allowed)
        self.assertEqual(ch.cap, 5)

    def test_linkedin_cap_never_above_manual_baseline(self):
        self.write_lane_config({"linkedin-exec": {"manual_baseline_per_day": 2,
                                                  "baseline_source": "fixture: 2/day manual"}})
        sent("linkedin-exec", "a")
        sent("linkedin-exec", "b")
        ch = lanes.check("linkedin-exec")
        self.assertFalse(ch.allowed)
        self.assertEqual(ch.cap, 2)

    def test_linkedin_missing_baseline_refuses(self):
        self.write_lane_config({})
        ch = lanes.check("linkedin-exec")
        self.assertFalse(ch.allowed)
        self.assertIn("manual_baseline_per_day", ch.reasons[0])
        self.write_lane_config({"linkedin-exec": {"manual_baseline_per_day": 3}})
        self.assertIn("baseline_source", lanes.check("linkedin-exec").reasons[0])

    def test_linkedin_ramp_is_30_days_from_first_live_action(self):
        self.write_lane_config({"linkedin-exec": {"manual_baseline_per_day": 20, "baseline_source": "fixture text",
                                                  "cap_after_day30": 8,
                                                  "cap_after_day30_decision": "decisions/x.md"}})
        sent("linkedin-exec", "first")
        self.now = self.now + dt.timedelta(days=29)
        self.assertEqual(lanes.check("linkedin-exec").cap, 5)
        self.now = self.now + dt.timedelta(days=2)
        self.assertEqual(lanes.check("linkedin-exec").cap, 8)

    def test_over_cap_day_trips_the_lane(self):
        for i in range(6):
            sent("linkedin-exec", f"o{i}")
        ch = lanes.check("linkedin-exec")
        self.assertFalse(ch.allowed)
        self.assertTrue(lanes.is_killed("linkedin-exec")[0])
        self.assertEqual(lanes.read_kill("linkedin-exec")["permanent"], True)

    def test_status_is_read_only_even_over_cap(self):
        for i in range(6):
            sent("linkedin-exec", f"o{i}")
        st = {s["lane"]: s for s in lanes.status()}
        self.assertIn("OVER CAP", st["linkedin-exec"]["reasons"][0])
        self.assertFalse(lanes.is_killed("linkedin-exec")[0])

    def test_broken_ledger_chain_refuses(self):
        sent("autoreply-email", "a")
        sent("autoreply-email", "b")
        p = ledger.path()
        lines = p.read_text("utf-8").splitlines()
        p.write_text(lines[1] + "\n", "utf-8")       # first line deleted to hide a send
        ch = lanes.check("autoreply-email")
        self.assertFalse(ch.allowed)
        self.assertIn("chain broken", ch.reasons[0])


class TestTripAndClear(Base):
    def test_trip_writes_switch_ledger_and_urgent_ping(self):
        r = lanes.trip("linkedin-exec", "checkpoint seen")
        self.assertTrue(r["killed"])
        self.assertEqual(r["errors"], [])
        last = list(ledger.records())[-1]
        self.assertEqual(last["outcome"], "KILL_TRIP")
        self.assertEqual(last["approved_by"], "policy:linkedin-exec")
        p = self.pings()
        self.assertEqual(len(p), 1)
        self.assertEqual(p[0]["decision"]["action"], "PING")
        self.assertEqual(p[0]["decision"]["rule"], "kill-trip")

    def test_trip_pings_even_in_quiet_hours(self):
        self.now = dt.datetime(2026, 10, 22, 7, 0, tzinfo=dt.timezone.utc)     # 03:00 ET
        lanes.trip("autoreply-email", "night trip")
        self.assertEqual(len(self.pings()), 1)

    def test_switch_goes_down_even_if_ledger_broken(self):
        sent("autoreply-email", "a")
        with open(ledger.path(), "ab") as f:
            f.write(b"garbage-no-newline")
        r = lanes.trip("autoreply-email", "x")
        self.assertTrue(lanes.is_killed("autoreply-email")[0])
        self.assertTrue(any("ledger" in e for e in r["errors"]))

    def test_kill_conditions_as_code(self):
        for ev in ("checkpoint", "captcha", "warning", "restriction"):
            self.setUp_fresh_lane("linkedin-exec")
            lanes.kill_event("linkedin-exec", ev, "seen on page")
            self.assertTrue(lanes.is_killed("linkedin-exec")[0], ev)
        for ev in ("unauthorized_commitment", "excluded_class_reply", "injection_reply"):
            self.setUp_fresh_lane("autoreply-email")
            lanes.kill_event("autoreply-email", ev)
            self.assertTrue(lanes.is_killed("autoreply-email")[0], ev)
        self.setUp_fresh_lane("autoreply-teams")
        lanes.kill_event("autoreply-teams", "something-new")
        self.assertIn("unrecognized", lanes.read_kill("autoreply-teams")["reason"])

    def setUp_fresh_lane(self, lane):
        p = lanes.kill_path(lane)
        if p.exists():
            p.unlink()

    def test_linkedin_clear_needs_board_decision(self):
        lanes.trip("linkedin-exec", "captcha")
        with self.assertRaises(lanes.LaneError):
            lanes.clear("linkedin-exec", "Kenneth wants it back")
        with self.assertRaises(lanes.LaneError):
            lanes.clear("linkedin-exec", "Kenneth wants it back", board_decision=str(self.decisions / "2026-10-21-nope.md"))

    def test_linkedin_clear_decision_must_be_under_decisions(self):
        lanes.trip("linkedin-exec", "captcha")
        stray = self.tmp / "2026-10-22-linkedin-resume.md"
        stray.write_text("LinkedIn resume", "utf-8")
        with self.assertRaises(lanes.LaneError) as cm:
            lanes.clear("linkedin-exec", "board says resume", board_decision=str(stray))
        self.assertIn("not under", str(cm.exception))

    def test_linkedin_clear_decision_must_postdate_trip(self):
        lanes.trip("linkedin-exec", "captcha")
        old = self.decisions / "2026-10-20-linkedin-resume.md"
        old.write_text("LinkedIn resume", "utf-8")
        with self.assertRaises(lanes.LaneError) as cm:
            lanes.clear("linkedin-exec", "board says resume", board_decision=str(old))
        self.assertIn("before the trip", str(cm.exception))
        stale = self.decisions / "2026-10-22-linkedin-resume.md"
        stale.write_text("LinkedIn resume", "utf-8")
        t = (self.now - H).timestamp()
        os.utime(stale, (t, t))
        with self.assertRaises(lanes.LaneError) as cm:
            lanes.clear("linkedin-exec", "board says resume", board_decision=str(stale))
        self.assertIn("before the trip", str(cm.exception))

    def test_linkedin_clear_with_valid_board_decision(self):
        lanes.trip("linkedin-exec", "captcha")
        good = self.decisions / "2026-10-22-linkedin-resume.md"
        good.write_text("Board: LinkedIn lane may resume.", "utf-8")
        t = (self.now + H).timestamp()
        os.utime(good, (t, t))
        r = lanes.clear("linkedin-exec", "board ratified resume", board_decision=str(good))
        self.assertTrue(r["cleared"])
        self.assertFalse(lanes.is_killed("linkedin-exec")[0])

    def test_autoreply_clear_needs_kenneth_and_reason(self):
        lanes.trip("autoreply-email", "unauthorized commitment")
        with self.assertRaises(lanes.LaneError):
            lanes.clear("autoreply-email", "fixed classifier")
        with self.assertRaises(lanes.LaneError):
            lanes.clear("autoreply-email", "ok", confirmed_by_kenneth=True)
        r = lanes.clear("autoreply-email", "classifier fixed and re-audited", confirmed_by_kenneth=True)
        self.assertEqual(r["authority"], "kenneth")
        self.assertTrue(lanes.check("autoreply-email").allowed)

    def test_second_trip_keeps_first_trip_time(self):
        lanes.trip("linkedin-exec", "first")
        t1 = lanes.read_kill("linkedin-exec")["ts_utc"]
        self.now = self.now + 5 * H
        lanes.trip("linkedin-exec", "second")
        self.assertEqual(lanes.read_kill("linkedin-exec")["ts_utc"], t1)


if __name__ == "__main__":
    unittest.main()
