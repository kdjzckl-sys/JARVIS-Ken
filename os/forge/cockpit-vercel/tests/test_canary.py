"""The canary must be able to go RED (ruling, Enforcement 5).

The passing run lives in test_exporter (no canary anywhere). These tests open a
deliberate hole and prove each control catches the leak that comes through it:
  1. the canary check itself fails on a leaked payload,
  2. the closed schema rejects a free-text field (schema_invalid),
  3. with the schema holed open on purpose, the byte backstop still refuses the
     push (backstop_hit), writes NO snapshot, and escalates without the text.
"""
from __future__ import annotations

import copy
import json
import unittest
from unittest import mock

from _util import Tree, assert_no_canary, clean_guard
from exporter import sources as S
from exporter import validate


class CanaryCanFail(unittest.TestCase):
    def test_canary_check_goes_red_on_a_leak(self):
        leaked = json.dumps({"loop_id": "JARVIS-Sticky-2026-10-20-Zyntrax-Holloway"}).encode()
        with self.assertRaises(AssertionError):
            assert_no_canary(leaked)


class SchemaCatchesLeak(unittest.TestCase):
    def test_raw_task_name_is_schema_invalid(self):
        t = Tree()
        try:
            # Leak: pass scheduled-task names straight through instead of mapping them.
            leaky = {name: name for name in S.TASK_TO_LOOP}
            leaky["JARVIS-Sticky-2026-10-20-Zyntrax-Holloway"] = "JARVIS-Sticky-2026-10-20-Zyntrax-Holloway"
            with mock.patch.object(S, "TASK_TO_LOOP", leaky), \
                    mock.patch.object(S, "LOOP_ENUM", tuple(leaky.values())), \
                    mock.patch("exporter.backstop.run_guard", clean_guard):
                rc = t.run("snapshot")
            self.assertEqual(rc, 2)
            hb = t.heartbeat()
            self.assertEqual((hb["export_ok"], hb["error_code"]), (False, "schema_invalid"))
            self.assertFalse((t.sink / "snapshot.json").exists(), "a refused snapshot must not be written")
        finally:
            t.cleanup()


class BackstopCatchesSchemaHole(unittest.TestCase):
    def test_holed_schema_leak_is_refused_by_the_backstop(self):
        t = Tree()
        try:
            # Hole 1: the category enum becomes a free string (in memory only).
            holed = copy.deepcopy(validate.load_schema("snapshot.schema.json"))
            holed["$defs"]["category"] = {"type": "string"}
            holed_validator = validate.Validator(holed)
            # Hole 2: the categoriser returns the raw event title.
            with mock.patch.dict(validate._cache, {"snapshot.schema.json": holed_validator}), \
                    mock.patch.object(S, "categorize", lambda title, account, rules, defaults: str(title)), \
                    mock.patch("exporter.backstop.run_guard", clean_guard):
                rc = t.run("snapshot")
            self.assertEqual(rc, 2)
            hb = t.heartbeat()
            self.assertEqual((hb["export_ok"], hb["error_code"]), (False, "backstop_hit"))
            self.assertFalse((t.sink / "snapshot.json").exists())
            # Escalated on the bus, P1, with counts only.
            lines = [json.loads(x) for x in t.bus.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(lines), 1)
            self.assertEqual((lines[0]["type"], lines[0]["severity"]), ("escalate", "P1"))
            assert_no_canary(t.bus.read_bytes())
            assert_no_canary((t.state / "run.log").read_bytes())
            assert_no_canary((t.sink / "heartbeat.json").read_bytes())
        finally:
            t.cleanup()

    def test_escalation_is_rate_limited(self):
        t = Tree()
        try:
            holed = copy.deepcopy(validate.load_schema("snapshot.schema.json"))
            holed["$defs"]["category"] = {"type": "string"}
            with mock.patch.dict(validate._cache, {"snapshot.schema.json": validate.Validator(holed)}), \
                    mock.patch.object(S, "categorize", lambda title, account, rules, defaults: str(title)), \
                    mock.patch("exporter.backstop.run_guard", clean_guard):
                t.run("heartbeat")
                t.run("heartbeat")
            self.assertEqual(len(t.bus.read_text(encoding="utf-8").splitlines()), 1)
        finally:
            t.cleanup()

    def test_guard_block_alone_refuses(self):
        t = Tree()
        try:
            with mock.patch("exporter.backstop.run_guard", lambda p, r: ("blocked", ["identity.term"])):
                rc = t.run("snapshot")
            self.assertEqual(rc, 2)
            self.assertEqual(t.heartbeat()["error_code"], "backstop_hit")
        finally:
            t.cleanup()

    def test_guard_unavailable_fails_closed(self):
        t = Tree()
        try:
            with mock.patch("exporter.backstop.run_guard", lambda p, r: ("unavailable", [])):
                rc = t.run("snapshot")
            self.assertEqual(rc, 2)
            self.assertEqual(t.heartbeat()["error_code"], "guard_unavailable")
            self.assertFalse((t.sink / "snapshot.json").exists())
        finally:
            t.cleanup()


if __name__ == "__main__":
    unittest.main()
