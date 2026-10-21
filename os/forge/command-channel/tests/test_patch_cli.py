"""The staged jarvis-voice hunk (apply.py) and the CLI's deliberate omissions."""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import shutil
import sys
import unittest
from pathlib import Path

from _util import HERE, StateTest, email_payload

CC = HERE.parent
REAL_BUS = CC.parents[2] / "jarvis-voice" / "jarvis_voice" / "agent_bus.py"


def load_apply():
    spec = importlib.util.spec_from_file_location("cc_apply", CC / "apply.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["cc_apply"] = mod          # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


class TestApply(StateTest):
    def setUp(self):
        super().setUp()
        if not REAL_BUS.is_file():
            self.skipTest("jarvis-voice not present")
        self.ap = load_apply()
        self.target = self.tmp / "jarvis-voice"
        (self.target / "jarvis_voice").mkdir(parents=True)
        shutil.copyfile(REAL_BUS, self.target / "jarvis_voice" / "agent_bus.py")
        self.ap.MANIFEST = self.tmp / "MANIFEST.sha256"
        with contextlib.redirect_stdout(io.StringIO()):
            self.ap.freeze()

    def run_apply(self, *args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = self.ap.main(["--target-root", str(self.target), "--quiet-diff", *args])
        return rc, buf.getvalue()

    def test_dry_run_matches_once_and_writes_nothing(self):
        before = (self.target / "jarvis_voice" / "agent_bus.py").read_bytes()
        rc, out = self.run_apply()
        self.assertEqual(rc, 0, out)
        self.assertIn("hunk@", out)
        self.assertIn("matched once", out)
        self.assertEqual((self.target / "jarvis_voice" / "agent_bus.py").read_bytes(), before)
        self.assertFalse((self.target / "jarvis_voice" / "cc_ping.py").exists())

    def test_apply_installs_byte_identical_ping_and_compiles(self):
        rc, out = self.run_apply("--apply")
        self.assertEqual(rc, 0, out)
        installed = (self.target / "jarvis_voice" / "cc_ping.py").read_bytes()
        self.assertEqual(installed, (CC / "src" / "command_channel" / "ping.py").read_bytes())
        bus = (self.target / "jarvis_voice" / "agent_bus.py").read_bytes()
        self.assertIn(b"cc_ping.route_escalation(msg)", bus)
        self.assertEqual(bus.count(b"\r\n"), bus.count(b"\n"))          # CRLF kept, no mixed endings
        compile(bus.decode("utf-8"), "agent_bus.py", "exec")
        rc, out = self.run_apply("--apply")
        self.assertEqual(rc, 0)
        self.assertIn("already", out)

    def test_drift_refuses(self):
        self.ap.MANIFEST.write_text(self.ap.MANIFEST.read_text().replace(
            self.ap.MANIFEST.read_text()[:64], "0" * 64, 1))
        rc, out = self.run_apply()
        self.assertEqual(rc, 1)
        self.assertIn("drifted", out)

    def test_hook_routes_escalation_to_outbox(self):
        """Run the hook's own call against the installed module."""
        self.run_apply("--apply")
        spec = importlib.util.spec_from_file_location("cc_ping_installed",
                                                      self.target / "jarvis_voice" / "cc_ping.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod._now = lambda: self.now
        r = mod.route_escalation({"id": "m1", "from": "ultron", "severity": "P0", "headline": "x"})
        self.assertEqual(r["action"], "PING")
        self.assertTrue(Path(r["outbox"]).is_file())


class TestCli(StateTest):
    def cli(self, *args):
        from command_channel import cli          # from CC_SRC when mutating (see _util)
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                rc = cli.main(list(args))
            except SystemExit as e:
                rc = e.code
        return rc, out.getvalue(), err.getvalue()

    def test_no_decide_or_claim_subcommand(self):
        for sub in ("decide", "claim", "approve", "execute"):
            rc, _, _ = self.cli(sub, "x")
            self.assertEqual(rc, 2, sub)

    def test_stage_card_list_roundtrip(self):
        pf = self.tmp / "p.json"
        pf.write_text(json.dumps(email_payload()), "utf-8")
        rc, out, err = self.cli("stage", "--lane", "autoreply-email", "--action-type", "email.reply",
                                "--payload-file", str(pf), "--origin", "hermes-mail",
                                "--expires", "2026-10-21T20:00:00+00:00")
        self.assertEqual(rc, 0, err)
        item = json.loads(out)
        rc, out, _ = self.cli("card", item["id"])
        self.assertIn("pat@example.com", out)
        rc, out, _ = self.cli("list", "--status", "pending")
        self.assertEqual(json.loads(out)[0]["id"], item["id"])

    def test_autoreply_clear_refuses_without_tty(self):
        from command_channel import lanes
        lanes.trip("autoreply-email", "unit")
        rc, _, err = self.cli("lane", "clear", "autoreply-email", "--reason", "fixed it properly")
        self.assertEqual(rc, 1)
        # Under this harness stdin may report isatty() but deliver EOF; either refusal is correct.
        self.assertIn("REFUSED", err)
        self.assertTrue(lanes.is_killed("autoreply-email")[0])

    def test_ledger_verify_exit_code(self):
        rc, out, _ = self.cli("ledger", "verify")
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
