"""A missing source is an ABSENT section (source_ts null, data null), never zeros."""
from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from _util import Tree, clean_guard, fixed_now
from exporter import export_snapshot as X
from exporter import sources as S
from exporter import validate


class EmptyBox(unittest.TestCase):
    def test_every_section_absent_and_valid(self):
        tmp = Path(tempfile.mkdtemp(prefix="cockpit-empty-"))
        try:
            (tmp / "repo").mkdir()
            cx = S.Ctx(root=tmp / "repo", now=fixed_now(), cc_state=tmp / "nocc", calendar_dir=tmp / "nocal",
                       fomc_snapshot=tmp / "nofomc.json")
            snap = X.build_snapshot(cx, 1)
            self.assertEqual(validate.snapshot_errors(snap), [])
            for name, sec in snap["sections"].items():
                self.assertEqual(sec, {"source_ts": None, "data": None}, name)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_missing_pieces_are_null_not_zero(self):
        t = Tree(with_cc=False, with_calendar=False, with_fomc=False)
        try:
            with mock.patch("exporter.backstop.run_guard", clean_guard):
                self.assertEqual(t.run("snapshot"), 0)
            s = t.snapshot()["sections"]
            for name in ("brief", "calendar", "markets"):
                self.assertEqual(s[name], {"source_ts": None, "data": None}, name)
            self.assertIsNone(s["approvals"]["data"]["queue"])          # no cc state: queue unknown, not empty
            lanes = {i["lane"] for i in s["lanes"]["data"]["items"]}
            self.assertEqual(lanes, {"cold-email"})                     # cc lanes omitted, not reported "off"
        finally:
            t.cleanup()

    def test_broken_source_does_not_take_the_snapshot_down(self):
        t = Tree()
        try:
            (t.paths["repo"] / "runtime" / "loop-health.json").write_text("{not json", encoding="utf-8")
            with mock.patch("exporter.backstop.run_guard", clean_guard):
                self.assertEqual(t.run("snapshot"), 0)
            s = t.snapshot()["sections"]
            self.assertEqual(s["loops"], {"source_ts": None, "data": None})
            self.assertIsNotNone(s["fleet"]["data"])
        finally:
            t.cleanup()


if __name__ == "__main__":
    unittest.main()
