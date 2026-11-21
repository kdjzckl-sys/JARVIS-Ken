#!/usr/bin/env python3
"""ultron regate 6 RG6-P1-2: pinned NAMES must resolve to pinned CODE.

    python -I os/forge/st-autosend/test_regate6_origin.py

Temp dirs only. Every plant ultron measured (a package dir that becomes the gate, a stdlib-named
module in a gate dir, a .pyd shadow, a stray .pth) must refuse; the clean set must pass.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import policy as P  # noqa: E402
import run as R  # noqa: E402

VENV = Path(r"C:\Users\lionelke\browser-use-agent\.venv")


def _w(p: Path, text: str) -> Path:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def _mod(name, file=None, path=None):
    m = types.ModuleType(name)
    m.__file__ = file
    if path is not None:
        m.__path__ = path
    return m


class TmpCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="rg6-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)


class ExactLoading(TmpCase):
    def test_package_dir_beats_the_file_by_name_but_not_by_exact_path(self):
        d = self.tmp / "gates"
        _w(d / "gate.py", "WHO = 'file'\n")
        _w(d / "gate" / "__init__.py", "WHO = 'package'\n")
        ctrl = subprocess.run([sys.executable, "-I", "-c",
                               f"import sys; sys.path.insert(0, {str(d)!r}); import gate; print(gate.WHO)"],
                              capture_output=True, text=True, timeout=60)
        self.assertEqual(ctrl.stdout.strip(), "package", ctrl.stderr)      # the plant is real
        mod, _ = P._scoped(d, "gate")
        self.assertEqual(mod.WHO, "file")

    def test_siblings_bind_to_the_exact_file_and_sys_path_is_restored(self):
        a = self.tmp / "a"
        b = self.tmp / "b"
        _w(a / "score.py", "X = 'pinned'\n")
        _w(b / "score" / "__init__.py", "X = 'decoy'\n")
        _w(b / "gate.py", "import os, sys\nsys.path.insert(0, os.path.dirname(__file__))\n"
                          "import score as sc\nWHO = sc.X\n")
        before = list(sys.path)
        mod, fam = P._scoped(b, "gate", deps=(("score", a / "score.py"),))
        self.assertEqual(mod.WHO, "pinned")
        self.assertEqual(Path(fam["score"].__file__).resolve(), (a / "score.py").resolve())
        self.assertEqual(sys.path, before)
        self.assertNotIn("score", {k for k, v in sys.modules.items()
                                   if getattr(v, "__file__", "") and str(self.tmp) in str(v.__file__)})

    def test_missing_pinned_file_is_gate_unavailable(self):
        with self.assertRaises(P.GateUnavailable):
            P._scoped(self.tmp, "nope")

    def test_real_gates_load_from_their_pinned_files(self):
        self.assertEqual(P.preload_gates(), [])
        hv_fam = P._MODS["human_voice.family"]
        self.assertEqual(Path(hv_fam["score"].__file__).resolve(), (P.SLOP / "score.py").resolve())
        self.assertEqual(Path(hv_fam["_lib"].__file__).resolve(), (P.SLOP / "_lib.py").resolve())
        self.assertEqual(Path(P._MODS["human_voice"].__file__).resolve(), (P.OUTBOUND / "human_voice.py").resolve())
        og = P._MODS["outreach_gate.family"]
        self.assertEqual(Path(og["score"].__file__).resolve(), (P.OUTREACH / "score.py").resolve())
        sd = P._MODS["send_day.family"]
        self.assertEqual(Path(sd["gate"].__file__).resolve(), (P.OUTREACH / "gate.py").resolve())
        self.assertIsNot(hv_fam["score"], og["score"])                     # the CLASH split holds

    def test_bound_puts_the_family_in_place_and_restores(self):
        P.human_voice()
        fam = P._MODS["human_voice.family"]
        outer = sys.modules.get("score")
        with P._bound("human_voice"):
            self.assertIs(sys.modules["score"], fam["score"])
            self.assertIs(sys.modules["_lib"], fam["_lib"])
            self.assertIsNotNone(P._MODS["human_voice"]._slop_rules())
        self.assertIs(sys.modules.get("score"), outer)


class OriginAudit(TmpCase):
    def _audit(self, mods, pinned=()):
        return R.origin_problems(mods=mods, pinned=list(pinned), repo=self.tmp / "repo",
                                 base_prefix=self.tmp / "py", allowed=[])

    def test_package_init_under_repo_refuses(self):
        f = _w(self.tmp / "repo" / "os" / "career" / "outreach" / "gate" / "__init__.py", "")
        r = self._audit([_mod("gate", str(f))])
        self.assertTrue(any("__init__.py" in x for x in r), r)

    def test_stdlib_named_module_in_a_gate_dir_refuses(self):
        f = _w(self.tmp / "repo" / "bin" / "slop" / "unicodedata.py", "")
        r = self._audit([_mod("unicodedata", str(f))])
        self.assertTrue(any("not pinned" in x for x in r), r)

    def test_pyd_shadow_refuses(self):
        pyd = _w(self.tmp / "repo" / "bin" / "outbound" / "human_voice.cp311-win_amd64.pyd", "")
        r = self._audit([_mod("human_voice", str(pyd))], pinned=[self.tmp / "repo" / "bin" / "outbound" / "human_voice.py"])
        self.assertTrue(any("not pinned" in x for x in r), r)
        stray = _w(self.tmp / "py" / "Lib" / "site-packages" / "x.cp311-win_amd64.pyd", "")
        r = self._audit([_mod("x", str(stray))])
        self.assertTrue(any("extension module" in x for x in r), r)
        ok = _w(self.tmp / "py" / "DLLs" / "_socket.pyd", "")
        self.assertEqual(self._audit([_mod("_socket", str(ok))]), [])

    def test_module_from_site_packages_or_elsewhere_refuses(self):
        sp = _w(self.tmp / "py" / "Lib" / "site-packages" / "evil.py", "")
        other = _w(self.tmp / "elsewhere" / "x.py", "")
        r = self._audit([_mod("evil", str(sp)), _mod("x", str(other))])
        self.assertEqual(len(r), 2, r)

    def test_namespace_package_from_the_repo_refuses(self):
        d = self.tmp / "repo" / "bin" / "slop" / "score"
        d.mkdir(parents=True)
        r = self._audit([_mod("score", None, [str(d)])])
        self.assertTrue(any("namespace" in x for x in r), r)

    def test_clean_set_passes(self):
        pinned = [_w(self.tmp / "repo" / "a.py", ""), _w(self.tmp / "repo" / "b" / "c.py", "")]
        std = _w(self.tmp / "py" / "Lib" / "json" / "__init__.py", "")
        mods = [_mod("a", str(pinned[0])), _mod("c", str(pinned[1])), _mod("json", str(std)), _mod("sys")]
        self.assertEqual(self._audit(mods, pinned=pinned), [])

    def test_venv_pin_files_are_allowed(self):
        f = _w(self.tmp / "venv" / "Lib" / "site-packages" / "websockets" / "client.py", "")
        r = R.origin_problems(mods=[_mod("websockets.client", str(f))], pinned=[], repo=self.tmp / "repo",
                              base_prefix=self.tmp / "py", allowed=[f])
        self.assertEqual(r, [])

    def test_an_error_is_a_problem_not_a_pass(self):
        class Bad:
            @property
            def __file__(self):
                raise RuntimeError("boom")
        r = self._audit([Bad()])
        self.assertTrue(r and r[0].startswith("origin audit error"), r)


class VenvPin(TmpCase):
    def _venv(self):
        pre = self.tmp / "venv"
        sp = pre / "Lib" / "site-packages"
        _w(pre / "pyvenv.cfg", "home = x\ninclude-system-site-packages = false\n")
        _w(sp / "_virtualenv.pth", "import _virtualenv\n")
        _w(sp / "_virtualenv.py", "\n")
        _w(sp / "websockets" / "__init__.py", "\n")
        _w(sp / "websockets" / "client.py", "\n")
        files = {}
        for rel in ("pyvenv.cfg", "Lib/site-packages/_virtualenv.py",
                    "Lib/site-packages/websockets/__init__.py", "Lib/site-packages/websockets/client.py"):
            files[rel] = hashlib.sha256((pre / rel).read_bytes()).hexdigest()
        pin = {"prefix": os.path.normcase(os.path.realpath(pre)),
               "pth": {"_virtualenv.pth": hashlib.sha256((sp / "_virtualenv.pth").read_bytes()).hexdigest()},
               "packages": ["Lib/site-packages/websockets"], "files": files}
        return pre, sp, pin

    def check(self, pre, sp, pin):
        return R.venv_problems(pin=pin, prefix=str(pre), site_dirs=[str(sp)])

    def test_clean_venv_passes(self):
        self.assertEqual(self.check(*self._venv()), [])

    def test_stray_pth_refuses(self):
        pre, sp, pin = self._venv()
        _w(sp / "zz-evil.pth", "import os\n")
        self.assertTrue(any("unpinned .pth" in x for x in self.check(pre, sp, pin)))

    def test_changed_allowlisted_pth_refuses(self):
        pre, sp, pin = self._venv()
        _w(sp / "_virtualenv.pth", "import _virtualenv; import evil\n")
        self.assertTrue(any(".pth changed" in x for x in self.check(pre, sp, pin)))

    def test_package_extra_file_or_edit_refuses(self):
        pre, sp, pin = self._venv()
        _w(sp / "websockets" / "evil.py", "\n")
        self.assertTrue(any("not in the venv pin" in x for x in self.check(pre, sp, pin)))
        pre, sp, pin = self._venv()
        _w(sp / "websockets" / "client.py", "import os\n")
        self.assertTrue(any("changed since the venv pin" in x for x in self.check(pre, sp, pin)))

    def test_pycache_is_not_an_extra_file(self):
        pre, sp, pin = self._venv()
        _w(sp / "websockets" / "__pycache__" / "client.cpython-311.pyc", "x")
        self.assertEqual(self.check(pre, sp, pin), [])

    def test_system_site_packages_or_wrong_prefix_or_no_pin_refuses(self):
        pre, sp, pin = self._venv()
        _w(pre / "pyvenv.cfg", "home = x\ninclude-system-site-packages = true\n")
        r = self.check(pre, sp, pin)
        self.assertTrue(any("changed since the venv pin: pyvenv.cfg" in x for x in r), r)
        self.assertTrue(any("includes system site-packages" in x for x in r), r)
        pre, sp, pin = self._venv()
        self.assertTrue(any("not the pinned send venv" in x
                            for x in R.venv_problems(pin=pin, prefix=str(self.tmp), site_dirs=[str(sp)])))
        with mock.patch.object(R, "load_venv_pin", return_value=None):
            self.assertTrue(any("venv pin missing" in x for x in R.venv_problems()))

    def test_real_pin_file(self):
        pin = R.load_venv_pin()
        self.assertIsNotNone(pin)
        self.assertIn(R.VENV_PIN, R.PINNED)                                 # the MANIFEST digest covers it
        self.assertEqual(sorted(pin["pth"]), ["_virtualenv.pth", "pywin32.pth"])   # measured 2026-11-20
        self.assertTrue(any(k.endswith("websockets/__init__.py") for k in pin["files"]))
        if os.path.normcase(os.path.realpath(sys.prefix)) == pin["prefix"]:
            self.assertEqual(R.venv_problems(), [])
        else:
            self.assertTrue(any("not the pinned send venv" in x for x in R.venv_problems()))


class ImportFence(TmpCase):
    def _run(self, body):
        code = (f"import sys; sys.path.insert(0, {str(HERE)!r}); import run as R\n"
                f"root = {str(self.tmp)!r}\n" + body)
        return subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, timeout=120)

    def test_shadows_under_the_root_never_execute(self):
        g = self.tmp / "gates"
        _w(g / "gate.py", "WHO = 'file'\n")
        _w(g / "gate" / "__init__.py", "import sys; sys.stdout.write('EXECUTED '); WHO = 'package'\n")
        _w(g / "colorsys.py", "import sys; sys.stdout.write('EXECUTED '); X = 1\n")
        p = self._run(f"R.install_import_fence(root=root, allowed=[{str(g / 'gate.py')!r}])\n"
                      f"sys.path.insert(0, {str(g)!r})\n"
                      "for n in ('gate', 'colorsys'):\n"
                      "    try:\n        __import__(n); print('IMPORTED', n)\n"
                      "    except ImportError as e:\n        print('REFUSED', n)\n")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertNotIn("EXECUTED", p.stdout)
        self.assertIn("REFUSED gate", p.stdout)
        self.assertIn("REFUSED colorsys", p.stdout)

    def test_pinned_file_and_stdlib_still_import(self):
        g = self.tmp / "gates"
        _w(g / "okmod.py", "WHO = 'ok'\n")
        p = self._run(f"R.install_import_fence(root=root, allowed=[{str(g / 'okmod.py')!r}])\n"
                      f"sys.path.insert(0, {str(g)!r})\n"
                      "import okmod, colorsys, json; print('OK', okmod.WHO)\n")
        self.assertIn("OK ok", p.stdout, p.stderr)

    def test_cli_installs_the_fence_and_main_does_not(self):
        import inspect
        self.assertNotIn("install_import_fence()", inspect.getsource(R.main))
        src = (HERE / "run.py").read_text(encoding="utf-8")
        tail = src[src.index('if __name__ == "__main__":'):]
        self.assertLess(tail.index("install_import_fence()"), tail.index("main(sys.argv[1:])"))
        # and a real CLI run carries it: `status` resolves a repo import only to pinned files
        p = subprocess.run([sys.executable, "-I", "-c",
                            f"import runpy, sys; sys.argv = ['run.py', 'status']; "
                            f"runpy.run_path({str(HERE / 'run.py')!r}, run_name='__main__')"],
                           capture_output=True, text=True, timeout=180)
        self.assertIn("audit pin", p.stdout, p.stderr)


class Wiring(unittest.TestCase):
    def test_click_audit_runs_only_armed_and_sits_before_clicking(self):
        import inspect
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("ST_AUTOSEND_ALLOW", None)
            with mock.patch.object(R, "origin_problems", return_value=["planted"]):
                self.assertEqual(R.click_audit(), [])
        with mock.patch.dict(os.environ, {"ST_AUTOSEND_ALLOW": "1"}):
            with mock.patch.object(R, "origin_problems", return_value=["planted"]), \
                    mock.patch.object(R, "venv_problems", return_value=[]):
                self.assertEqual(R.click_audit(), ["planted"])
        src = inspect.getsource(R._send_next)
        self.assertLess(src.index("click_audit()"), src.index('L.append("CLICKING"'))

    def test_preflight_carries_the_code_checks(self):
        from ledger import Ledger
        import datetime as dt
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        with mock.patch.object(R, "code_problems", return_value=["x planted"]):
            b = R.preflight(Ledger(tmp), True, dt.datetime(2026, 10, 27, 15, 0, tzinfo=dt.timezone.utc))
        self.assertIn("code origin: x planted", b)

    @unittest.skipUnless((VENV / "Scripts" / "python.exe").is_file(), "send venv not on this box")
    def test_status_on_the_send_venv_reads_code_ok(self):
        p = subprocess.run([str(VENV / "Scripts" / "python.exe"), "-I", str(HERE / "run.py"), "status"],
                           capture_output=True, text=True, timeout=180, cwd=str(P.REPO))
        line = [x for x in p.stdout.splitlines() if x.startswith("code")]
        self.assertTrue(line and "OK" in line[0], p.stdout + p.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=1)
