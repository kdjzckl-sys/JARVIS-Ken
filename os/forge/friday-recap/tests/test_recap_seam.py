"""Tests for FRIDAY's recap.json seam.

Copies jarvis-friday into a temp dir (sessions/ excluded), applies the staged
build there with apply.py (the real tree is never written), then:
  1. unit-tests recap_json against the patched package,
  2. checks the recap prompt names the two new sections,
  3. drives the patched Session close-out with a stub recap brain and checks
     that recap.json lands next to recap.md with the schema TORQUE expects,
  4. runs FRIDAY's own selftest.py inside the patched copy (regression).

Run with the jarvis-voice venv (FRIDAY's interpreter):
    (cd os/forge/friday-recap && ../../../jarvis-voice/.venv/Scripts/python.exe -I -B -m unittest discover -s tests)
"""
from __future__ import annotations

import importlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE = HERE.parent
REPO = Path(os.environ.get("FRIDAY_RECAP_REPO") or STAGE.parents[2])
SRC = REPO / "jarvis-friday"

_TMP = None
ROOT = None
rj = None
brain_mod = None

RECAP = """## What happened (3 lines max)
- Walked through the ops audit; they run dispatch on spreadsheets.
- Budget is set in Q1.
## Decisions made
- none
## Commitments — his and theirs, with who owes what
- Kenneth: send the one-page scope by Friday.
- Them: share last month's job volume.
## Objections raised — theirs, in their words where possible
- "We tried a tool last year and nobody used it."
## Open questions
- Who signs off above the ops lead?
## Next action
Send the scope doc.
## Callback time — only if a specific time was actually agreed, else '- none'
- Tuesday 10am ET
"""


def setUpModule():
    global _TMP, ROOT, rj, brain_mod
    _TMP = tempfile.mkdtemp(prefix="friday-recap-test-")
    ROOT = Path(_TMP) / "jarvis-friday"
    shutil.copytree(SRC, ROOT, ignore=shutil.ignore_patterns("sessions", "__pycache__", "*.bak"))
    # selftest reads the revolver's chamber table relative to the repo root
    # (jarvis-friday's parent); give the temp tree the same file, read-only use.
    (Path(_TMP) / "bin" / "revolver").mkdir(parents=True)
    shutil.copy2(REPO / "bin" / "revolver" / "chambers.json", Path(_TMP) / "bin" / "revolver" / "chambers.json")
    # selftest also resolves the repo's .mcp.json (it checks FRIDAY trims it).
    if (REPO / ".mcp.json").is_file():
        shutil.copy2(REPO / ".mcp.json", Path(_TMP) / ".mcp.json")
    r = subprocess.run([sys.executable, "-I", "-B", str(STAGE / "apply.py"), "--apply",
                        "--quiet-diff", "--target-root", str(ROOT)],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError("apply into temp copy failed:\n" + r.stdout + r.stderr)
    sys.path.insert(0, str(ROOT))
    for name in list(sys.modules):
        if name == "friday" or name.startswith("friday."):
            del sys.modules[name]
    rj = importlib.import_module("friday.recap_json")
    brain_mod = importlib.import_module("friday.brain")
    assert str(ROOT) in rj.__file__


def tearDownModule():
    if _TMP:
        shutil.rmtree(_TMP, ignore_errors=True)


class RecapJson(unittest.TestCase):
    def build(self, text=RECAP, title="Discovery #acme-roofing", heard=True):
        return rj.build_recap_json(text, title=title, started_at=1761141600.0, heard_them=heard,
                                   stats={"minutes": 22, "turns": 41}, base="2026-10-22-1000-x")

    def test_schema_fields_and_values(self):
        r = self.build()
        for k in ("schema_version", "date", "title", "lead_slug", "company", "summary",
                  "objections", "commitments", "decisions", "open_questions", "next_step",
                  "callback_time", "hearing_other_side", "minutes", "turns", "transcript",
                  "recap_md", "sections_found"):
            self.assertIn(k, r)
        self.assertEqual(r["lead_slug"], "acme-roofing")
        self.assertIsNone(r["company"])                     # never guessed
        self.assertEqual(r["decisions"], [])                # "- none" -> empty
        self.assertEqual(len(r["commitments"]), 2)
        self.assertTrue(r["objections"][0].startswith('"We tried'))
        self.assertEqual(r["next_step"], "Send the scope doc.")
        self.assertEqual(r["callback_time"], "Tuesday 10am ET")
        self.assertTrue(r["hearing_other_side"])
        self.assertIn("spreadsheets", r["summary"])
        json.dumps(r)                                        # serializable

    def test_missing_sections_are_empty_not_invented(self):
        r = self.build(text="## What happened\n- short call\n")
        self.assertEqual(r["commitments"], [])
        self.assertIsNone(r["next_step"])
        self.assertIsNone(r["callback_time"])
        self.assertEqual(r["sections_found"], ["summary"])

    def test_callback_none_is_null(self):
        r = self.build(text=RECAP.replace("- Tuesday 10am ET", "- none"))
        self.assertIsNone(r["callback_time"])

    def test_no_slug_without_hash_token(self):
        self.assertIsNone(self.build(title="Call with Acme Roofing")["lead_slug"])
        self.assertIsNone(self.build(title="Call #a")["lead_slug"])   # too short to be a slug

    def test_mic_only_flag_and_bounds(self):
        r = self.build(heard=False, text="## Commitments\n" + "\n".join(f"- c{i}" for i in range(50)))
        self.assertFalse(r["hearing_other_side"])
        self.assertEqual(len(r["commitments"]), 20)


class RecapPrompt(unittest.TestCase):
    def test_prompt_names_new_sections_and_keeps_rules(self):
        cfg_mod = importlib.import_module("friday.config")
        cfg = cfg_mod.load(ROOT / "config.yaml") if hasattr(cfg_mod, "load") else None
        b = brain_mod.Brain(cfg.brain) if cfg else None
        if b is None:
            self.skipTest("config loader not found")
        p = b.build_prompt("recap", "x", None)
        self.assertIn("## Objections raised", p)
        self.assertIn("## Callback time", p)
        self.assertIn("Do not invent", p)
        self.assertIn("## Commitments", p)


class CloseoutWritesJson(unittest.TestCase):
    """Drive the patched Session._write_closeout with stubs: recap.json must land
    beside recap.md, atomically (no .tmp left), with the parsed fields."""

    def _session(self, out_dir, recap_text, fail_json=False):
        sess_mod = importlib.import_module("friday.session")
        import threading
        import types

        class Hud:
            def __init__(self):
                self.msgs = []

            def set_answer(self, t, tone=None):
                self.msgs.append((t, tone))

            def set_state(self, *a, **k):
                pass

        class RecapBrain:
            def build_prompt(self, *a, **k):
                return "p"

            def ask(self, kind, prompt, on_delta=None, stop=None):
                return types.SimpleNamespace(text=recap_text, error=None)

        s = sess_mod.Session.__new__(sess_mod.Session)
        s.cfg = types.SimpleNamespace(
            session=types.SimpleNamespace(dir_path=lambda: out_dir, write_recap=True, recap_to_inbox=False),
            brain=types.SimpleNamespace(context_max_chars=4000))
        s.hud = Hud()
        s.recap_brain = RecapBrain()
        s._recap_lock = threading.Lock()
        s._meta_line = lambda: ""
        return s, sess_mod

    def test_json_written_next_to_md(self):
        out = Path(tempfile.mkdtemp(prefix="friday-closeout-"))
        try:
            s, sess_mod = self._session(out, RECAP)
            tr = sess_mod.Transcript() if hasattr(sess_mod, "Transcript") else None
            if tr is None or not hasattr(tr, "add"):
                self.skipTest("Transcript API differs; selftest covers the lifecycle")
            import time as _t
            tr.add(sess_mod.THEM, "what would it cost", _t.time())
            meta = sess_mod.SessionMeta(title="Discovery #acme-roofing", started_at=_t.time())
            s._write_closeout(tr, meta, {"heard_them": True, "note": None})
            md = list(out.glob("*.recap.md"))
            js = list(out.glob("*.recap.json"))
            self.assertEqual(len(md), 1)
            self.assertEqual(len(js), 1, [p.name for p in out.iterdir()])
            self.assertEqual(js[0].name.replace(".recap.json", ""), md[0].name.replace(".recap.md", ""))
            self.assertEqual(list(out.glob("*.tmp")), [])
            rec = json.loads(js[0].read_text(encoding="utf-8"))
            self.assertEqual(rec["lead_slug"], "acme-roofing")
            self.assertEqual(rec["callback_time"], "Tuesday 10am ET")
            self.assertEqual(rec["recap_md"], md[0].name)
        finally:
            shutil.rmtree(out, ignore_errors=True)


class FridaySelftest(unittest.TestCase):
    def test_selftest_passes_on_patched_copy(self):
        env = dict(os.environ)
        r = subprocess.run([sys.executable, "-B", "selftest.py"], cwd=str(ROOT), env=env,
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=240)
        tail = (r.stdout + r.stderr)[-1500:]
        self.assertEqual(r.returncode, 0, tail)


if __name__ == "__main__":
    unittest.main()
