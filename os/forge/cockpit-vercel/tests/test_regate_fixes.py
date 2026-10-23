"""Regression tests for ultron's 2026-10-22 re-gate fixes (P2-1, P3-2, P3-3, P3-4, P1-1, P1-2)."""
from __future__ import annotations

import json
import subprocess
import unittest
from pathlib import Path
from unittest import mock

import _util  # noqa: F401  (puts the package on sys.path; ultron 10-22 R-5)
from exporter import backstop as B
from exporter import sources as S

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


class CcChildEnv(unittest.TestCase):
    """P2-1: the default state dir must NOT be passed as an override."""

    def test_default_path_sets_no_override(self):
        with mock.patch.dict("os.environ", {"LOCALAPPDATA": "C:/LAD"}):
            self.assertEqual(S.cc_child_state_env(Path("C:/LAD/jarvis/command-channel")), {})

    def test_scratch_path_keeps_override(self):
        with mock.patch.dict("os.environ", {"LOCALAPPDATA": "C:/LAD"}):
            env = S.cc_child_state_env(Path("C:/tmp/scratch-cc"))
        self.assertEqual(env, {"JARVIS_CC_STATE": str(Path("C:/tmp/scratch-cc"))})

    def test_no_localappdata_keeps_override(self):
        with mock.patch.dict("os.environ", {}, clear=True):
            self.assertIn("JARVIS_CC_STATE", S.cc_child_state_env(Path("C:/x")))

    def test_child_env_for_default_has_no_override(self):
        seen = {}

        def fake_run(cmd, **kw):
            seen.update(kw["env"])
            return subprocess.CompletedProcess(cmd, 0, b"[]", b"")

        with mock.patch.dict("os.environ", {"LOCALAPPDATA": "C:/LAD"}), \
                mock.patch.object(S.subprocess, "run", fake_run):
            S.cc_lane_status(Path("C:/LAD/jarvis/command-channel"))
        self.assertNotIn("JARVIS_CC_STATE", seen)


class GuardThinning(unittest.TestCase):
    """P3-4: a guard whose denylist failed to build is unavailable, never clean."""

    def _run(self, verdict: dict, code: int):
        fake = subprocess.CompletedProcess([], code, json.dumps(verdict).encode(), b"")
        with mock.patch.object(B.shutil, "which", return_value="node"), \
                mock.patch.object(B.subprocess, "run", return_value=fake), \
                mock.patch.object(Path, "is_file", return_value=True):
            return B.run_guard(b"{}", ROOT)

    def test_problems_make_it_unavailable(self):
        state, _ = self._run({"ok": True, "findings": [], "denylistProblems": ["boom"]}, 0)
        self.assertEqual(state, "unavailable")

    def test_real_block_beats_denylist_problems(self):
        state, rules = self._run({"ok": False, "findings": [{"rule": "x"}], "denylistProblems": ["boom"]}, 2)
        self.assertEqual(state, "blocked")
        self.assertEqual(rules, ["x"])

    def test_clean_without_problems(self):
        state, _ = self._run({"ok": True, "findings": [], "denylistProblems": []}, 0)
        self.assertEqual(state, "clean")


class StoreAndRunbook(unittest.TestCase):
    """P3-3 / P1-1 / P1-2 are text artifacts; pin the properties that matter."""

    def test_seq_upper_bound_on_both_tables(self):
        sql = (ROOT / "store" / "schema.sql").read_text(encoding="utf-8")
        self.assertEqual(sql.count("seq <= 9007199254740991"), 2)

    def test_roles_created_in_sql_not_console(self):
        sql = (ROOT / "store" / "roles.sql").read_text(encoding="utf-8")
        self.assertIn("create role cockpit_writer login", sql)
        self.assertIn("create role cockpit_reader login", sql)
        self.assertNotIn("revoke neon_superuser", sql)
        self.assertIn("pg_auth_members", sql)
        self.assertIn("drop owned by cockpit_writer, cockpit_reader", sql)     # R-2: recovery that works
        self.assertIn("\\password cockpit_writer", sql)                        # R-6: no plaintext in the editor
        body = sql.split("-- ---------------------------------------------------------------- VERIFY")[0]
        self.assertNotIn("password '", "\n".join(ln for ln in body.splitlines() if not ln.lstrip().startswith("--")))

    def test_runbook_never_connects_git(self):
        md = (ROOT / "SETUP.md").read_text(encoding="utf-8")
        self.assertNotIn("New project from this repo", md)
        self.assertIn("Never connect a Git repository", md)
        self.assertIn("vercel deploy --debug", md)                          # R-1: first deploy is a preview
        self.assertNotIn("vercel deploy --prod --debug", md)
        self.assertIn("Only select repositories", md)                       # R-1: preventive, not detective
        self.assertIn("Never pass `--yes`", md)
        self.assertNotIn("Roles, then New role", md)

    def test_vercelignore_is_an_allowlist(self):
        lines = [ln.strip() for ln in (ROOT / "web" / ".vercelignore").read_text(encoding="utf-8").splitlines()
                 if ln.strip() and not ln.startswith("#")]
        self.assertEqual(lines[0], "/*")
        allowed = {ln[2:] for ln in lines[1:]}
        for bad in (".env.development.local", ".preview-state", ".next", "node_modules", "tsconfig.tsbuildinfo"):
            self.assertNotIn(bad, allowed)
        self.assertTrue(all(ln.startswith("!/") for ln in lines[1:]))


if __name__ == "__main__":
    unittest.main()
