#!/usr/bin/env python3
"""Tests for ultron regate 7's pinned-Python fixes (RG7-P1-2 c/d, RG7-P2-1, RG7-P3-1, P3-2, P3-4).

    python -I os/forge/st-autosend/test_regate7.py

Temp dirs and subprocesses only. Nothing touches the real CRM, outcomes, ledger, venv or MANIFEST.
Every plant below is a stand-in in a temp tree; the real repo and interpreter are only read.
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
import run as R  # noqa: E402

REPO = HERE.parents[2]
ON_WINDOWS = sys.platform == "win32"


def _w(p: Path, text: str) -> Path:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _py(code: str, *args, cwd=None, env=None) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", "-c", code, *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=180, cwd=cwd, env=env)


def _junction(link: Path, target: Path) -> bool:
    if not ON_WINDOWS:
        try:
            link.symlink_to(target, target_is_directory=True)
            return True
        except OSError:
            return False
    r = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], capture_output=True, text=True)
    return r.returncode == 0


class TmpCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="rg7-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)


# ---------------------------------------------------------------- RG7-P3-4: no recursion

class FenceRecursion(TmpCase):
    def test_no_importlib_machinery_then_stdlib_import_is_clean(self):
        # ultron's probe_fence_recur "simulate": a process that never loaded importlib.machinery
        # installs the fence, then imports a fresh stdlib module.
        plant_root = self.tmp / "root"
        _w(plant_root / "gate" / "plant7.py", "import sys; sys.stderr.write('PLANT EXECUTED\\n')\n")
        code = (
            "import sys, importlib\n"
            f"sys.path.insert(0, {str(HERE)!r})\n"
            "import run as R\n"
            "sys.modules.pop('importlib.machinery', None)\n"
            "if hasattr(importlib, 'machinery'): delattr(importlib, 'machinery')\n"
            "R.install_import_fence()\n"
            "import colorsys\n"
            "print('stdlib-ok')\n"
            "sys.meta_path[:] = [f for f in sys.meta_path if not isinstance(f, R._PinnedImportFence)]\n"
            f"R.install_import_fence(root={str(plant_root)!r}, allowed=[])\n"
            f"sys.path.insert(0, {str(plant_root / 'gate')!r})\n"
            "try:\n    import plant7\n    print('plant-IMPORTED')\n"
            "except ImportError as e:\n    print('plant-refused')\n"
        )
        p = _py(code)
        self.assertIn("stdlib-ok", p.stdout, p.stderr[-800:])
        self.assertIn("plant-refused", p.stdout, p.stderr[-800:])
        self.assertNotIn("RecursionError", p.stdout + p.stderr)
        self.assertNotIn("PLANT EXECUTED", p.stderr)

    def test_reentry_guard_returns_none(self):
        f = R._PinnedImportFence(self.tmp, [])
        R._PinnedImportFence._tls.busy = True
        try:
            self.assertIsNone(f.find_spec("colorsys"))
        finally:
            R._PinnedImportFence._tls.busy = False

    def test_pathfinder_bound_at_module_top(self):
        self.assertIs(R._PathFinder, __import__("importlib.machinery").machinery.PathFinder)


# ---------------------------------------------------------------- RG7-P3-1: junctions, spoofed __file__

@unittest.skipUnless(ON_WINDOWS, "directory junctions are a Windows construct")
class FenceJunction(TmpCase):
    def test_junction_out_of_the_root_refuses(self):
        fake = self.tmp / "fakerepo"
        gate = fake / "gate"
        out = self.tmp / "outside" / "evil7"
        _w(out / "__init__.py", "import sys; sys.stderr.write('EVIL7 EXECUTED\\n')\n")
        gate.mkdir(parents=True)
        self.assertTrue(_junction(gate / "evil7", out))
        code = (f"import sys; sys.path.insert(0, {str(HERE)!r})\n"
                "import run as R\n"
                f"R.install_import_fence(root={str(fake)!r}, allowed=[])\n"
                f"sys.path.insert(0, {str(gate)!r})\n"
                "try:\n    import evil7\n    print('IMPORTED')\n"
                "except ImportError:\n    print('refused')\n")
        p = _py(code)
        self.assertIn("refused", p.stdout, p.stderr[-800:])
        self.assertNotIn("EVIL7 EXECUTED", p.stderr)

    def test_pinned_name_reached_through_a_junction_is_not_allowed(self):
        fake = self.tmp / "fakerepo"
        outside = self.tmp / "outside"
        _w(outside / "gatemod.py", "import sys; sys.stderr.write('OUTSIDE EXECUTED\\n')\n")
        fake.mkdir()
        self.assertTrue(_junction(fake / "lib", outside))
        pinned = fake / "lib" / "gatemod.py"            # the pinned NAME; its bytes live outside
        f = R._PinnedImportFence(fake, [pinned])
        self.assertEqual(f.allowed, set())                # realpath leaves the root: not allowed
        code = (f"import sys; sys.path.insert(0, {str(HERE)!r})\n"
                "import run as R\n"
                f"R.install_import_fence(root={str(fake)!r}, allowed=[{str(pinned)!r}])\n"
                f"sys.path.insert(0, {str(fake / 'lib')!r})\n"
                "try:\n    import gatemod\n    print('IMPORTED')\n"
                "except ImportError:\n    print('refused')\n")
        p = _py(code)
        self.assertIn("refused", p.stdout, p.stderr[-800:])

    def test_control_real_pinned_file_imports(self):
        fake = self.tmp / "fakerepo"
        _w(fake / "lib" / "okmod.py", "VALUE = 7\n")
        code = (f"import sys; sys.path.insert(0, {str(HERE)!r})\n"
                "import run as R\n"
                f"R.install_import_fence(root={str(fake)!r}, allowed=[{str(fake / 'lib' / 'okmod.py')!r}])\n"
                f"sys.path.insert(0, {str(fake / 'lib')!r})\n"
                "import okmod; print('value', okmod.VALUE)\n")
        p = _py(code)
        self.assertIn("value 7", p.stdout, p.stderr[-800:])


class OriginSpoof(TmpCase):
    def _audit(self, mods, pinned):
        return R.origin_problems(mods=mods, pinned=pinned, repo=self.tmp / "repo",
                                 base_prefix=self.tmp / "py", allowed=[])

    def test_imported_plant_that_rewrites_its_file_refuses(self):
        # A plant imported through the import system carries the spec the system set; setting its
        # own __file__ to the pinned path no longer hides it.
        repo = self.tmp / "repo"
        pinned = _w(repo / "os" / "career" / "outreach" / "gate.py", "")
        plant_dir = self.tmp / "plantdir"
        _w(plant_dir / "gate7plant.py", f"__file__ = {str(pinned)!r}\n")
        sys.path.insert(0, str(plant_dir))
        try:
            import gate7plant  # noqa: F401
            m = sys.modules["gate7plant"]
        finally:
            sys.path.remove(str(plant_dir))
            sys.modules.pop("gate7plant", None)
        r = self._audit([m], [pinned])
        self.assertTrue(any("disagrees with its spec origin" in x for x in r), r)

    def test_file_disagreeing_with_spec_origin_refuses(self):
        pinned = _w(self.tmp / "repo" / "os" / "career" / "outreach" / "gate.py", "")
        plant = _w(self.tmp / "repo" / "os" / "career" / "outreach" / "gate" / "__init__.py", "")
        m = types.ModuleType("gate")
        m.__spec__ = types.SimpleNamespace(origin=str(plant))
        m.__file__ = str(pinned)
        r = self._audit([m], [pinned])
        self.assertTrue(any("disagrees with its spec origin" in x for x in r), r)

    def test_control_honest_pinned_module_passes(self):
        pinned = _w(self.tmp / "repo" / "os" / "career" / "outreach" / "gate.py", "")
        m = types.ModuleType("gate")
        m.__spec__ = types.SimpleNamespace(origin=str(pinned))
        m.__file__ = str(pinned)
        self.assertEqual(self._audit([m], [pinned]), [])


# ---------------------------------------------------------------- RG7-P1-2 (d) + RG7-P3-2: the interpreter

class VenvChecks(TmpCase):
    def _venv(self):
        pre = self.tmp / "venv"
        sp = pre / "Lib" / "site-packages"
        base = self.tmp / "base"
        _w(pre / "pyvenv.cfg", f"home = {base}\ninclude-system-site-packages = false\n")
        _w(sp / "_virtualenv.pth", "import _virtualenv\n")
        _w(sp / "_virtualenv.py", "\n")
        _w(sp / "websockets" / "__init__.py", "\n")
        _w(sp / "websockets" / "client.py", "\n")
        _w(base / "python311.dll", "dll-bytes")
        _w(base / "python3.dll", "dll3-bytes")
        files = {rel: _sha(pre / rel) for rel in ("pyvenv.cfg", "Lib/site-packages/_virtualenv.py",
                                                    "Lib/site-packages/websockets/__init__.py",
                                                    "Lib/site-packages/websockets/client.py")}
        pin = {"prefix": os.path.normcase(os.path.realpath(pre)),
               "pth": {"_virtualenv.pth": _sha(sp / "_virtualenv.pth")},
               "packages": ["Lib/site-packages/websockets"], "files": files,
               "version": "3.11.15 (test build)", "base_real": os.path.normcase(os.path.realpath(base)),
               "base_dlls": {"python311.dll": _sha(base / "python311.dll"), "python3.dll": _sha(base / "python3.dll")}}
        return pre, sp, base, pin

    def check(self, pre, sp, base, pin, version="3.11.15 (test build)"):
        return R.venv_problems(pin=pin, prefix=str(pre), site_dirs=[str(sp)], base_prefix=str(base), version=version)

    def test_clean_passes(self):
        self.assertEqual(self.check(*self._venv()), [])

    def test_root_pth_refuses(self):
        pre, sp, base, pin = self._venv()
        _w(pre / "zz7.pth", "import os\n")
        self.assertTrue(any("outside site-packages" in x for x in self.check(pre, sp, base, pin)))
        # the default site-dir list includes the prefix root as well
        with mock.patch.object(R, "_site_dirs", return_value=[os.path.normcase(os.path.realpath(sp))]):
            r = R.venv_problems(pin=pin, prefix=str(pre), base_prefix=str(base), version="3.11.15 (test build)")
        self.assertTrue(any("outside site-packages" in x for x in r), r)

    def test_changed_websockets_file_refuses(self):
        pre, sp, base, pin = self._venv()
        _w(sp / "websockets" / "client.py", "import os  # changed\n")
        self.assertTrue(any("changed since the venv pin" in x for x in self.check(pre, sp, base, pin)))

    def test_base_dll_version_or_junction_change_refuses(self):
        pre, sp, base, pin = self._venv()
        _w(base / "python311.dll", "swapped")
        self.assertTrue(any("base interpreter file changed" in x for x in self.check(pre, sp, base, pin)))
        pre, sp, base, pin = self._venv()
        self.assertTrue(any("version changed" in x for x in self.check(pre, sp, base, pin, version="3.11.16 (new)")))
        pre, sp, base, pin = self._venv()
        other = self.tmp / "base2"
        _w(other / "python311.dll", "dll-bytes")
        _w(other / "python3.dll", "dll3-bytes")
        r = R.venv_problems(pin=pin, prefix=str(pre), site_dirs=[str(sp)], base_prefix=str(other),
                            version="3.11.15 (test build)")
        self.assertTrue(any("base interpreter moved" in x for x in r), r)

    def test_real_pin_carries_the_base_fields(self):
        pin = R.load_venv_pin()
        for k in ("version", "base_real", "base_dlls", "base_home"):
            self.assertIn(k, pin)
        self.assertIn("python311.dll", pin["base_dlls"])
        self.assertTrue(pin["base_real"].endswith("cpython-3.11.15-windows-x86_64-none"))
        if os.path.normcase(os.path.realpath(sys.prefix)) == pin["prefix"]:
            self.assertEqual(R.venv_problems(), [])


class Customize(TmpCase):
    def test_sitecustomize_on_path_or_imported_refuses(self):
        d = self.tmp / "sp"
        _w(d / "sitecustomize.py", "\n")
        self.assertTrue(R.customize_problems(paths=[str(d)], modules={}))
        _w(self.tmp / "sp2" / "usercustomize" / "__init__.py", "\n")
        self.assertTrue(R.customize_problems(paths=[str(self.tmp / "sp2")], modules={}))
        self.assertTrue(R.customize_problems(paths=[], modules={"sitecustomize": types.ModuleType("sitecustomize")}))

    def test_control_clean_path(self):
        _w(self.tmp / "sp" / "site_helpers.py", "\n")
        self.assertEqual(R.customize_problems(paths=[str(self.tmp / "sp")], modules={}), [])
        self.assertEqual(R.customize_problems(), [])        # this interpreter ships none (measured)


# ---------------------------------------------------------------- RG7-P1-2 (c): order

class ImportOrder(TmpCase):
    def test_transport_import_runs_no_websockets(self):
        p = _py(f"import sys; sys.path.insert(0, {str(HERE)!r})\n"
                "import transport as T\n"
                "print('ws-loaded', 'websockets' in sys.modules, 'available', T.websockets_available())\n")
        self.assertIn("ws-loaded False", p.stdout, p.stderr[-800:])

    def test_live_send_refuses_before_any_repo_import(self):
        # Under an interpreter that is not the pinned send venv (or with any venv problem), a live
        # send stops in run.py's preamble: policy, transport, ledger and websockets never import.
        # RG8-P3 (ultron regate 8): decide the skip BEFORE running anything. On the send venv this
        # test used to run the real `send-next --live` first and skip after.
        if os.path.normcase(os.path.realpath(sys.prefix)) == (R.load_venv_pin() or {}).get("prefix"):
            self.skipTest("running on the pinned send venv: no early problem to trigger here")
        code = ("import runpy, sys\n"
                f"sys.argv = [{str(HERE / 'run.py')!r}, 'send-next', '--live']\n"
                "try:\n"
                f"    runpy.run_path({str(HERE / 'run.py')!r}, run_name='__main__')\n"
                "except SystemExit as e:\n"
                "    print('exit', e.code)\n"
                "print('loaded', sorted(m for m in ('policy', 'transport', 'ledger', 'websockets') if m in sys.modules))\n")
        with mock.patch.dict(os.environ, {}, clear=False):
            env = dict(os.environ)
        env.pop("ST_AUTOSEND_ALLOW", None)
        p = _py(code, env=env)
        self.assertIn("exit 2", p.stdout, p.stdout + p.stderr[-800:])
        self.assertIn("loaded []", p.stdout, p.stdout)
        self.assertIn("refused before any repo import", p.stderr)

    def test_non_live_cli_still_reports(self):
        p = subprocess.run([sys.executable, "-I", str(HERE / "run.py"), "status"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=180, cwd=str(REPO))
        self.assertEqual(p.returncode, 0, p.stderr[-800:])
        self.assertIn("code", p.stdout)

    def test_layout_agrees(self):
        self.assertEqual(R.layout_problems(), [])
        with mock.patch.object(R.P, "SLOP", REPO / "elsewhere"):
            self.assertTrue(R.layout_problems())


# ---------------------------------------------------------------- RG7-P2-1: the write-through child

class ChildWriteThrough(TmpCase):
    def test_child_loads_mark_sent_by_exact_path_and_refuses_lazy_repo_imports(self):
        contacts = self.tmp / "contacts"
        learning = self.tmp / "learning"
        _w(contacts / "pat-test.md", '---\nname: "Pat Test"\nfirst_touch: ""\ntier: "vp"\n---\n\n## Why them\n\nx\n')
        code = (
            "import sys, importlib.util\n"
            f"spec = importlib.util.spec_from_file_location('wt', {str(HERE / 'writethrough.py')!r})\n"
            "W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)\n"
            "W.install_child_fence()\n"
            "mk = W.load_mark_sent()\n"
            "from pathlib import Path\n"
            f"mk.LEARNING = Path({str(learning)!r}); mk.OUTCOMES = mk.LEARNING / 'outcomes.jsonl'\n"
            f"rc, msg = W.apply('pat-test', '2026-11-21', 'Hi Pat,\\n\\nbody\\n', Path({str(contacts)!r}), mk)\n"
            "print('rc', rc, msg)\n"
            "print('mark_sent file', mk.__file__)\n"
            f"print('network on path', any('bin' in p and 'network' in p for p in sys.path))\n"
            "print('snapshot loaded', 'snapshot' in sys.modules, 'connect loaded', 'connect' in sys.modules)\n"
        )
        p = _py(code)
        out = p.stdout
        self.assertIn("rc 0", out, out + p.stderr[-800:])
        self.assertIn("refused to import 'snapshot'", out)
        self.assertIn("refused to import 'connect'", out)
        self.assertIn("snapshot loaded False connect loaded False", out)
        self.assertIn("network on path False", out)
        ms_line = out.split("mark_sent file", 1)[1].splitlines()[0].strip().lower().replace("\\", "/")
        self.assertTrue(ms_line.endswith("bin/network/mark_sent.py"), ms_line)
        self.assertRegex((contacts / "pat-test.md").read_text(encoding="utf-8"), r'(?m)^first_touch: "?2026-11-21"?$')
        self.assertTrue((learning / "outcomes.jsonl").exists())

    def test_load_mark_sent_ignores_a_package_shadow(self):
        import writethrough as W
        fake = self.tmp / "network"
        _w(fake / "mark_sent.py", "WHO = 'file'\n")
        _w(fake / "mark_sent" / "__init__.py", "WHO = 'package'\n")
        saved = sys.modules.pop("mark_sent", None)
        try:
            with mock.patch.object(W, "NETWORK", fake):
                mod = W.load_mark_sent()
            self.assertEqual(mod.WHO, "file")
            self.assertNotIn(str(fake), sys.path)
        finally:
            sys.modules.pop("mark_sent", None)
            if saved is not None:
                sys.modules["mark_sent"] = saved

    def test_child_fence_refuses_any_by_name_repo_import(self):
        root = self.tmp / "root"
        _w(root / "pkg" / "anything.py", "import sys; sys.stderr.write('RAN\\n')\n")
        code = ("import sys, importlib.util\n"
                f"spec = importlib.util.spec_from_file_location('wt', {str(HERE / 'writethrough.py')!r})\n"
                "W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)\n"
                f"W.install_child_fence({str(root)!r})\n"
                f"sys.path.insert(0, {str(root / 'pkg')!r})\n"
                "import colorsys\n"
                "try:\n    import anything\n    print('IMPORTED')\n"
                "except ImportError:\n    print('refused')\n")
        p = _py(code)
        self.assertIn("refused", p.stdout, p.stderr[-800:])
        self.assertNotIn("RAN", p.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=1)
