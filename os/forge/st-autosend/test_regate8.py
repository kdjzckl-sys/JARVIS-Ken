#!/usr/bin/env python3
"""Tests for ultron regate 8's RG8-P2-2: the send interpreter's names must RESOLVE to the pinned
files, both roots on sys.path ahead of site-packages hold nothing that can shadow, and websockets
loads from its exact pinned path.

    python -I -B os/forge/st-autosend/test_regate8.py

Temp dirs only. Nothing touches the real venv, ledger, CRM or MANIFEST; the real interpreter is only read.
"""
from __future__ import annotations

import hashlib
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run as R  # noqa: E402
import transport as T  # noqa: E402


def _w(p: Path, text: str) -> Path:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


class TmpCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="rg8-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)


class RootsAndResolution(TmpCase):
    """A described send venv: base root, venv root, site-packages, win32/lib (the real order)."""

    def _venv(self):
        pre = self.tmp / "venv"
        sp = pre / "Lib" / "site-packages"
        base = self.tmp / "base"
        _w(pre / "pyvenv.cfg", f"home = {base}\ninclude-system-site-packages = false\n")
        for extra in (".gitignore", ".lock", "CACHEDIR.TAG"):          # what the real root holds
            _w(pre / extra, "x\n")
        (pre / "Scripts").mkdir(parents=True, exist_ok=True)
        _w(sp / "_virtualenv.pth", "import _virtualenv\n")
        _w(sp / "_virtualenv.py", "\n")
        _w(sp / "websockets" / "__init__.py", "MARK = 'pinned'\n")
        _w(sp / "websockets" / "client.py", "\n")
        _w(sp / "win32" / "lib" / "pywin32_bootstrap.py", "\n")
        # the real base root: exes, dlls, DLLs/, Lib/, include/, libs/, Scripts/, tcl/, BUILD, LICENSE.txt
        for f in ("python.exe", "pythonw.exe", "python3.dll", "python311.dll", "BUILD", "LICENSE.txt"):
            _w(base / f, "x")
        for d in ("DLLs", "Lib", "include", "libs", "Scripts", "tcl"):
            (base / d).mkdir(parents=True, exist_ok=True)
        rels = ("pyvenv.cfg", "Lib/site-packages/_virtualenv.py", "Lib/site-packages/websockets/__init__.py",
                "Lib/site-packages/websockets/client.py", "Lib/site-packages/win32/lib/pywin32_bootstrap.py")
        pin = {"prefix": os.path.normcase(os.path.realpath(pre)),
               "pth": {"_virtualenv.pth": _sha(sp / "_virtualenv.pth")},
               "packages": ["Lib/site-packages/websockets"],
               "files": {rel: _sha(pre / rel) for rel in rels}}
        return pre, sp, base, pin

    def check(self, pre, sp, base, pin):
        return R.venv_problems(pin=pin, prefix=str(pre), site_dirs=[str(sp)], base_prefix=str(base))

    # -------------------------------------------------------------- controls
    def test_clean_layout_passes(self):
        self.assertEqual(self.check(*self._venv()), [])

    def test_include_dir_in_venv_root_is_allowed(self):
        pre, sp, base, pin = self._venv()
        (pre / "Include").mkdir()
        self.assertEqual(self.check(pre, sp, base, pin), [])

    # -------------------------------------------------------------- ultron's plants
    def test_root_websockets_py_refuses(self):
        pre, sp, base, pin = self._venv()
        _w(pre / "websockets.py", "MARK = 'shadow'\n")
        r = self.check(pre, sp, base, pin)
        self.assertTrue(any("websockets resolves to" in x for x in r), r)
        self.assertTrue(any("unexpected entry in the venv root" in x and "websockets.py" in x for x in r), r)

    def test_root_virtualenv_py_refuses(self):
        pre, sp, base, pin = self._venv()
        _w(pre / "_virtualenv.py", "\n")
        r = self.check(pre, sp, base, pin)
        self.assertTrue(any("_virtualenv resolves to" in x for x in r), r)

    def test_root_package_dir_refuses(self):
        pre, sp, base, pin = self._venv()
        _w(pre / "websockets" / "__init__.py", "\n")
        r = self.check(pre, sp, base, pin)
        self.assertTrue(any("websockets resolves to" in x for x in r), r)
        self.assertTrue(any("unexpected entry in the venv root" in x for x in r), r)

    def test_base_root_plants_refuse(self):
        for name, body in (("websockets.py", "x"), ("evil.pyd", "x"), ("zz.pth", "import os"),
                           ("python311.zip", "PK"), ("helper.pyc", "x")):
            pre, sp, base, pin = self._venv()
            _w(base / name, body)
            r = self.check(pre, sp, base, pin)
            self.assertTrue(any("code file in the base interpreter root" in x and name in x for x in r), (name, r))
        pre, sp, base, pin = self._venv()
        _w(base / "pywin32_bootstrap" / "__init__.py", "\n")
        r = self.check(pre, sp, base, pin)
        self.assertTrue(any("package dir in the base interpreter root" in x for x in r), r)
        self.assertTrue(any("pywin32_bootstrap resolves to" in x for x in r), r)

    def test_base_root_shadow_wins_resolution(self):
        # The base root comes first on the real sys.path, so a websockets.py there wins outright.
        pre, sp, base, pin = self._venv()
        _w(base / "websockets.py", "x")
        r = self.check(pre, sp, base, pin)
        self.assertTrue(any("websockets resolves to" in x and "base" in x.lower() for x in r), r)

    def test_unexpected_root_file_refuses(self):
        pre, sp, base, pin = self._venv()
        _w(pre / "notes.txt", "x")
        r = self.check(pre, sp, base, pin)
        self.assertTrue(any("unexpected entry in the venv root" in x and "notes.txt" in x for x in r), r)

    def test_real_interpreter(self):
        pin = R.load_venv_pin()
        if os.path.normcase(os.path.realpath(sys.prefix)) == pin["prefix"]:
            self.assertEqual(R.venv_problems(), [])
        else:
            self.assertTrue(any("not the pinned send venv" in x for x in R.venv_problems()))


class ExactPathWebsockets(TmpCase):
    """RG8-P2-2 (1): websockets loads from the pinned file, never by name."""

    def setUp(self):
        super().setUp()
        self._saved = {k: sys.modules[k] for k in list(sys.modules) if k == "websockets" or k.startswith("websockets.")}
        for k in self._saved:
            del sys.modules[k]
        self._saved_global = T.websockets
        self.addCleanup(self._restore)

    def _restore(self):
        for k in [k for k in sys.modules if k == "websockets" or k.startswith("websockets.")]:
            del sys.modules[k]
        sys.modules.update(self._saved)
        T.websockets = self._saved_global

    def _layout(self):
        pre = self.tmp / "venv"
        pkg = pre / "Lib" / "site-packages" / "websockets"
        _w(pkg / "__init__.py", "from . import client\nMARK = 'pinned'\n")
        _w(pkg / "client.py", "WHO = 'pinned-client'\n")
        pin = {"prefix": os.path.normcase(os.path.realpath(pre))}
        return pre, pkg, pin

    def test_loads_the_pinned_file_even_with_a_shadow_first_on_sys_path(self):
        pre, pkg, pin = self._layout()
        shadow_dir = self.tmp / "shadow"
        _w(shadow_dir / "websockets.py", "MARK = 'shadow'\n")
        sys.path.insert(0, str(shadow_dir))
        self.addCleanup(lambda: sys.path.remove(str(shadow_dir)) if str(shadow_dir) in sys.path else None)
        init = T._pinned_websockets_init(pin=pin, prefix=str(pre))
        self.assertEqual(os.path.normcase(str(init)), os.path.normcase(str(pkg / "__init__.py")))
        mod = T._load_websockets_from(init)
        self.assertEqual(mod.MARK, "pinned")
        self.assertEqual(mod.client.WHO, "pinned-client")                   # submodules from the package dir
        self.assertEqual(os.path.normcase(mod.__file__), os.path.normcase(str(pkg / "__init__.py")))

    def test_refuses_on_a_different_interpreter(self):
        pre, pkg, pin = self._layout()
        with self.assertRaises(T.Refused):
            T._pinned_websockets_init(pin=pin, prefix=str(self.tmp))

    def test_refuses_when_the_pinned_package_is_missing(self):
        pre, pkg, pin = self._layout()
        shutil.rmtree(pkg)
        with self.assertRaises(T.Refused):
            T._pinned_websockets_init(pin=pin, prefix=str(pre))

    def test_failed_exec_leaves_nothing_registered(self):
        pre, pkg, pin = self._layout()
        _w(pkg / "__init__.py", "raise RuntimeError('boom')\n")
        with self.assertRaises(RuntimeError):
            T._load_websockets_from(pkg / "__init__.py")
        self.assertNotIn("websockets", sys.modules)

    def test_websockets_available_stays_side_effect_free(self):
        before = "websockets" in sys.modules
        T.websockets_available()
        self.assertEqual("websockets" in sys.modules, before)


if __name__ == "__main__":
    unittest.main(verbosity=1)
