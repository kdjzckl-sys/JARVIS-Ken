"""seq only increases; sinks refuse regressions; size ceiling and 3x jump; retention."""
from __future__ import annotations

import datetime as dt
import json
import unittest
from unittest import mock

from _util import Tree, clean_guard
from exporter import export_snapshot as X
from exporter import sinks


class Seq(unittest.TestCase):
    def test_seq_increases_across_modes(self):
        t = Tree()
        try:
            with mock.patch("exporter.backstop.run_guard", clean_guard):
                t.run("heartbeat")
                t.run("snapshot")
                t.run("heartbeat")
            self.assertEqual(t.heartbeat()["seq"], 3)
            self.assertEqual(t.snapshot()["seq"], 2)
            hist = [json.loads(x)["seq"] for x in (t.sink / "heartbeats.jsonl").read_text().splitlines()]
            self.assertEqual(hist, [1, 2, 3])
        finally:
            t.cleanup()

    def test_heartbeat_mode_never_writes_a_snapshot(self):
        t = Tree()
        try:
            with mock.patch("exporter.backstop.run_guard", clean_guard):
                self.assertEqual(t.run("heartbeat"), 0)
            self.assertFalse((t.sink / "snapshot.json").exists())
        finally:
            t.cleanup()

    def test_file_sink_refuses_regression(self):
        t = Tree()
        try:
            s = sinks.FileSink(t.sink)
            s.write_snapshot(5, {}, b'{"seq":5}')
            with self.assertRaises(sinks.SinkError) as cm:
                s.write_snapshot(5, {}, b'{"seq":5}')
            self.assertEqual(cm.exception.code, "seq_regression")
            hb = {"v": 1, "seq": 9, "generated_at": "2026-10-22T18:00:00Z", "export_ok": True, "error_code": "none"}
            s.write_heartbeat(hb, X.canonical(hb))
            with self.assertRaises(sinks.SinkError):
                s.write_heartbeat({**hb, "seq": 8}, X.canonical({**hb, "seq": 8}))
        finally:
            t.cleanup()

    def test_state_regression_cannot_reuse_a_pushed_seq(self):
        t = Tree()
        try:
            with mock.patch("exporter.backstop.run_guard", clean_guard):
                t.run("snapshot")
                (t.state / "state.json").write_text(json.dumps({"seq": 0}), encoding="utf-8")   # rolled-back state
                rc = t.run("snapshot")
            self.assertEqual(rc, 3)                                  # the sink refuses; nothing replaced
            self.assertEqual(t.snapshot()["seq"], 1)
        finally:
            t.cleanup()

    def test_heartbeat_retention_is_seven_days(self):
        t = Tree()
        try:
            s = sinks.FileSink(t.sink)
            base = dt.datetime(2026, 10, 1, tzinfo=dt.timezone.utc)
            for i in range(12):
                ts = (base + dt.timedelta(days=i)).strftime("%Y-%m-%dT%H:%M:%SZ")
                hb = {"v": 1, "seq": i + 1, "generated_at": ts, "export_ok": True, "error_code": "none"}
                s.write_heartbeat(hb, X.canonical(hb))
            kept = [json.loads(x)["generated_at"] for x in (t.sink / "heartbeats.jsonl").read_text().splitlines()]
            self.assertEqual(kept[0], "2026-10-05T00:00:00Z")
            self.assertEqual(len(kept), 8)
        finally:
            t.cleanup()


class Size(unittest.TestCase):
    def test_over_64kb_refused(self):
        t = Tree()
        try:
            with mock.patch.object(X, "MAX_BYTES", 2000), mock.patch("exporter.backstop.run_guard", clean_guard):
                rc = t.run("snapshot")
            self.assertEqual(rc, 2)
            self.assertEqual(t.heartbeat()["error_code"], "size_exceeded")
        finally:
            t.cleanup()

    def test_threefold_jump_refused_until_rebased(self):
        t = Tree()
        try:
            with mock.patch("exporter.backstop.run_guard", clean_guard):
                t.run("snapshot")
                st = json.loads((t.state / "state.json").read_text())
                st["last_snapshot_bytes"] = 1000
                (t.state / "state.json").write_text(json.dumps(st))
                self.assertEqual(t.run("snapshot"), 2)
                self.assertEqual(t.heartbeat()["error_code"], "size_jump")
                X.main(["rebase-size", "--state-dir", str(t.state)])
                self.assertEqual(t.run("snapshot"), 0)
        finally:
            t.cleanup()


if __name__ == "__main__":
    unittest.main()
