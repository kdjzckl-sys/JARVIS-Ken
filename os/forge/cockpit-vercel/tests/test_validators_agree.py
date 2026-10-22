"""exporter/validate.py and web/lib/validate.ts must agree on every case.

The exporter validates before pushing and the app re-validates after reading;
if the two interpreters drift, one side accepts what the other refuses."""
from __future__ import annotations

import copy
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from _util import HERE, Tree, clean_guard
from exporter import validate


def mutations(snap: dict, hb: dict) -> list[tuple[str, str, object]]:
    cases: list[tuple[str, str, object]] = [("valid snapshot", "snapshot", snap), ("valid heartbeat", "heartbeat", hb)]

    def m(label, fn, schema="snapshot", base=None):
        v = copy.deepcopy(base if base is not None else snap)
        fn(v)
        cases.append((label, schema, v))

    m("extra top key", lambda v: v.__setitem__("note", "hi"))
    m("extra section key", lambda v: v["sections"].__setitem__("crm", {"source_ts": None, "data": None}))
    m("missing section", lambda v: v["sections"].pop("markets"))
    m("half-absent section", lambda v: v["sections"]["markets"].__setitem__("data", None))
    m("free string in enum slot", lambda v: v["sections"]["loops"]["data"]["items"][0].__setitem__("loop_id", "JARVIS-Sticky-x"))
    m("bad os", lambda v: v["sections"]["fleet"]["data"]["by_os"][0].__setitem__("os", "auctus"))
    m("ts with millis", lambda v: v.__setitem__("generated_at", "2026-10-22T18:30:00.000Z"))
    m("ts trailing newline", lambda v: v.__setitem__("generated_at", "2026-10-22T18:30:00Z\n"))
    m("ts offset", lambda v: v.__setitem__("generated_at", "2026-10-22T18:30:00+00:00"))
    m("negative count", lambda v: v["sections"]["fleet"]["data"]["by_os"][0].__setitem__("runs", -1))
    m("float count", lambda v: v["sections"]["fleet"]["data"]["by_os"][0].__setitem__("runs", 1.5))
    m("integral float count", lambda v: v["sections"]["fleet"]["data"]["by_os"][0].__setitem__("runs", 3.0))
    m("bool as count", lambda v: v["sections"]["fleet"]["data"]["by_os"][0].__setitem__("runs", True))
    m("cost over max", lambda v: v["sections"]["fleet"]["data"]["by_os"][0].__setitem__("cost_usd", 1e9))
    m("23 hours", lambda v: v["sections"]["fleet"]["data"]["by_os"][0]["hours"].pop())
    m("prob over 1", lambda v: v["sections"]["markets"]["data"]["fomc"].__setitem__("p_hold", 1.2))
    m("string number", lambda v: v["sections"]["markets"]["data"]["fomc"].__setitem__("expected_bp", "5"))
    m("version const", lambda v: v.__setitem__("v", 2))
    m("seq zero", lambda v: v.__setitem__("seq", 0))
    m("null where required", lambda v: v["sections"]["calendar"]["data"].__setitem__("blocks", None))
    m("extra key in block", lambda v: v["sections"]["calendar"]["data"]["blocks"][0].__setitem__("title", "x"))
    m("category text", lambda v: v["sections"]["calendar"]["data"]["blocks"][0].__setitem__("category", "Lunch"))
    m("array not object", lambda v: v.__setitem__("sections", []))
    m("whole thing null", lambda v: v.clear())
    m("hb extra key", lambda v: v.__setitem__("host", "x"), "heartbeat", hb)
    m("hb bad code", lambda v: v.__setitem__("error_code", "oops"), "heartbeat", hb)
    m("hb ok as string", lambda v: v.__setitem__("export_ok", "true"), "heartbeat", hb)
    return cases


class Agree(unittest.TestCase):
    def test_same_verdict_on_every_case(self):
        node = shutil.which("node")
        if node is None:
            self.skipTest("node not on PATH")
        t = Tree()
        tmp = Path(tempfile.mkdtemp(prefix="cockpit-corpus-"))
        try:
            with mock.patch("exporter.backstop.run_guard", clean_guard):
                t.run("snapshot")
            cases = mutations(t.snapshot(), t.heartbeat())
            corpus = tmp / "corpus.json"
            corpus.write_text(json.dumps([{"schema": s, "value": v} for _, s, v in cases]), encoding="utf-8")
            r = subprocess.run([node, "--experimental-strip-types", "--no-warnings", str(HERE / "validate_corpus.mts"),
                                str(corpus)], capture_output=True, timeout=120)
            self.assertEqual(r.returncode, 0, r.stderr.decode(errors="replace")[-2000:])
            web = json.loads(r.stdout)
            py = [(validate.snapshot_errors(v) if s == "snapshot" else validate.heartbeat_errors(v)) == []
                  for _, s, v in cases]
            for (label, _, _), a, b in zip(cases, py, web):
                self.assertEqual(a, b, f"validators disagree on: {label} (python={a}, web={b})")
            self.assertTrue(py[0] and py[1])
            self.assertEqual(sum(py), 3, "only the two valid fixtures and the integral float may pass")
        finally:
            t.cleanup()
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
