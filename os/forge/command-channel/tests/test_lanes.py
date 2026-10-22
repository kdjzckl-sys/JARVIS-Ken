"""A3: kill switches, caps from the ledger, kill conditions, fail-closed state,
plus the fix pass: kill state from the ledger (P2-1), off-box anchor (P2-2),
cc-enable + manifest binding (P2-3), Gate 1 kills both channels (P2-4),
measured baseline and board-validated clear / raise (P2-5)."""
from __future__ import annotations

import base64
import datetime as dt
import json
import os
import unittest
from pathlib import Path
from unittest import mock

from _util import OTHER_SEED, SEED, StateTest, c
from command_channel import lanes, ledger, stepup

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
        self.write_lane_config({"linkedin-exec": {"baseline_source": self.write_baseline(8)}})
        self.decisions = lanes.DECISIONS
        self.decisions.mkdir(parents=True, exist_ok=True)

    def pings(self):
        d = self.state() / "outbox" / "pings"
        return [json.loads(p.read_text("utf-8")) for p in sorted(d.glob("*.json"))] if d.exists() else []

    def clear_autoreply(self, lane="autoreply-email", code=None):
        return lanes.clear(lane, "classifier fixed and re-audited", step_up=code or self.code(),
                           confirmed_by_kenneth=True)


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
        stray.write_text(f"cc-enable: autoreply-email manifest={self.manifest_sha()}\n", "utf-8")
        with self.assertRaises(lanes.LaneError):
            lanes.enable("autoreply-email", str(stray))

    def test_kill_switch_present(self):
        lanes.trip("linkedin-exec", "unit")
        ch = lanes.check("linkedin-exec")
        self.assertFalse(ch.allowed)
        self.assertEqual(ch.mode, "manual-only")
        self.assertEqual(lanes.check("autoreply-email").allowed, True)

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
        src = self.write_baseline(8)
        self.write_lane_config({"autoreply": {"daily_cap": 50}, "linkedin-exec": {"baseline_source": src}})
        self.assertEqual(lanes.check("autoreply-email").cap, 10)
        self.write_lane_config({"autoreply": {"daily_cap": 3}, "linkedin-exec": {"baseline_source": src}})
        self.assertEqual(lanes.check("autoreply-email").cap, 3)

    def test_cap_uses_new_york_day(self):
        # 2026-10-22 03:30 UTC is still 2026-10-21 23:30 ET
        self.now = dt.datetime(2026, 10, 22, 3, 30, tzinfo=dt.timezone.utc)
        for i in range(10):
            sent("autoreply-email", f"d{i}")
        self.assertFalse(lanes.check("autoreply-email").allowed)
        self.now = dt.datetime(2026, 10, 22, 4, 30, tzinfo=dt.timezone.utc)   # 00:30 ET next day
        self.assertTrue(lanes.check("autoreply-email").allowed)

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
        self.assertTrue(lanes.is_killed("linkedin-exec")[0], "an unverifiable chain is a killed lane")


# ---------------------------------------------------------------------------- P2-5 baseline


class TestBaseline(Base):
    def test_linkedin_cap_is_five_under_a_higher_baseline(self):
        for i in range(5):
            sent("linkedin-exec", f"l{i}")
        ch = lanes.check("linkedin-exec")
        self.assertFalse(ch.allowed)
        self.assertEqual(ch.cap, 5)

    def test_cap_never_above_the_measured_baseline(self):
        self.write_lane_config({"linkedin-exec": {"baseline_source": self.write_baseline(2, rel="logs/low.jsonl")}})
        self.assertEqual(lanes.check("linkedin-exec").cap, 2)

    def test_baseline_is_the_median_of_active_days(self):
        rel = "logs/mixed.jsonl"
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        rows = []
        for k, n in ((1, 1), (2, 3), (3, 4), (5, 9)):          # active days 1,3,4,9 -> median 3.5 -> 3
            for j in range(n):
                t = self.now - dt.timedelta(days=k) + dt.timedelta(minutes=j)
                rows.append(json.dumps({"channel": "LinkedIn", "sent_at": t.isoformat()}))
        rows.append(json.dumps({"channel": "email", "sent_at": (self.now - dt.timedelta(days=1)).isoformat()}))
        rows.append(json.dumps({"channel": "linkedin", "sent_at": (self.now - dt.timedelta(days=30)).isoformat()}))
        p.write_text("\n".join(rows) + "\n", "utf-8")
        self.write_lane_config({"linkedin-exec": {"baseline_source": rel}})
        self.assertEqual(lanes.check("linkedin-exec").cap, 3)

    def test_typed_number_can_only_lower(self):
        src = self.write_baseline(3, rel="logs/three.jsonl")
        self.write_lane_config({"linkedin-exec": {"baseline_source": src, "manual_baseline_per_day": 50}})
        self.assertEqual(lanes.check("linkedin-exec").cap, 3)
        self.write_lane_config({"linkedin-exec": {"baseline_source": src, "manual_baseline_per_day": 1}})
        self.assertEqual(lanes.check("linkedin-exec").cap, 1)

    def test_missing_or_unmeasured_baseline_refuses(self):
        self.write_lane_config({})
        self.assertIn("baseline_source is missing", lanes.check("linkedin-exec").reasons[0])
        self.write_lane_config({"linkedin-exec": {"baseline_source": "test fixture: 8/day manual average"}})
        self.assertIn("not an existing .jsonl", lanes.check("linkedin-exec").reasons[0])
        self.write_lane_config({"linkedin-exec": {"baseline_source": "../outside.jsonl"}})
        self.assertIn("outside the repo", lanes.check("linkedin-exec").reasons[0])
        empty = self.tmp / "logs" / "empty.jsonl"
        empty.write_text("", "utf-8")
        self.write_lane_config({"linkedin-exec": {"baseline_source": "logs/empty.jsonl"}})
        self.assertIn("no manual LinkedIn actions", lanes.check("linkedin-exec").reasons[0])

    def test_window_is_pinned_before_the_first_live_action(self):
        """Once the lane runs, Kenneth's later manual volume can't feed its own ceiling."""
        sent("linkedin-exec", "first")
        rel = self.write_baseline(1, rel="logs/pinned.jsonl")
        later = self.tmp / rel
        with open(later, "a", encoding="utf-8") as f:
            for d in range(1, 10):
                for j in range(9):
                    t = self.now + dt.timedelta(days=d, minutes=j)
                    f.write(json.dumps({"channel": "linkedin", "sent_at": t.isoformat()}) + "\n")
        self.write_lane_config({"linkedin-exec": {"baseline_source": rel}})
        self.now += dt.timedelta(days=10)
        self.assertEqual(lanes.check("linkedin-exec").cap, 1)


# ---------------------------------------------------------------------------- trip / clear


class TestTripAndClear(Base):
    def test_trip_writes_switch_ledger_urgent_ping_and_anchor(self):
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
        anchors = ledger.read_anchors()
        self.assertEqual(anchors[-1]["lines"], 1)
        self.assertEqual(anchors[-1]["head_sha256"], last["sha256"])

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
        for lane, events in (("linkedin-exec", ("checkpoint", "captcha", "warning", "restriction")),
                             ("autoreply-email", ("unauthorized_commitment", "excluded_class_reply",
                                                  "injection_reply"))):
            for ev in events:
                lanes.kill_event(lane, ev, "seen on page")
                row = [r for r in ledger.records() if r["lane"] == lane][-1]
                self.assertEqual((row["outcome"], row["trigger"]), ("KILL_TRIP", ev))
                self.assertTrue(row["note"].startswith(ev))
                self.assertTrue(lanes.is_killed(lane)[0], ev)
        lanes.kill_event("autoreply-teams", "something-new")
        row = [r for r in ledger.records() if r["lane"] == "autoreply-teams"][-1]
        self.assertIn("unrecognized", row["note"])

    def test_second_trip_keeps_first_trip_time(self):
        lanes.trip("linkedin-exec", "first")
        t1 = lanes.read_kill("linkedin-exec")["ts_utc"]
        self.now = self.now + 5 * H
        lanes.trip("linkedin-exec", "second")
        self.assertEqual(lanes.read_kill("linkedin-exec")["ts_utc"], t1)

    # P2-4 ----------------------------------------------------------------

    def test_gate1_kill_drops_email_and_teams(self):
        lanes.kill_event("autoreply-email", "injection_reply")
        for lane in lanes.AUTOREPLY:
            ch = lanes.check(lane)
            self.assertFalse(ch.allowed, lane)
            self.assertEqual(ch.mode, "drafts-only")
        self.assertTrue(lanes.check("linkedin-exec").allowed)
        trips = [r["lane"] for r in ledger.records() if r["outcome"] == "KILL_TRIP"]
        self.assertEqual(sorted(trips), sorted(lanes.AUTOREPLY))
        self.assertEqual(len(self.pings()), 1)

    def test_gate1_clear_clears_both(self):
        lanes.trip("autoreply-teams", "unauthorized commitment")
        r = self.clear_autoreply("autoreply-email")
        self.assertEqual(sorted(r["lanes"]), sorted(lanes.AUTOREPLY))
        for lane in lanes.AUTOREPLY:
            self.assertTrue(lanes.check(lane).allowed, lane)

    # P2-1 ----------------------------------------------------------------

    def test_deleting_the_kill_file_does_not_clear_it(self):
        lanes.trip("linkedin-exec", "captcha")
        lanes.kill_path("linkedin-exec").unlink()
        killed, why = lanes.is_killed("linkedin-exec")
        self.assertTrue(killed)
        self.assertIn("KILL_TRIP at ledger line", why)
        self.assertFalse(lanes.check("linkedin-exec").allowed)

    def test_autoreply_clear_needs_step_up_kenneth_and_reason(self):
        lanes.trip("autoreply-email", "unauthorized commitment")
        with self.assertRaises(lanes.LaneError):
            lanes.clear("autoreply-email", "fixed classifier", step_up=self.code())
        with self.assertRaises(lanes.LaneError):
            lanes.clear("autoreply-email", "ok", step_up=self.code(), confirmed_by_kenneth=True)
        with self.assertRaises(lanes.LaneError) as cm:
            lanes.clear("autoreply-email", "classifier fixed and re-audited", confirmed_by_kenneth=True)
        self.assertIn("step-up refused", str(cm.exception))
        self.assertEqual(self.totp_state()["locked_count"], 1)
        r = self.clear_autoreply()
        self.assertEqual(r["authority"], "stepup:kenneth")
        self.assertTrue(lanes.check("autoreply-email").allowed)
        clears = [x for x in ledger.records() if x["outcome"] == "KILL_CLEAR"]
        self.assertEqual(len(clears), 2)
        self.assertTrue(all(x["note"].startswith(f"totp-step={r['totp_step']}") for x in clears))

    def test_hand_appended_clear_row_does_not_clear(self):
        lanes.trip("autoreply-email", "injection")
        trip_sha = [r for r in ledger.records() if r["lane"] == "autoreply-email"][-1]["sha256"]
        for ln in lanes.AUTOREPLY:
            lanes.kill_path(ln).unlink()
        mac = stepup.evidence(base64.b32decode(OTHER_SEED), "kill-clear",
                              {"lane": "autoreply-email", "totp_step": 1, "clears": trip_sha,
                               "authority": "stepup:kenneth"})
        ledger.append({"lane": "autoreply-email", "channel": "email", "actor": "x", "approved_by": "stepup:kenneth",
                       "outcome": "KILL_CLEAR", "note": f"totp-step=1; clears={trip_sha}; evidence={mac}"})
        self.assertTrue(lanes.is_killed("autoreply-email")[0])

    def test_replayed_old_clear_does_not_clear_a_new_trip(self):
        lanes.trip("autoreply-email", "first")
        self.clear_autoreply()
        old = [r for r in ledger.records() if r["outcome"] == "KILL_CLEAR" and r["lane"] == "autoreply-email"][-1]
        lanes.trip("autoreply-email", "second")
        for ln in lanes.AUTOREPLY:
            lanes.kill_path(ln).unlink()
        ledger.append({"lane": "autoreply-email", "channel": "email", "actor": "x", "approved_by": old["approved_by"],
                       "outcome": "KILL_CLEAR", "note": old["note"]})
        self.assertTrue(lanes.is_killed("autoreply-email")[0])

    def test_clear_without_the_seed_reads_as_killed(self):
        lanes.trip("autoreply-email", "x")
        self.clear_autoreply()
        os.environ.pop(stepup.SEED_ENV)
        stepup.forget_key()
        killed, why = lanes.is_killed("autoreply-email")
        self.assertTrue(killed)
        self.assertIn("no step-up key", why)

    # P2-5 board validation -------------------------------------------------

    def test_linkedin_clear_needs_board_decision(self):
        lanes.trip("linkedin-exec", "captcha")
        with self.assertRaises(lanes.LaneError):
            lanes.clear("linkedin-exec", "Kenneth wants it back", step_up=self.code())
        with self.assertRaises(lanes.LaneError):
            lanes.clear("linkedin-exec", "Kenneth wants it back", step_up=self.code(),
                        board_decision=str(self.decisions / "2026-10-21-nope.md"))

    def test_linkedin_clear_decision_must_be_under_decisions(self):
        lanes.trip("linkedin-exec", "captcha")
        stray = self.tmp / "2026-10-22-linkedin-resume.md"
        stray.write_text("LinkedIn resume", "utf-8")
        with self.assertRaises(lanes.LaneError) as cm:
            lanes.clear("linkedin-exec", "board says resume", step_up=self.code(), board_decision=str(stray))
        self.assertIn("not under", str(cm.exception))

    def test_linkedin_clear_decision_must_postdate_trip(self):
        lanes.trip("linkedin-exec", "captcha")
        old = self.board_decision(name="2026-10-20-linkedin-resume.md")
        with self.assertRaises(lanes.LaneError) as cm:
            lanes.clear("linkedin-exec", "board says resume", step_up=self.code(), board_decision=str(old))
        self.assertIn("before the trip", str(cm.exception))
        stale = self.board_decision(mtime=self.now - H)
        with self.assertRaises(lanes.LaneError) as cm:
            lanes.clear("linkedin-exec", "board says resume", step_up=self.code(), board_decision=str(stale))
        self.assertIn("before the trip", str(cm.exception))

    def test_a_decide_note_that_mentions_linkedin_is_not_a_board(self):
        lanes.trip("linkedin-exec", "captcha")
        note = self.board_decision(body="Quick /decide: LinkedIn can come back.\n")
        with self.assertRaises(lanes.LaneError) as cm:
            lanes.clear("linkedin-exec", "board says resume", step_up=self.code(), board_decision=str(note))
        self.assertIn("Board:", str(cm.exception))

    def test_board_run_must_exist(self):
        lanes.trip("linkedin-exec", "captcha")
        f = self.board_decision(body="LinkedIn resume\n**Board:** board/runs/never-held\n**Ratified by:** Kenneth\n")
        with self.assertRaises(lanes.LaneError) as cm:
            lanes.clear("linkedin-exec", "board says resume", step_up=self.code(), board_decision=str(f))
        self.assertIn("does not exist", str(cm.exception))
        f = self.board_decision(body="LinkedIn resume\n**Board:** board/runs/..\n**Ratified by:** Kenneth\n")
        with self.assertRaises(lanes.LaneError):
            lanes.clear("linkedin-exec", "board says resume", step_up=self.code(), board_decision=str(f))

    def test_board_decision_needs_kenneths_ratification(self):
        lanes.trip("linkedin-exec", "captcha")
        (lanes.BOARD_RUNS / "r1").mkdir(parents=True)
        f = self.board_decision(body="LinkedIn resume\n**Board:** board/runs/r1\n**Ratified by:** chairman\n", run="r1")
        with self.assertRaises(lanes.LaneError) as cm:
            lanes.clear("linkedin-exec", "board says resume", step_up=self.code(), board_decision=str(f))
        self.assertIn("Ratified by", str(cm.exception))

    def test_bad_board_file_does_not_burn_a_code(self):
        lanes.trip("linkedin-exec", "captcha")
        note = self.board_decision(body="LinkedIn\n")
        with self.assertRaises(lanes.LaneError):
            lanes.clear("linkedin-exec", "board says resume", step_up=self.code(), board_decision=str(note))
        self.assertEqual(self.totp_state(), {})

    def test_linkedin_clear_with_valid_board_decision_and_step_up(self):
        lanes.trip("linkedin-exec", "captcha")
        good = self.board_decision()
        with self.assertRaises(lanes.LaneError):
            lanes.clear("linkedin-exec", "board ratified resume", board_decision=str(good))
        r = lanes.clear("linkedin-exec", "board ratified resume", step_up=self.code(), board_decision=str(good))
        self.assertTrue(r["cleared"])
        self.assertEqual(r["authority"], "board:decisions/2026-10-22-linkedin-resume.md")
        self.assertFalse(lanes.is_killed("linkedin-exec")[0])

    def test_day30_raise_needs_board_and_step_up(self):
        self.write_lane_config({"linkedin-exec": {"baseline_source": self.write_baseline(20, rel="logs/hi.jsonl"),
                                                  "cap_after_day30": 50,
                                                  "cap_after_day30_decision": "free text no longer counts"}})
        sent("linkedin-exec", "first")
        self.now += dt.timedelta(days=31)
        self.assertEqual(lanes.check("linkedin-exec").cap, 5, "config free text must not raise the cap")
        dec = self.board_decision(name="2026-11-21-linkedin-raise.md")
        with self.assertRaises(lanes.LaneError):
            lanes.raise_cap("linkedin-exec", 8, str(dec))
        with self.assertRaises(lanes.LaneError):
            lanes.raise_cap("autoreply-email", 20, str(dec), step_up=self.code())
        r = lanes.raise_cap("linkedin-exec", 8, str(dec), step_up=self.code())
        self.assertEqual(r["cap"], 8)
        self.assertEqual(lanes.check("linkedin-exec").cap, 8)
        self.assertEqual([x["outcome"] for x in ledger.records()][-1], "CAP_RAISE")

    def test_raise_waits_for_the_ramp_and_never_beats_the_baseline(self):
        sent("linkedin-exec", "first")
        dec = self.board_decision(name="2026-10-22-linkedin-raise.md")
        lanes.raise_cap("linkedin-exec", 30, str(dec), step_up=self.code())
        self.now += dt.timedelta(days=29)
        self.assertEqual(lanes.check("linkedin-exec").cap, 5)
        self.now += dt.timedelta(days=2)
        self.assertEqual(lanes.check("linkedin-exec").cap, 8)          # the measured baseline

    def test_forged_cap_raise_row_ignored(self):
        self.write_lane_config({"linkedin-exec": {"baseline_source": self.write_baseline(20, rel="logs/hi.jsonl")}})
        sent("linkedin-exec", "first")
        mac = stepup.evidence(base64.b32decode(OTHER_SEED), "cap-raise",
                              {"lane": "linkedin-exec", "cap": 15, "totp_step": 1,
                               "decision": "board:decisions/2026-10-22-x.md"})
        ledger.append({"lane": "linkedin-exec", "channel": "linkedin", "actor": "x",
                       "approved_by": "board:decisions/2026-10-22-x.md", "outcome": "CAP_RAISE",
                       "note": f"cap=15; totp-step=1; evidence={mac}"})
        self.now += dt.timedelta(days=31)
        self.assertEqual(lanes.check("linkedin-exec").cap, 5)


# ---------------------------------------------------------------------------- P2-3


class TestEnableBinding(StateTest):
    def test_audit_without_cc_enable_line_enables_nothing(self):
        f = self.audit_file("LinkedIn is BLOCKED until a dedicated profile exists.")
        with self.assertRaises(lanes.LaneError) as cm:
            lanes.enable("linkedin-exec", str(f))
        self.assertIn("enables nothing", str(cm.exception))

    def test_line_for_another_lane_or_build_refuses(self):
        f = self.audit_file(f"cc-enable: autoreply-email manifest={self.manifest_sha()}",
                            "cc-enable: linkedin-exec manifest=" + "0" * 64)
        with self.assertRaises(lanes.LaneError):
            lanes.enable("linkedin-exec", str(f))
        rec = lanes.enable("autoreply-email", str(f))
        self.assertEqual(rec["manifest_sha256"], self.manifest_sha())

    def test_code_change_after_enable_refuses_at_check(self):
        self.enable_lane("autoreply-email")
        self.assertTrue(lanes.check("autoreply-email").allowed)
        code = lanes.MANIFEST_PATH.parent / "code.py"
        code.write_text("print('changed after the audit')\n", "utf-8")
        ch = lanes.check("autoreply-email")
        self.assertFalse(ch.allowed)
        self.assertIn("build changed", ch.reasons[0])
        import hashlib
        lanes.MANIFEST_PATH.write_bytes(f"{hashlib.sha256(code.read_bytes()).hexdigest()}  code.py\n".encode())
        self.assertIn("build changed", lanes.check("autoreply-email").reasons[0], "a refreeze needs a new audit")

    def test_enable_refuses_a_drifted_build(self):
        f = self.audit_file(f"cc-enable: autoreply-email manifest={self.manifest_sha()}")
        (lanes.MANIFEST_PATH.parent / "code.py").write_text("drift\n", "utf-8")
        with self.assertRaises(lanes.LaneError):
            lanes.enable("autoreply-email", str(f))


# ---------------------------------------------------------------------------- P2-2


class TestAnchor(StateTest):
    def rows(self, n):
        for i in range(n):
            sent("autoreply-email", f"a{i}")

    def test_truncation_fails_verify(self):
        self.rows(6)
        ledger.anchor()
        p = ledger.path()
        lines = p.read_text("utf-8").splitlines()
        p.write_text("\n".join(lines[:2]) + "\n", "utf-8")
        v = ledger.verify()
        self.assertFalse(v.ok)
        self.assertIn("truncated", v.reason)
        self.assertFalse(lanes.check("autoreply-email").allowed)

    def test_rewritten_prefix_fails_verify(self):
        self.rows(3)
        ledger.anchor()
        p = ledger.path()
        recs = [json.loads(x) for x in p.read_text("utf-8").splitlines()]
        prev = ledger.GENESIS
        for r in recs:                               # attacker re-chains the whole file
            r["text"] = "rewritten"
            r["text_sha256"] = c.sha256_hex(b"rewritten")
            r["prev_sha256"] = prev
            r["sha256"] = ledger.line_sha(r)
            prev = r["sha256"]
        p.write_text("".join(json.dumps(r) + "\n" for r in recs), "utf-8")
        v = ledger.verify(p)
        self.assertTrue(v.ok, "the chain alone can't see it")
        v = ledger.verify()
        self.assertFalse(v.ok)
        self.assertIn("does not match anchor", v.reason)

    def test_anchor_refuses_broken_chain_and_never_moves_back(self):
        self.rows(3)
        ledger.anchor()
        with open(ledger.path(), "ab") as f:
            f.write(b"junk\n")
        with self.assertRaises(ledger.LedgerError):
            ledger.anchor()

    def test_anchor_is_class_c_and_stays_out_of_the_repo_in_tests(self):
        self.rows(2)
        a = ledger.anchor()
        self.assertTrue(a["path"].startswith(str(self.state())))
        body = json.loads(Path(a["path"]).read_text("utf-8"))
        self.assertEqual(set(body), {"date", "lines", "head_sha256", "written_at"})

    def test_append_grows_past_anchor_fine(self):
        self.rows(2)
        ledger.anchor()
        self.rows(2)
        self.assertTrue(ledger.verify().ok)


if __name__ == "__main__":
    unittest.main()
