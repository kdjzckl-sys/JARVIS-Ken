"""A4: urgent-ping policy evaluator + outbox."""
from __future__ import annotations

import datetime as dt
import json
import os
import unittest

from _util import StateTest
from command_channel import ping

UTC = dt.timezone.utc
NOON_ET = dt.datetime(2026, 10, 21, 16, 0, tzinfo=UTC)
NIGHT_ET = dt.datetime(2026, 10, 22, 6, 30, tzinfo=UTC)      # 02:30 ET
LATE_ET = dt.datetime(2026, 10, 22, 3, 0, tzinfo=UTC)        # 23:00 ET exactly
MORNING_ET = dt.datetime(2026, 10, 22, 11, 0, tzinfo=UTC)    # 07:00 ET exactly


class TestEvaluate(StateTest):
    def ev(self, event, now=NOON_ET):
        return ping.evaluate(event, now)

    def test_policy_file_loads_and_tape_defaults_marked_unratified(self):
        pol = ping.load_policy()
        tape = [r for r in pol["rules"] if r["when"]["kind"] == "tape"]
        self.assertEqual(len(tape), 3)
        self.assertTrue(all(r.get("status") == "default, unratified" for r in tape))

    def test_p0_pings_p1_batches(self):
        self.assertEqual(self.ev({"kind": "escalation", "severity": "P0"})["action"], "PING")
        self.assertEqual(self.ev({"kind": "escalation", "severity": "p0"})["rule"], "p0-escalation")
        self.assertEqual(self.ev({"kind": "escalation", "severity": "P1"})["action"], "BATCH")

    def test_tape_thresholds(self):
        cases = [("spx_intraday_move_pct", 2.0, "PING"), ("spx_intraday_move_pct", -2.4, "PING"),
                 ("spx_intraday_move_pct", 1.99, "BATCH"), ("vix_level", 30, "PING"),
                 ("vix_level", 29.9, "BATCH"), ("us10y_move_bp", -15, "PING"), ("us10y_move_bp", 14, "BATCH"),
                 ("vix_level", "31", "BATCH"), ("vix_level", True, "BATCH")]
        for metric, v, want in cases:
            self.assertEqual(self.ev({"kind": "tape", "metric": metric, "value": v})["action"], want, (metric, v))

    def test_calendar_conflict_under_24h(self):
        soon = (NOON_ET + dt.timedelta(hours=23)).isoformat()
        later = (NOON_ET + dt.timedelta(hours=25)).isoformat()
        past = (NOON_ET - dt.timedelta(hours=1)).isoformat()
        self.assertEqual(self.ev({"kind": "calendar_conflict", "starts_at": soon})["action"], "PING")
        self.assertEqual(self.ev({"kind": "calendar_conflict", "starts_at": later})["action"], "BATCH")
        self.assertEqual(self.ev({"kind": "calendar_conflict", "starts_at": past})["action"], "BATCH")
        self.assertEqual(self.ev({"kind": "calendar_conflict", "starts_at": "2026-10-21T20:00"})["action"], "BATCH")

    def test_priority_contact_reply(self):
        (self.state() / "priority_contacts.json").write_text(json.dumps({"contacts": ["VIP@example.com"]}), "utf-8")
        self.assertEqual(self.ev({"kind": "reply", "from": "vip@example.com"})["action"], "PING")
        self.assertEqual(self.ev({"kind": "reply", "from": "rando@example.com"})["action"], "BATCH")

    def test_no_priority_list_batches(self):
        self.assertEqual(self.ev({"kind": "reply", "from": "vip@example.com"})["action"], "BATCH")

    def test_quiet_hours_demote_everything_but_p0_and_kill(self):
        for now in (NIGHT_ET, LATE_ET):
            self.assertEqual(self.ev({"kind": "tape", "metric": "vix_level", "value": 45}, now)["action"], "BATCH")
            self.assertTrue(self.ev({"kind": "tape", "metric": "vix_level", "value": 45}, now)["rule"]
                            .startswith("quiet-hours"))
            self.assertEqual(self.ev({"kind": "escalation", "severity": "P0"}, now)["action"], "PING")
            self.assertEqual(self.ev({"kind": "kill_trip", "lane": "x"}, now)["action"], "PING")
        self.assertEqual(self.ev({"kind": "tape", "metric": "vix_level", "value": 45}, MORNING_ET)["action"], "PING")

    def test_kill_trip_pings_even_if_policy_says_batch(self):
        pol = ping.load_policy()
        pol["rules"] = [{"id": "kill-trip", "when": {"kind": "kill_trip"}, "action": "BATCH"}]
        self.assertEqual(ping.evaluate({"kind": "kill_trip"}, NIGHT_ET, pol)["action"], "PING")

    def test_unknown_kind_raises(self):
        with self.assertRaises(ping.PolicyError):
            self.ev({"kind": "vibes"})

    def test_malformed_policy_rejected(self):
        bad = self.tmp / "bad.json"
        bad.write_text(json.dumps({"rules": [{"id": "a", "action": "SHOUT", "when": {"kind": "tape"}}],
                                   "quiet_hours": {"start": "23:00", "end": "07:00", "breakthrough_rules": []}}),
                       "utf-8")
        with self.assertRaises(ping.PolicyError):
            ping.load_policy(bad)


class TestOutbox(StateTest):
    def test_ping_and_batch_land_in_state_outbox(self):
        r1 = ping.route({"kind": "escalation", "severity": "P0", "headline": "x"}, NOON_ET)
        r2 = ping.route({"kind": "escalation", "severity": "P2", "headline": "y"}, NOON_ET)
        self.assertTrue(r1["outbox"].startswith(str(self.state())))
        self.assertIn("pings", r1["outbox"])
        self.assertTrue(r2["outbox"].endswith("batch.jsonl"))

    def test_broken_policy_still_pings(self):
        os.environ["JARVIS_CC_POLICY"] = str(self.tmp / "missing.json")
        r = ping.route({"kind": "escalation", "severity": "P3"}, NOON_ET)
        self.assertEqual((r["action"], r["rule"]), ("PING", "evaluator-error"))

    def test_rate_cap_demotes_flood(self):
        for _ in range(8):
            ping.route({"kind": "escalation", "severity": "P0"}, NOON_ET)
        pings = list((self.state() / "outbox" / "pings").glob("*.json"))
        self.assertEqual(len(pings), 6)
        batch = (self.state() / "outbox" / "batch.jsonl").read_text("utf-8").splitlines()
        self.assertTrue(all(json.loads(b)["decision"]["rule"].startswith("rate-cap") for b in batch))

    def test_route_escalation_caps_and_copies_only_named_fields(self):
        msg = {"type": "agent.escalate", "from": "ultron", "severity": "P0", "surface": "s",
               "headline": "h" * 2000, "brief": {"nested": True}, "relay_to": "ignored", "id": "m1"}
        r = ping.route_escalation(msg)
        with open(r["outbox"], encoding="utf-8") as f:
            rec = json.loads(f.read())
        self.assertEqual(len(rec["event"]["headline"]), 300)
        self.assertNotIn("relay_to", rec["event"])
        self.assertEqual(rec["event"]["kind"], "escalation")


if __name__ == "__main__":
    unittest.main()
