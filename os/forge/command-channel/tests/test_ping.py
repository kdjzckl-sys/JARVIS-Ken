"""A4: urgent-ping policy evaluator + outbox."""
from __future__ import annotations

import datetime as dt
import json
import os
import unittest
from pathlib import Path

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

    def test_quiet_hours_demote_everything_but_ultron_p0_and_kill(self):
        # ultron P2-6: only kill trips and ultron P0s (p0-security) break quiet hours.
        for now in (NIGHT_ET, LATE_ET):
            self.assertEqual(self.ev({"kind": "tape", "metric": "vix_level", "value": 45}, now)["action"], "BATCH")
            self.assertTrue(self.ev({"kind": "tape", "metric": "vix_level", "value": 45}, now)["rule"]
                            .startswith("quiet-hours"))
            r = self.ev({"kind": "escalation", "severity": "P0", "from": "ultron"}, now)
            self.assertEqual((r["action"], r["rule"]), ("PING", "p0-security"))
            r = self.ev({"kind": "escalation", "severity": "P0", "from": "chairman"}, now)
            self.assertEqual((r["action"], r["rule"]), ("BATCH", "quiet-hours(p0-escalation)"))
            self.assertEqual(self.ev({"kind": "escalation", "severity": "P0"}, now)["action"], "BATCH")
            self.assertEqual(self.ev({"kind": "kill_trip", "lane": "x"}, now)["action"], "PING")
            self.assertEqual(self.ev({"kind": "stepup_lockout", "reason": "x"}, now)["action"], "PING")
        self.assertEqual(self.ev({"kind": "tape", "metric": "vix_level", "value": 45}, MORNING_ET)["action"], "PING")
        self.assertEqual(self.ev({"kind": "escalation", "severity": "P0", "from": "chairman"}, MORNING_ET)["action"],
                         "PING")

    def test_from_in_is_case_insensitive_and_exact(self):
        self.assertEqual(self.ev({"kind": "escalation", "severity": "P0", "from": " Ultron "}, NIGHT_ET)["action"],
                         "PING")
        self.assertEqual(self.ev({"kind": "escalation", "severity": "P0", "from": "ultron-ish"}, NIGHT_ET)["action"],
                         "BATCH")

    def test_policy_breakthrough_is_scoped(self):
        pol = ping.load_policy()
        self.assertEqual(sorted(pol["quiet_hours"]["breakthrough_rules"]), ["kill-trip", "p0-security"])
        sec = [r for r in pol["rules"] if r["id"] == "p0-security"][0]
        self.assertEqual(sec["when"]["from_in"], ["ultron"])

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

    def pings(self):
        return list((self.state() / "outbox" / "pings").glob("*.json"))

    def batch(self):
        p = self.state() / "outbox" / "batch.jsonl"
        return [json.loads(b) for b in p.read_text("utf-8").splitlines()] if p.exists() else []

    def p0(self, frm, surface="s", **kw):
        return {"kind": "escalation", "severity": "P0", "from": frm, "surface": surface, "headline": "h", **kw}

    def test_rate_cap_demotes_flood(self):
        for i in range(8):                                  # 8 distinct senders: the global 6/h cap bites
            ping.route(self.p0(f"agent-{i}"), NOON_ET)
        self.assertEqual(len(self.pings()), 6)
        batch = self.batch()
        self.assertEqual(len(batch), 2)
        self.assertTrue(all(b["decision"]["rule"].startswith("rate-cap") for b in batch))

    def test_per_sender_cap_two_an_hour(self):
        rules = [ping.route(self.p0("chairman", surface=f"s{i}"), NOON_ET)["rule"] for i in range(3)]
        self.assertEqual(rules[:2], ["p0-escalation", "p0-escalation"])
        self.assertTrue(rules[2].startswith("sender-cap"), rules)
        self.assertEqual(len(self.pings()), 2)
        later = NOON_ET + dt.timedelta(hours=1, minutes=1)    # the hour rolls: chairman may page again
        self.assertEqual(ping.route(self.p0("chairman", surface="s9"), later)["action"], "PING")

    def test_same_sender_and_surface_pages_once_per_24h(self):
        self.assertEqual(ping.route(self.p0("chairman", "physical_address"), NOON_ET)["action"], "PING")
        r = ping.route(self.p0("chairman", "physical_address"), NOON_ET + dt.timedelta(hours=3))
        self.assertEqual(r["action"], "BATCH")
        self.assertTrue(r["rule"].startswith("dedupe"), r)
        r = ping.route(self.p0("chairman", "physical_address"), NOON_ET + dt.timedelta(hours=25))
        self.assertEqual(r["action"], "PING")
        self.assertEqual(len(self.pings()), 2)
        self.assertEqual(len(self.batch()), 1)                 # demoted, never dropped

    def test_bus_id_routes_once_ever(self):
        r1 = ping.route(self.p0("chairman", bus_id="bus-1"), NOON_ET)
        r2 = ping.route(self.p0("chairman", bus_id="bus-1"), NOON_ET + dt.timedelta(days=30))
        self.assertEqual(r1["action"], "PING")
        self.assertEqual((r2["action"], r2["rule"], r2["outbox"]), ("DUPLICATE", "dedupe-bus-id", None))
        self.assertEqual((len(self.pings()), len(self.batch())), (1, 0))
        seen = json.loads((self.state() / "outbox" / "seen.json").read_text("utf-8"))
        self.assertIn("bus-1", seen["bus_ids"])

    def test_replayed_old_escalation_is_batched(self):
        old = (NOON_ET - dt.timedelta(hours=3)).isoformat()
        r = ping.route(self.p0("ultron", ts=old), NOON_ET)
        self.assertEqual(r["action"], "BATCH")
        self.assertTrue(r["rule"].startswith("stale"), r)
        fresh = (NOON_ET - dt.timedelta(minutes=5)).isoformat()
        self.assertEqual(ping.route(self.p0("ultron", surface="t", ts=fresh), NOON_ET)["action"], "PING")

    def test_kill_trips_are_never_capped_or_deduped(self):
        for i in range(8):
            ping.route(self.p0(f"agent-{i}"), NOON_ET)
        for _ in range(3):
            self.assertEqual(ping.route({"kind": "kill_trip", "lane": "linkedin-exec", "reason": "x"},
                                        NOON_ET)["action"], "PING")
        self.assertEqual(len(self.pings()), 9)

    def test_batch_appends_are_locked_and_whole(self):
        import threading
        errs = []

        def worker(k):
            try:
                for _ in range(10):
                    ping.route({"kind": "escalation", "severity": "P2", "from": f"w{k}", "headline": "x" * 200},
                               NOON_ET)
            except Exception as exc:
                errs.append(exc)
        ts = [threading.Thread(target=worker, args=(k,)) for k in range(4)]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        self.assertEqual(errs, [])
        self.assertEqual(len(self.batch()), 40)               # every line parses: nothing torn

    def test_route_waits_for_the_outbox_lock(self):
        import threading
        import time
        base = self.state() / "outbox"
        done = threading.Event()
        with ping._Lock(base / "outbox.lock"):
            th = threading.Thread(target=lambda: (ping.route(self.p0("ultron"), NOON_ET), done.set()))
            th.start()
            time.sleep(0.4)
            self.assertFalse(done.is_set(), "route() wrote while another writer held the outbox lock")
            self.assertEqual(self.pings(), [])
        th.join(10)
        self.assertTrue(done.is_set())
        self.assertEqual(len(self.pings()), 1)

    def test_ping_state_dir_refuses_inside_the_repo(self):
        os.environ["JARVIS_CC_STATE"] = str(Path(ping.__file__).resolve().parent / "state-here")
        with self.assertRaises(ping.PolicyError):
            ping.route(self.p0("ultron"), NOON_ET)

    def test_teams_text_restricted_carries_no_detail(self):
        rec = {"event": self.p0("ultron", headline="client Acme owes 40k, call 555-0100")}
        self.assertEqual(ping.teams_text(rec, restricted=True),
                         "P0 escalation from ultron. Details on the box (cockpit, tailnet).")
        self.assertIn("Acme", ping.teams_text(rec, restricted=False))
        forged = {"event": {"kind": "escalation", "severity": "P0; drop", "from": "Ultron <b>x</b>",
                            "headline": "secret"}}
        self.assertEqual(ping.teams_text(forged, True),
                         "P? escalation from unknown sender. Details on the box (cockpit, tailnet).")
        kill = {"event": {"kind": "kill_trip", "lanes": ["autoreply-email", "autoreply-teams", "../x"],
                          "reason": "injection_reply: text"}}
        self.assertEqual(ping.teams_text(kill, True),
                         "KILL TRIP: autoreply-email, autoreply-teams. Details on the box (cockpit, tailnet).")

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
