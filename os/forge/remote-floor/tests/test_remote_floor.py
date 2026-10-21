"""Behavioral tests for the remote-channel capability floor.

Copies jarvis-voice/jarvis_voice into a temp dir, applies the staged hunks there
with apply.py (the real tree is never written), imports the PATCHED package and
exercises it with stubs. Nothing is dispatched, opened or sent.

Run with the jarvis-voice venv:
    jarvis-voice/.venv/Scripts/python.exe -I -B -m unittest discover -s os/forge/remote-floor/tests
"""
from __future__ import annotations

import importlib
import shutil
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
FLOOR = HERE.parent
REPO = FLOOR.parents[2]
SRC_PKG = REPO / "jarvis-voice" / "jarvis_voice"

_TMP = None
orch_mod = None
sac_mod = None


def setUpModule():
    global _TMP, orch_mod, sac_mod
    _TMP = tempfile.mkdtemp(prefix="remote-floor-test-")
    root = Path(_TMP) / "jv"
    shutil.copytree(SRC_PKG, root / "jarvis_voice",
                    ignore=shutil.ignore_patterns("__pycache__", "*.bak", "*.pyc"))
    r = subprocess.run([sys.executable, "-I", "-B", str(FLOOR / "apply.py"), "--apply",
                        "--quiet-diff", "--target-root", str(root)],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError("apply into temp copy failed:\n" + r.stdout + r.stderr)
    sys.path.insert(0, str(root))
    for name in list(sys.modules):
        if name == "jarvis_voice" or name.startswith("jarvis_voice."):
            del sys.modules[name]
    orch_mod = importlib.import_module("jarvis_voice.orchestrator")
    sac_mod = importlib.import_module("jarvis_voice.subagent_client")
    assert str(root) in orch_mod.__file__, orch_mod.__file__


def tearDownModule():
    if _TMP:
        shutil.rmtree(_TMP, ignore_errors=True)


class _Stub:
    def __getattr__(self, name):
        return lambda *a, **k: None


def make_orch(calls):
    o = orch_mod.Orchestrator.__new__(orch_mod.Orchestrator)
    o.repo_root = REPO
    o.speaker = _Stub()
    o.on_speak = lambda text: None
    o._bus = _Stub()
    o._current_channel = "voice"
    o.subagent = types.SimpleNamespace(agents={c: object() for c in orch_mod._AGENT_CODENAMES})

    def fake_dispatch_async(client, codename, task, **kw):
        calls.append((codename, task, kw))
    orch_mod.dispatch_async = fake_dispatch_async
    return o


class OrchestratorFloor(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.o = make_orch(self.calls)

    def test_remote_dispatch_is_floored(self):
        for ch in ("teams", "sms", "email", "slack", "", "TEAMS"):
            self.calls.clear()
            res = self.o._keyword_path("ask mercedes to research widgets", channel=ch)
            self.assertEqual(res.action, "dispatch", ch)
            (code, task, kw), = self.calls
            self.assertEqual(kw.get("engine"), "claude", ch)
            self.assertEqual(kw.get("allowed_tools"), "Read Grep Glob WebSearch", ch)
            deny = kw.get("extra_disallowed") or ()
            for must in ("Bash", "WebFetch", "Write", "Edit", "Read(**/.env)",
                         "Read(//c/Users/lionelke/AppData/Local/hermes/**)"):
                self.assertIn(must, deny, (ch, must))

    def test_local_dispatch_unchanged(self):
        for ch in ("voice", "text"):
            self.calls.clear()
            self.o._keyword_path("ask mercedes to research widgets", channel=ch)
            (code, task, kw), = self.calls
            self.assertEqual(kw.keys() - {"on_done"}, set(), ch)

    def test_llm_path_dispatch_floored(self):
        self.o._classify_with_failover = lambda u: '{"action": "dispatch", "agent": "vision", "task": "x"}'
        self.o._llm_path("whatever", channel="teams")
        (code, task, kw), = self.calls
        self.assertEqual(kw.get("allowed_tools"), "Read Grep Glob WebSearch")

    def test_handoff_keeps_remote_floor(self):
        self.o._dispatch("mercedes", "research", channel="teams", text_responder=lambda m: None)
        on_done = self.calls[0][2]["on_done"]
        result = types.SimpleNamespace(response_text="Done.\n@handoff vision: dig deeper")
        on_done(result, None)
        self.assertEqual(len(self.calls), 2, self.calls)
        self.assertEqual(self.calls[1][0], "vision")
        self.assertIn("Bash", self.calls[1][2].get("extra_disallowed") or ())

    def test_dispatch_requires_channel(self):
        with self.assertRaises(TypeError):
            self.o._dispatch("mercedes", "research")

    def test_goal_writes_local_only(self):
        hit = []
        for fn in ("create_goal", "assign_goal", "run_goal", "remove_goal"):
            setattr(orch_mod.goals_write, fn, lambda *a, _f=fn, **k: hit.append(_f))
        orch_mod.goals_write.find_goal = lambda repo, ref: ("demo-goal", [])
        for utt in ("create a goal for stark to ship the thing",
                    "run the demo goal now",
                    "remove the demo goal",
                    "assign the demo goal to stark"):
            res = self.o._keyword_path(utt, channel="teams")
            self.assertIsNotNone(res, utt)
            self.assertEqual(res.spoken, orch_mod._LOCAL_ONLY_REPLY, utt)
        self.assertEqual(hit, [])

    def test_pull_up_local_only(self):
        opened = []
        orch_mod.open_url = lambda url, browser: opened.append(url) or True
        res = self.o._keyword_path("pull up youtube", channel="teams")
        self.assertEqual(res.spoken, orch_mod._LOCAL_ONLY_REPLY)
        self.assertEqual(opened, [])
        self.o._keyword_path("pull up youtube", channel="voice")
        self.assertEqual(len(opened), 1)

    def test_shell_still_voice_only(self):
        self.o.shell_cfg = types.SimpleNamespace(enabled=True)
        res = self.o._shell("dir", channel="teams")
        self.assertEqual(res.action, "noop")

    def test_fail_closed_channel_names(self):
        for ch in ("teams", "sms", "email", "slack", "", "Voice", "text "):
            self.assertTrue(orch_mod._is_remote(ch), repr(ch))
        for ch in ("voice", "text"):
            self.assertFalse(orch_mod._is_remote(ch), ch)

    def test_finalize_logs_length_only_for_remote(self):
        self.o._pending_auto_brief = None
        self.o._converse = None
        self.o._current_channel = "teams"
        with self.assertLogs("jarvis_voice.orchestrator", level="INFO") as cm:
            self.o._finalize(orch_mod.OrchestratorResult("noop", "SECRET-REPLY-TEXT", {}))
        self.assertFalse(any("SECRET-REPLY-TEXT" in line for line in cm.output), cm.output)


class SubagentDeny(unittest.TestCase):
    def _client(self):
        c = sac_mod.SubagentClient.__new__(sac_mod.SubagentClient)
        c.repo_root = REPO
        c._bus = _Stub()
        return c

    def test_extra_deny_reaches_argv(self):
        captured = {}

        class Stop(Exception):
            pass

        def fake_popen(cmd, **kw):
            captured["cmd"] = cmd
            raise Stop()
        old_popen = sac_mod.subprocess.Popen
        old_exe = sac_mod._resolve_claude_exe
        sac_mod.subprocess.Popen = fake_popen
        sac_mod._resolve_claude_exe = lambda *a, **k: "claude"
        try:
            with self.assertRaises(Stop):
                self._client().dispatch_claude(
                    "mercedes", "t", allowed_tools="Read Grep Glob WebSearch",
                    extra_disallowed=orch_mod._REMOTE_DENY)
        finally:
            sac_mod.subprocess.Popen = old_popen
            sac_mod._resolve_claude_exe = old_exe
        cmd = captured["cmd"]
        deny = cmd[cmd.index("--disallowedTools") + 1].split(",")
        for rule in orch_mod._REMOTE_DENY:
            self.assertIn(rule, deny)
        self.assertEqual(cmd[cmd.index("--allowedTools") + 1], "Read Grep Glob WebSearch")
        self.assertEqual(cmd[cmd.index("--permission-mode") + 1], "dontAsk")

    def test_comma_rule_refused(self):
        with self.assertRaises(RuntimeError):
            self._client().dispatch_claude("mercedes", "t", extra_disallowed=["Read(a,b)"])

    def test_deny_needs_claude_engine(self):
        with self.assertRaises(RuntimeError):
            sac_mod.dispatch_async(self._client(), "mercedes", "t",
                                   engine="hermes", extra_disallowed=["Bash"])


if __name__ == "__main__":
    unittest.main()
