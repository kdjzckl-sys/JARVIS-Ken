"""End-to-end exporter runs against the FAKE source tree."""
from __future__ import annotations

import json
import unittest
from unittest import mock

from _util import Tree, assert_no_canary, clean_guard
from exporter import validate


class ExporterEndToEnd(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = Tree()
        with mock.patch("exporter.backstop.run_guard", clean_guard):
            cls.rc = cls.t.run("snapshot")
        cls.snap = cls.t.snapshot()
        cls.hb = cls.t.heartbeat()
        cls.raw = (cls.t.sink / "snapshot.json").read_bytes()

    @classmethod
    def tearDownClass(cls):
        cls.t.cleanup()

    def test_pushed_and_valid(self):
        self.assertEqual(self.rc, 0)
        self.assertEqual(validate.snapshot_errors(self.snap), [])
        self.assertEqual(validate.heartbeat_errors(self.hb), [])
        self.assertTrue(self.hb["export_ok"])
        self.assertEqual(self.hb["error_code"], "none")
        self.assertEqual(self.hb["seq"], self.snap["seq"])

    def test_no_canary_in_snapshot_or_heartbeat(self):
        assert_no_canary(self.raw)
        assert_no_canary((self.t.sink / "heartbeat.json").read_bytes())
        assert_no_canary((self.t.sink / "heartbeats.jsonl").read_bytes())

    def test_no_canary_in_local_run_log(self):
        # The run log stays on the box, but it still must not copy source text.
        assert_no_canary((self.t.state / "run.log").read_bytes())

    def test_all_sections_present(self):
        absent = [k for k, v in self.snap["sections"].items() if v["data"] is None]
        self.assertEqual(absent, [])

    def test_pipeline_counts_by_stage_only(self):
        st = {s["stage"]: s["count"] for s in self.snap["sections"]["kpis"]["data"]["pipeline"]["stages"]}
        # 23 fake deals cycling sourced/contacted/meeting/won
        self.assertEqual((st["sourced"], st["contacted"], st["meeting"], st["won"]), (6, 6, 6, 5))
        self.assertEqual(st["other"], 0)

    def test_north_star(self):
        items = {i["os"]: i for i in self.snap["sections"]["north_star"]["data"]["items"]}
        self.assertEqual(items["torque"]["target"], 15)
        # 7 ET days of meetings (one per day) + calls on days 0, 3, 6 = 10
        self.assertEqual(items["torque"]["value"], 10)
        self.assertEqual(items["prism"]["value"], 1840)
        self.assertIsNone(items["outcry"]["value"])
        self.assertIsNone(items["outcry"]["source_ts"])
        self.assertIsNone(items["anvil"]["value"])
        # BALLAST: held/total only. Two non-negotiables in the fake spec.
        self.assertEqual(items["ballast"]["target"], 2)
        self.assertIn(items["ballast"]["value"], (0, 1, 2))

    def test_loops_closed_enum_and_unlisted(self):
        d = self.snap["sections"]["loops"]["data"]
        ids = {i["loop_id"] for i in d["items"]}
        self.assertNotIn("JARVIS-Sticky-2026-10-20-Zyntrax-Holloway", ids)
        self.assertEqual(d["unlisted"]["total"], 2)            # the sticky task + an undeclared task
        self.assertIn("agent-chairman", ids)
        self.assertTrue(all(i["os"] in ("torque", "prism", "outcry", "anvil", "ballast", "kernel") for i in d["items"]))

    def test_fleet_buckets(self):
        d = self.snap["sections"]["fleet"]["data"]
        self.assertEqual(len(d["by_os"]), 6)
        for o in d["by_os"]:
            self.assertEqual(len(o["hours"]), 24)
            self.assertEqual(sum(h["ok"] + h["fail"] for h in o["hours"]), o["runs"])
        torque = next(o for o in d["by_os"] if o["os"] == "torque")
        agents = {a["agent"] for a in torque["agents"]}
        self.assertIn("other", agents)                          # aston-content is a loop alias, not an agent
        self.assertGreater(torque["fails"], 0)                  # dyno errors

    def test_approvals_counts(self):
        a = self.snap["sections"]["approvals"]["data"]
        q = {x["lane"]: x for x in a["queue"]}
        self.assertEqual(q["autoreply-email"]["pending"], 2)
        self.assertEqual(q["linkedin-exec"]["pending"], 1)
        self.assertEqual(q["autoreply-email"]["oldest_pending_age_min"], 65)
        esc = {e["severity"]: e["count"] for e in a["escalations"]}
        self.assertEqual(esc, {"P0": 0, "P1": 1, "P2": 0, "P3": 0})   # the P0 is answered
        self.assertEqual(a["questions"], 1)

    def test_brief_skeleton(self):
        b = self.snap["sections"]["brief"]["data"]
        self.assertEqual((b["sections"], b["stale_sections"], b["missing_sections"]), (4, 1, 1))
        self.assertEqual((b["needs_kenneth"], b["sent_as_you"]), (2, 1))

    def test_calendar_blocks(self):
        c = self.snap["sections"]["calendar"]["data"]
        self.assertEqual(len(c["blocks"]), 8)                   # all-day event excluded
        cats = [b["category"] for b in c["blocks"]]
        self.assertEqual(cats[1], "class")
        self.assertIn("call", cats)
        self.assertGreaterEqual(c["conflicts_24h"], 3)          # canary lunch / lecture / discovery call overlap
        for b in c["blocks"]:
            self.assertEqual(sorted(b), ["category", "conflict", "end", "start"])

    def test_lanes(self):
        items = {i["lane"]: i for i in self.snap["sections"]["lanes"]["data"]["items"]}
        cold = items["cold-email"]
        self.assertEqual((cold["mode"], cold["kill_switch"], cold["cap"]), ("live", "up", 10))
        self.assertEqual((cold["executed_today"], cold["denied_today"]), (3, 1))
        self.assertIsNotNone(cold["last_action_ts"])
        for lane in ("autoreply-email", "autoreply-teams", "linkedin-exec"):
            self.assertIn(lane, items)
            self.assertEqual(items[lane]["mode"], "off")        # never enabled in the fake state

    def test_markets_numbers_only(self):
        f = self.snap["sections"]["markets"]["data"]["fomc"]
        self.assertEqual(f["days_away"], 6)
        self.assertEqual(f["market"]["p_hold"], 0.9)
        self.assertNotIn("drivers_tightening", json.dumps(self.snap))

    def test_canonical_bytes(self):
        self.assertEqual(self.raw, json.dumps(self.snap, sort_keys=True, separators=(",", ":")).encode("ascii"))


class RealGuard(unittest.TestCase):
    """One run through the real revolver egress guard (node). Proves the wire
    vocabulary does not trip the identity rules on Kenneth's own entity names."""

    def test_real_guard_passes_fake_snapshot(self):
        t = Tree()
        try:
            rc = t.run("snapshot")
            log = [json.loads(ln) for ln in (t.state / "run.log").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(rc, 0, msg=json.dumps(log[-1].get("backstop")))
            self.assertEqual(log[-1]["backstop"]["guard_rules"], [])
            assert_no_canary((t.sink / "snapshot.json").read_bytes())
        finally:
            t.cleanup()


if __name__ == "__main__":
    unittest.main()
