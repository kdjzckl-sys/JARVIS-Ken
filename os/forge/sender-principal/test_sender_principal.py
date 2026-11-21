#!/usr/bin/env python3
"""Offline tests for the sender-principal kit (the M fix). Temp dirs only.

    python os/forge/sender-principal/test_sender_principal.py
    SENDER_E2E=1 python os/forge/sender-principal/test_sender_principal.py   # + the end-to-end class

The fast set covers: every .ps1 parses under Windows PowerShell 5.1 and every kit file is ASCII;
promote.ps1's gate (digest, MANIFEST, PINNED parsing, the exact pin line and its prose decoys,
the interpreter-pin coupling, the ledger lock, a real -Apply into a temp root); sender_layout's
layout decision and every data-root refusal; the pin-file reader; the data rebinding; the data
import fence; the sender-interpreter checks (.pth allowlist, bytecode, ._pth, flags); the task
command line, run for real through cmd.exe with a dummy variable; the task XML; and the patch file.

The E2E class (SENDER_E2E=1, about a minute) builds a sender interpreter in a temp root with
setup-sender -Step Python, promotes the patched lane into that root, and runs it there in
send-root mode: status, check against the real repo's data (read-only), a write-through into a
TEMP data root with planted modules that must never run, the layout refusals, and the task
installer's checks including a tamper.

Never creates a user, changes an ACL, grants a right, registers a task, elevates, launches
Chrome, downloads anything, sends anything, or runs --live, manifest --write or the arm variable.
"""
from __future__ import annotations

import collections
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
ST = REPO / "os" / "forge" / "st-autosend"
PS = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "WindowsPowerShell" / "v1.0" / "powershell.exe"
CMD = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "cmd.exe"
PATCH = HERE / "st-autosend-code-data-split.patch"
E2E = os.environ.get("SENDER_E2E") == "1"


def load_layout_module():
    spec = importlib.util.spec_from_file_location("sender_layout_under_test", str(HERE / "patch" / "sender_layout.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod      # dataclasses resolves string annotations through sys.modules
    spec.loader.exec_module(mod)
    return mod


SL = load_layout_module()


def ps_file(script: Path, *args: str, timeout: int = 600, env=None) -> subprocess.CompletedProcess:
    return subprocess.run([str(PS), "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script), *args],
                          capture_output=True, text=True, timeout=timeout, env=env)


def ps_cmd(command: str, timeout: int = 300) -> subprocess.CompletedProcess:
    return subprocess.run([str(PS), "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", command],
                          capture_output=True, text=True, timeout=timeout, cwd=str(HERE))


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def manifest_of(root: Path, rels: list[str]) -> dict:
    """run.py manifest(), restated: sha256 of json.dumps(files, sort_keys=True)."""
    files = {}
    for rel in rels:
        p = root / rel
        files[rel] = sha(p.read_bytes()) if p.exists() else "MISSING"
    return {"digest": sha(json.dumps(files, sort_keys=True).encode()), "files": files}


class Tmp(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="sp-test-"))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


# ---------------------------------------------------------------- 1. the PowerShell files

class PsKit(unittest.TestCase):
    def test_every_ps1_parses_under_ps51(self):
        files = sorted(HERE.glob("*.ps1"))
        self.assertGreaterEqual(len(files), 5)
        for f in files:
            cmd = ("$e = $null; $t = $null; [void][System.Management.Automation.Language.Parser]::ParseFile("
                   f"'{f}', [ref]$t, [ref]$e); 'ERRORS=' + $e.Count; $e | ForEach-Object {{ $_.Extent.StartLineNumber.ToString() + ': ' + $_.Message }}")
            out = ps_cmd(cmd).stdout
            self.assertIn("ERRORS=0", out, f"{f.name}:\n{out}")

    def test_kit_files_are_ascii(self):
        files = list(HERE.glob("*.ps1")) + [HERE / "README.md", HERE / "test_sender_principal.py"] + list((HERE / "patch").glob("*.py"))
        for f in files:
            if not f.exists():
                self.fail(f"missing kit file {f.name}")
            bad = [i for i, b in enumerate(f.read_bytes()) if b > 127]
            self.assertEqual(bad[:5], [], f"{f.name} has non-ASCII bytes at {bad[:5]}")

    def test_ps1_call_system_tools_by_full_path(self):
        """No bare `& icacls.exe` / `& schtasks.exe` / `& net.exe`: PATH is agent-writable."""
        for f in HERE.glob("*.ps1"):
            text = f.read_text(encoding="ascii")
            for tool in ("icacls", "schtasks", "net", "whoami", "dsregcmd", "cmd", "secedit"):
                self.assertIsNone(re.search(r"&\s+['\"]?" + tool + r"(\.exe)?['\"]?\s", text, re.I),
                                  f"{f.name} calls {tool} through PATH")


# ---------------------------------------------------------------- 2. promote.ps1's gate

RUN_PY = '''"""fake run.py"""
import policy as P
PINNED = [  # every file whose behaviour decides what auto-sends
    HERE / "policy.py", HERE / "run.py",
    P.OUTBOUND / "hv.py", P.CLAIMS_OK,
    P.REPO / "bin" / "loops" / "g.ps1",{extra}
]
PIN_FILES = "*-st-autosend*.md"
'''
POLICY_PY = '''"""fake policy.py"""
REPO = HERE.parents[2]
OUTREACH = REPO / "os" / "career" / "outreach"
OUTBOUND = REPO / "bin" / "outbound"
CLAIMS_OK = OUTREACH / "confirmed-claims.json"
DATA = SL.LAYOUT.data
'''


class FakeRepo:
    def __init__(self, root: Path, extra: str = "", run_text: str | None = None):
        self.root = root
        st = root / "os" / "forge" / "st-autosend"
        for d in (st, root / "bin" / "outbound", root / "os" / "career" / "outreach", root / "bin" / "loops",
                  root / "os" / "forge" / "audits"):
            d.mkdir(parents=True, exist_ok=True)
        (st / "run.py").write_text(run_text if run_text is not None else RUN_PY.replace("{extra}", extra), encoding="utf-8")
        (st / "policy.py").write_text(POLICY_PY, encoding="utf-8")
        (root / "bin" / "outbound" / "hv.py").write_text("X = 1\n", encoding="utf-8")
        (root / "os" / "career" / "outreach" / "confirmed-claims.json").write_text("[]\n", encoding="utf-8")
        (root / "bin" / "loops" / "g.ps1").write_text("# guard\n", encoding="ascii")
        self.rels = ["os/forge/st-autosend/policy.py", "os/forge/st-autosend/run.py", "bin/outbound/hv.py",
                     "os/career/outreach/confirmed-claims.json", "bin/loops/g.ps1"]

    def write_manifest(self, rels=None) -> str:
        m = manifest_of(self.root, rels or self.rels)
        (self.root / "os" / "forge" / "st-autosend" / "MANIFEST.json").write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
        return m["digest"]

    def audit(self, text: str, name: str = "2099-01-01-st-autosend-test.md") -> Path:
        p = self.root / "os" / "forge" / "audits" / name
        p.write_text(text, encoding="utf-8")
        return p


class PromoteGate(Tmp):
    def setUp(self):
        super().setUp()
        self.repo = FakeRepo(self.tmp / "repo")
        self.root = self.tmp / "root"
        for d in ("pin", "state", "code"):
            (self.root / d).mkdir(parents=True)
        self.digest = self.repo.write_manifest()

    def promote(self, digest: str, audit: Path, *extra: str) -> subprocess.CompletedProcess:
        return ps_file(HERE / "promote.ps1", "-Digest", digest, "-Audit", str(audit), "-RepoRoot", str(self.repo.root),
                       "-SendRoot", str(self.root), *extra)

    def test_exact_line_passes_and_digest_matches_python(self):
        a = self.repo.audit(f"# audit\n\nst-autosend-pin: {self.digest} SHIP\n")
        p = self.promote(self.digest, a)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("GATE: PASS", p.stdout)
        self.assertIn(f"digest computed here = -Digest = MANIFEST.json: {self.digest}", p.stdout)
        self.assertFalse(any((self.root / "code").iterdir()), "a dry run wrote into code\\")

    def test_wrong_digest_refused(self):
        a = self.repo.audit(f"st-autosend-pin: {self.digest} SHIP\n")
        bad = "0" * 64
        p = self.promote(bad, a)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("not the -Digest you typed", p.stderr)

    def test_prose_decoys_refused(self):
        d = self.digest
        decoys = [
            f"Once fixed we expect `st-autosend-pin: {d} SHIP` here.\n",
            f"st-autosend-pin: {d} SHIP-WITH-FIXES\n",
            f" st-autosend-pin: {d} SHIP\n",
            f"st-autosend-pin: {d} SHIP.\n",
            f"st-autosend-pin:  {d}  SHIP\n",
            f"st-autosend-pin: {d.upper()} SHIP\n",
            f"> st-autosend-pin: {d} SHIP\n",
            f"st-autosend-pin: {d} ship\n",
            f"the relationship st-autosend-pin: {d} SHIP\n",
        ]
        for i, text in enumerate(decoys):
            a = self.repo.audit(text, name=f"2099-01-0{i % 9 + 1}-st-autosend-decoy{i}.md")
            p = self.promote(d, a)
            self.assertNotEqual(p.returncode, 0, f"decoy {i} passed: {text!r}")
            self.assertIn("holds no line that is exactly", p.stderr, f"decoy {i}: {p.stderr}")
            a.unlink()

    def test_audit_location_and_name_rules(self):
        good = f"st-autosend-pin: {self.digest} SHIP\n"
        elsewhere = self.repo.root / "os" / "forge" / "2099-01-01-st-autosend-x.md"
        elsewhere.write_text(good, encoding="utf-8")
        p = self.promote(self.digest, elsewhere)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("must live under", p.stderr)
        wrong = self.repo.audit(good, name="2099-01-01-other-audit.md")
        p = self.promote(self.digest, wrong)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("*-st-autosend*.md", p.stderr)

    def test_manifest_drift_refused(self):
        a = self.repo.audit(f"st-autosend-pin: {self.digest} SHIP\n")
        (self.repo.root / "bin" / "outbound" / "hv.py").write_text("X = 2\n", encoding="utf-8")
        p = self.promote(self.digest, a)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("MANIFEST.json says bin/outbound/hv.py", p.stderr)

    def test_pinned_vs_manifest_set_refused(self):
        a = self.repo.audit(f"st-autosend-pin: {self.digest} SHIP\n")
        self.repo.write_manifest(self.repo.rels[:-1])
        p = self.promote(self.digest, a)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("PINNED and MANIFEST.json disagree", p.stderr)

    def test_unparseable_pinned_refused(self):
        for bad in ('    Path("x.py"),', '    P.REPO / some_var,', '    P.DATA / "q.json",', '    P.REPO / "a/../b",'):
            repo = FakeRepo(self.tmp / ("r" + sha(bad.encode())[:6]), extra="\n" + bad)
            repo.write_manifest()
            a = repo.audit("x\n")
            p = ps_file(HERE / "promote.ps1", "-Digest", "a" * 64, "-Audit", str(a), "-RepoRoot", str(repo.root),
                        "-SendRoot", str(self.root))
            self.assertNotEqual(p.returncode, 0, bad)
            self.assertIn("promote refused", p.stderr, bad)

    def test_missing_pinned_file_refused(self):
        rels = self.repo.rels + ["bin/outbound/missing.py"]
        repo = FakeRepo(self.tmp / "rm", extra='\n    P.OUTBOUND / "missing.py",')
        d = repo.write_manifest(rels)
        a = repo.audit(f"st-autosend-pin: {d} SHIP\n")
        p = ps_file(HERE / "promote.ps1", "-Digest", d, "-Audit", str(a), "-RepoRoot", str(repo.root), "-SendRoot", str(self.root))
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("pinned file missing: bin/outbound/missing.py", p.stderr)

    def test_apply_copies_exactly_the_pinned_set(self):
        a = self.repo.audit(f"st-autosend-pin: {self.digest} SHIP\n")
        p = self.promote(self.digest, a, "-Apply")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        code = self.root / "code"
        got = sorted(x.relative_to(code).as_posix() for x in code.rglob("*") if x.is_file())
        self.assertEqual(got, sorted(self.repo.rels + ["os/forge/st-autosend/MANIFEST.json"]))
        for rel in self.repo.rels:
            self.assertEqual((code / rel).read_bytes(), (self.repo.root / rel).read_bytes())
        self.assertEqual((self.root / "pin" / "st-autosend-pin.txt").read_bytes(), f"st-autosend-pin: {self.digest} SHIP\n".encode())
        prov = json.loads((self.root / "pin" / "promoted.json").read_text(encoding="utf-8-sig"))
        self.assertEqual(prov["digest"], self.digest)
        self.assertEqual(SL.PIN_RE.match((self.root / "pin" / "st-autosend-pin.txt").read_text()).group(1), self.digest)
        p2 = self.promote(self.digest, a, "-Apply")
        self.assertEqual(p2.returncode, 0, p2.stdout + p2.stderr)
        self.assertEqual(len(list(self.root.glob("code.prev-*"))), 2)

    def test_running_send_blocks_apply(self):
        a = self.repo.audit(f"st-autosend-pin: {self.digest} SHIP\n")
        lock = self.root / "state" / "run.lock"
        with open(lock, "a+b"):
            p = self.promote(self.digest, a, "-Apply")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("a send run holds", p.stderr)
        self.assertFalse(any((self.root / "code").iterdir()))

    def test_interpreter_pin_must_belong_to_this_root(self):
        repo = FakeRepo(self.tmp / "rv", extra='\n    HERE / "venv-pin.json",')
        pin = {"prefix": str(self.root / "python").lower(), "pth": {}, "packages": [], "files": {"a.txt": "0" * 64}}
        (repo.root / "os" / "forge" / "st-autosend" / "venv-pin.json").write_text(json.dumps(pin), encoding="utf-8")
        rels = repo.rels + ["os/forge/st-autosend/venv-pin.json"]
        d = repo.write_manifest(rels)
        a = repo.audit(f"st-autosend-pin: {d} SHIP\n")
        args = ("-Digest", d, "-Audit", str(a), "-RepoRoot", str(repo.root), "-SendRoot", str(self.root))
        p = ps_file(HERE / "promote.ps1", *args)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("python-pin.json is missing", p.stderr)
        other = dict(pin, files={"a.txt": "1" * 64})
        (self.root / "pin" / "python-pin.json").write_text(json.dumps(other), encoding="utf-8")
        p = ps_file(HERE / "promote.ps1", *args)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("differs from", p.stderr)
        wrong = dict(pin, prefix=r"c:\users\lionelke\browser-use-agent\.venv")
        (repo.root / "os" / "forge" / "st-autosend" / "venv-pin.json").write_text(json.dumps(wrong), encoding="utf-8")
        d2 = repo.write_manifest(rels)
        a2 = repo.audit(f"st-autosend-pin: {d2} SHIP\n", name="2099-01-02-st-autosend-v.md")
        p = ps_file(HERE / "promote.ps1", "-Digest", d2, "-Audit", str(a2), "-RepoRoot", str(repo.root), "-SendRoot", str(self.root))
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("not this send root's interpreter", p.stderr)

    def test_digest_matches_run_py_on_the_live_repo(self):
        """The PowerShell digest of the REAL repo equals Python's restatement of manifest()."""
        cmd = (f". '{HERE / 'sender-kit.ps1'}'; $r = Get-KitPinnedList '{REPO}'; $m = New-KitOrdinalMap; "
               f"foreach ($rel in $r) {{ $f = Join-Path '{REPO}' ($rel -replace '/','\\'); "
               "if (Test-Path -LiteralPath $f) { $m[$rel] = Get-KitSha256File $f } else { $m[$rel] = 'MISSING' } }; "
               "'DIGEST=' + (Get-KitManifestDigest $m); 'RELS=' + ($r -join ',')")
        out = ps_cmd(cmd).stdout
        rels = re.search(r"RELS=(.*)", out).group(1).strip().split(",")
        want = manifest_of(REPO, rels)["digest"]
        self.assertIn(f"DIGEST={want}", out)


# ---------------------------------------------------------------- 3. sender_layout

def make_send_root(base: Path) -> Path:
    root = base / "jarvis-sender"
    (root / "code" / "os" / "forge" / "st-autosend").mkdir(parents=True)
    (root / "pin").mkdir()
    (root / "state").mkdir()
    return root


def make_data_repo(base: Path) -> Path:
    d = base / "JARVIS"
    for sub in ("outbox", "contacts", "learning"):
        (d / "areas" / "network" / sub).mkdir(parents=True)
    return d


class Layout(Tmp):
    def here(self, root: Path) -> Path:
        return (root / "code" / "os" / "forge" / "st-autosend").resolve()

    def test_repo_mode_is_todays_layout(self):
        repo = self.tmp / "JARVIS"
        here = repo / "os" / "forge" / "st-autosend"
        here.mkdir(parents=True)
        L = SL.resolve(here.resolve(), {"LOCALAPPDATA": str(self.tmp / "lad")})
        self.assertEqual(L.mode, "repo")
        self.assertEqual(L.code, L.data)
        self.assertEqual(L.audits, repo.resolve() / "os" / "forge" / "audits")
        self.assertEqual(L.state, self.tmp / "lad" / "jarvis" / "st-autosend")
        self.assertEqual(L.profiles, SL.REPO_PROFILES)
        self.assertIsNone(L.pin_file)

    def test_repo_mode_refuses_a_foreign_data_root(self):
        repo = self.tmp / "JARVIS"
        here = repo / "os" / "forge" / "st-autosend"
        here.mkdir(parents=True)
        other = make_data_repo(self.tmp / "o")
        with self.assertRaises(SL.LayoutError):
            SL.resolve(here.resolve(), {SL.DATA_ENV: str(other)})
        self.assertEqual(SL.resolve(here.resolve(), {SL.DATA_ENV: str(repo)}).mode, "repo")

    def test_send_root_mode(self):
        root = make_send_root(self.tmp)
        data = make_data_repo(self.tmp / "u")
        L = SL.resolve(self.here(root), {SL.DATA_ENV: str(data)})
        self.assertEqual(L.mode, "send-root")
        self.assertEqual(L.code, root.resolve() / "code")
        self.assertEqual(L.data, data.resolve())
        self.assertEqual(L.pin_file, root.resolve() / "pin" / "st-autosend-pin.txt")
        self.assertEqual(L.state, root.resolve() / "state")
        self.assertEqual(L.profiles, root.resolve() / "chrome")
        self.assertEqual(L.receipts, root.resolve() / "receipts")
        self.assertIsNone(L.audits)

    def test_data_root_refusals(self):
        root = make_send_root(self.tmp)
        inside = make_data_repo(root / "data")
        cases = {
            "missing": {},
            "empty": {SL.DATA_ENV: "  "},
            "relative": {SL.DATA_ENV: r"Downloads\JARVIS"},
            "unc": {SL.DATA_ENV: r"\\server\share\JARVIS"},
            "device": {SL.DATA_ENV: "//?/C:/JARVIS"},
            "absent": {SL.DATA_ENV: str(self.tmp / "nope")},
            "the root itself": {SL.DATA_ENV: str(root)},
            "inside the send root": {SL.DATA_ENV: str(inside)},
            "state dir": {SL.DATA_ENV: str(root / "state")},
            "contains the send root": {SL.DATA_ENV: str(self.tmp)},
            "not a repo": {SL.DATA_ENV: str(self.tmp / "u")},
        }
        (self.tmp / "u").mkdir()
        (self.tmp / "areas" / "network" / "outbox").mkdir(parents=True)
        for label, env in cases.items():
            with self.assertRaises(SL.LayoutError, msg=label):
                SL.resolve(self.here(root), env)

    def test_incomplete_send_root_refused(self):
        root = make_send_root(self.tmp)
        (root / "state").rmdir()
        data = make_data_repo(self.tmp / "u")
        with self.assertRaises(SL.LayoutError):
            SL.resolve(self.here(root), {SL.DATA_ENV: str(data)})

    def test_read_pin_exact_line_only(self):
        root = make_send_root(self.tmp)
        data = make_data_repo(self.tmp / "u")
        L = SL.resolve(self.here(root), {SL.DATA_ENV: str(data)})
        d = "ab" * 32
        ok = [f"st-autosend-pin: {d} SHIP", f"st-autosend-pin: {d} SHIP\n", f"st-autosend-pin: {d} SHIP\r\n"]
        bad = [f"st-autosend-pin: {d} SHIP\n\n", f" st-autosend-pin: {d} SHIP", f"st-autosend-pin: {d.upper()} SHIP",
               f"st-autosend-pin: {d} SHIP-WITH-FIXES", f"note\nst-autosend-pin: {d} SHIP", f"st-autosend-pin:  {d} SHIP",
               f"st-autosend-pin: {d[:-1]} SHIP", ""]
        for t in ok:
            L.pin_file.write_bytes(t.encode())
            self.assertEqual(SL.read_pin(L)[0], d, repr(t))
        for t in bad:
            L.pin_file.write_bytes(t.encode())
            self.assertIsNone(SL.read_pin(L)[0], repr(t))
        L.pin_file.unlink()
        self.assertIsNone(SL.read_pin(L)[0])

    def test_rebind_data(self):
        root = make_send_root(self.tmp)
        data = make_data_repo(self.tmp / "u")
        L = SL.resolve(self.here(root), {SL.DATA_ENV: str(data)})
        code = L.code

        def mod(rel, **g):
            m = types.ModuleType(rel.replace("/", "_"))
            m.__file__ = str(code / rel)
            for k, v in g.items():
                setattr(m, k, v)
            return m

        score = mod("os/career/outreach/score.py", REPO=code, OUTBOX=code / "areas" / "network" / "outbox" / "st-emails.json",
                    CONTACTS=code / "areas" / "network" / "contacts", HERE=code / "os" / "career" / "outreach")
        lib = mod("bin/slop/_lib.py", REPO=str(code), STORE_DIR=str(code / "areas" / "learning" / "slop"),
                  LEXICON=str(code / "bin" / "slop" / "lexicon.json"))
        mk = mod("bin/network/mark_sent.py", REPO=code, CONTACTS=code / "areas" / "network" / "contacts",
                 LEARNING=code / "areas" / "network" / "learning")
        sd = mod("bin/career/send_day.py", ROOT=code, CLAIMS_OK=code / "os" / "career" / "outreach" / "confirmed-claims.json",
                 OUTBOX=code / "areas" / "network" / "outbox")
        outside = types.ModuleType("json_like")
        outside.__file__ = str(self.tmp / "elsewhere.py")
        outside.OUT = code / "areas" / "x"
        changed = SL.rebind_data([score, lib, mk, sd, outside, None], L)
        self.assertEqual(score.REPO, data.resolve())
        self.assertEqual(score.OUTBOX, data.resolve() / "areas" / "network" / "outbox" / "st-emails.json")
        self.assertEqual(score.CONTACTS, data.resolve() / "areas" / "network" / "contacts")
        self.assertEqual(score.HERE, code / "os" / "career" / "outreach")
        self.assertIsInstance(lib.STORE_DIR, str)
        self.assertEqual(Path(lib.STORE_DIR), data.resolve() / "areas" / "learning" / "slop")
        self.assertEqual(lib.REPO, str(code))
        self.assertEqual(Path(lib.LEXICON), code / "bin" / "slop" / "lexicon.json")
        self.assertEqual(mk.REPO, code, "mark_sent's REPO feeds its lazy imports: it must stay the code root")
        self.assertEqual(mk.CONTACTS, data.resolve() / "areas" / "network" / "contacts")
        self.assertEqual(mk.LEARNING, data.resolve() / "areas" / "network" / "learning")
        self.assertEqual(sd.ROOT, code)
        self.assertEqual(sd.CLAIMS_OK, code / "os" / "career" / "outreach" / "confirmed-claims.json")
        self.assertEqual(sd.OUTBOX, data.resolve() / "areas" / "network" / "outbox")
        self.assertEqual(outside.OUT, code / "areas" / "x")
        self.assertIn("os_career_outreach_score.py.REPO", changed)

    def test_rebind_is_a_noop_in_repo_mode(self):
        repo = self.tmp / "JARVIS"
        here = repo / "os" / "forge" / "st-autosend"
        here.mkdir(parents=True)
        L = SL.resolve(here.resolve(), {})
        m = types.ModuleType("m")
        m.__file__ = str(L.code / "bin" / "x.py")
        m.CONTACTS = L.code / "areas" / "network" / "contacts"
        self.assertEqual(SL.rebind_data([m], L), [])
        self.assertEqual(m.CONTACTS, L.code / "areas" / "network" / "contacts")

    def test_data_import_fence(self):
        data = make_data_repo(self.tmp / "u")
        plant = data / "os" / "career" / "outreach"
        plant.mkdir(parents=True)
        (plant / "zz_planted_mod.py").write_text("RAN = True\n", encoding="utf-8")
        fence = SL.DataImportFence(data)
        sys.meta_path.insert(0, fence)
        sys.path.insert(0, str(plant))
        try:
            with self.assertRaises(ImportError):
                __import__("zz_planted_mod")
            self.assertNotIn("zz_planted_mod", sys.modules)
            import json as _j  # noqa: F401  stdlib still loads
        finally:
            sys.path.remove(str(plant))
            sys.meta_path.remove(fence)

    def test_data_fence_in_a_fresh_interpreter(self):
        """Regression (E2E, 2026-11-20): with the fence installed before anything had imported
        importlib.machinery, the first by-name import recursed until RecursionError."""
        data = make_data_repo(self.tmp / "u")
        code = ("import importlib.util, sys\n"
                f"s = importlib.util.spec_from_file_location('sender_layout', r'{HERE / 'patch' / 'sender_layout.py'}')\n"
                "m = importlib.util.module_from_spec(s); s.loader.exec_module(m)\n"
                f"sys.meta_path.insert(0, m.DataImportFence(r'{data}'))\n"
                "import fractions, statistics, json\n"
                "print('imports ok')\n")
        r = subprocess.run([sys.executable, "-I", "-S", "-B", "-c", code], capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("imports ok", r.stdout)

    def test_write_receipt(self):
        root = make_send_root(self.tmp)
        data = make_data_repo(self.tmp / "u")
        L = SL.resolve(self.here(root), {SL.DATA_ENV: str(data)})
        self.assertIsNone(SL.write_receipt("last-run.json", "{}\n", L))
        self.assertEqual((L.receipts / "last-run.json").read_text(), "{}\n")
        self.assertIsNotNone(SL.write_receipt("..\\evil.json", "x", L))
        self.assertIsNotNone(SL.write_receipt("", "x", L))
        repo = SL.resolve((self.tmp / "J" / "os" / "forge" / "st-autosend"), {})
        self.assertIsNone(SL.write_receipt("x.json", "x", repo))

    def test_data_access_problems(self):
        root = make_send_root(self.tmp)
        data = make_data_repo(self.tmp / "u")
        (data / "areas" / "network" / "learning" / "outcomes.jsonl").write_text("", encoding="utf-8")
        L = SL.resolve(self.here(root), {SL.DATA_ENV: str(data)})
        self.assertEqual(SL.data_access_problems(L), [])
        (data / "areas" / "network" / "contacts").rmdir()
        self.assertTrue(any("contacts" in x for x in SL.data_access_problems(L)))


Flags = collections.namedtuple("Flags", "isolated no_user_site ignore_environment no_site")


class SenderPython(Tmp):
    def setUp(self):
        super().setUp()
        self.root = make_send_root(self.tmp)
        data = make_data_repo(self.tmp / "u")
        self.L = SL.resolve((self.root / "code" / "os" / "forge" / "st-autosend").resolve(), {SL.DATA_ENV: str(data)})
        self.py = self.root.resolve() / "python"
        (self.py / "Lib" / "site-packages" / "websockets").mkdir(parents=True)
        (self.py / "DLLs").mkdir()
        (self.py / "python311._pth").write_text("DLLs\r\nLib\r\nLib\\site-packages\r\n", encoding="ascii")
        self.good = Flags(1, 1, 1, 1)

    def problems(self, flags=None, prefix=None, allow=()):
        return SL.sender_python_problems(self.L, flags or self.good, prefix or self.py, (3, 11), allow)

    def test_clean_tree(self):
        self.assertEqual(self.problems(), [])

    def test_pth_outside_allowlist_refused(self):
        (self.py / "Lib" / "site-packages" / "zz.pth").write_text("import os\n", encoding="ascii")
        self.assertTrue(any(".pth outside the allowlist" in x for x in self.problems()))
        self.assertEqual(self.problems(allow=("zz.pth",)), [])
        self.assertEqual(SL.pth_problems([self.py / "Lib" / "site-packages"], ("ZZ.PTH",)), [])

    def test_bytecode_and_customize_refused(self):
        (self.py / "Lib" / "__pycache__").mkdir()
        (self.py / "Lib" / "sitecustomize.py").write_text("", encoding="ascii")
        p = self.problems()
        self.assertTrue(any("bytecode directory" in x for x in p))
        self.assertTrue(any("startup hook file" in x for x in p))

    def test_pth_file_rules(self):
        (self.py / "python311._pth").write_text("DLLs\nLib\nimport site\n", encoding="ascii")
        self.assertTrue(any("import line" in x for x in self.problems()))
        (self.py / "python311._pth").write_text("DLLs\n..\\..\\elsewhere\n", encoding="ascii")
        self.assertTrue(any("outside the interpreter" in x for x in self.problems()))
        (self.py / "python311._pth").unlink()
        self.assertTrue(any("missing" in x for x in self.problems()))

    def test_flags_and_prefix(self):
        self.assertTrue(any("-I" in x for x in self.problems(flags=Flags(0, 1, 1, 1))))
        self.assertTrue(any("user site" in x for x in self.problems(flags=Flags(1, 0, 1, 1))))
        self.assertTrue(any("PYTHON*" in x for x in self.problems(flags=Flags(1, 1, 0, 1))))
        self.assertTrue(any("site is imported" in x for x in self.problems(flags=Flags(1, 1, 1, 0))))
        other = self.tmp / "venv"
        other.mkdir()
        self.assertTrue(any("not the sender's interpreter" in x for x in self.problems(prefix=other)))

    def test_repo_mode_has_no_interpreter_rules(self):
        repo = SL.resolve((self.tmp / "J" / "os" / "forge" / "st-autosend"), {})
        self.assertEqual(SL.sender_python_problems(repo, Flags(0, 0, 0, 0), self.tmp, (3, 11)), [])


# ---------------------------------------------------------------- 4. the pinned gates' REPO uses

class ScoreRepoIsDataOnly(unittest.TestCase):
    """sender_layout.REPO_IS_DATA re-points os/career/outreach/score.py's REPO at the data
    root. That is right only while score.py uses REPO for data alone. This fails the day it
    doesn't, so the rebind table is revisited instead of silently sending code reads to the repo."""

    def uses(self, rel: str) -> set[tuple]:
        text = (REPO / rel).read_text(encoding="utf-8")
        out = set()
        for m in re.finditer(r'\bREPO((?:\s*/\s*"[^"]+")+)', text):
            out.add(tuple(re.findall(r'"([^"]+)"', m.group(1))))
        return out

    def test_score_uses_repo_for_data_only(self):
        self.assertEqual(self.uses("os/career/outreach/score.py"), {
            ("areas", "network", "outbox", "st-emails.json"),
            ("areas", "network", "contacts"),
            ("os", "career", "small-firm-2027", "research", "firms-ranked.json"),
        })

    def test_mark_sent_repo_feeds_code_paths(self):
        u = self.uses("bin/network/mark_sent.py")
        self.assertIn(("os", "career", "outreach"), u)
        self.assertIn(("os", "career", "connect"), u)
        self.assertNotIn("bin/network/mark_sent.py", SL.REPO_IS_DATA)


# ---------------------------------------------------------------- 5. the task command line and XML

class TaskDefinition(Tmp):
    def kit(self, body: str) -> subprocess.CompletedProcess:
        return ps_cmd(f". '{HERE / 'install-sender-task.ps1'}' -Queue x.json; {body}")

    def test_command_line_round_trips_through_cmd(self):
        echo = self.tmp / "code dir" / "echo_args.py"
        echo.parent.mkdir()
        echo.write_text("import os, sys, json\nprint(json.dumps({'argv': sys.argv[1:], 'isolated': sys.flags.isolated, "
                        "'no_site': sys.flags.no_site, 'dont_write_bytecode': sys.flags.dont_write_bytecode, "
                        "'arm': os.environ.get('SP_TEST_DUMMY'), 'data': os.environ.get('JARVIS_DATA_ROOT'), "
                        "'pyc': sys.pycache_prefix}))\n", encoding="ascii")
        queue = self.tmp / "JARVIS" / "areas" / "network" / "outbox" / "my queue.json"
        log = self.tmp / "task.log"
        nopyc = self.tmp / "nopyc"
        p = self.kit(f"Get-SenderTaskArguments '{sys.executable}' '{echo}' '{queue}' '{self.tmp / 'JARVIS'}' '{nopyc}' '{log}' 'SP_TEST_DUMMY'")
        args = p.stdout.strip().splitlines()[-1]
        self.assertTrue(args.startswith('/d /s /c "'), args)
        r = subprocess.run(f'"{CMD}" {args}', capture_output=True, text=True, timeout=120, shell=False)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        got = json.loads(log.read_text(encoding="utf-8").strip().splitlines()[-1])
        self.assertEqual(got["argv"], ["send-next", "--live", "--queue", str(queue)])
        self.assertEqual(got["isolated"], 1)
        self.assertEqual(got["no_site"], 1)
        self.assertEqual(got["dont_write_bytecode"], 1)
        self.assertEqual(got["arm"], "1")
        self.assertEqual(got["data"], str(self.tmp / "JARVIS"))
        self.assertEqual(got["pyc"], str(nopyc))

    def test_unsafe_paths_refused(self):
        for bad in (r"C:\a&b\q.json", r"C:\a%PATH%\q.json", r'C:\a"b\q.json', r"\\srv\share\q.json", r"C:\a^b\q.json"):
            p = self.kit(f"try {{ Get-SenderTaskArguments 'C:\\p\\python.exe' 'C:\\c\\run.py' '{bad}' 'C:\\J' 'C:\\n' 'C:\\l.log' 'X' }} catch {{ 'REFUSED ' + $_.Exception.Message }}")
            self.assertIn("REFUSED", p.stdout, bad)

    def test_xml(self):
        p = self.kit("$a = Get-SenderTaskArguments 'C:\\ProgramData\\jarvis-sender\\python\\python.exe' "
                     "'C:\\ProgramData\\jarvis-sender\\code\\os\\forge\\st-autosend\\run.py' "
                     "'C:\\Users\\lionelke\\Downloads\\JARVIS\\areas\\network\\outbox\\q.json' 'C:\\Users\\lionelke\\Downloads\\JARVIS' "
                     "'C:\\ProgramData\\jarvis-sender\\python\\nopyc' 'C:\\ProgramData\\jarvis-sender\\receipts\\task.log' 'ST_AUTOSEND_ALLOW'; "
                     "$x = Get-SenderTaskXml 'PC\\jarvis-sender' 'C:\\Windows\\System32\\cmd.exe' $a 'C:\\ProgramData\\jarvis-sender\\code' $false '\\JARVIS\\st-autosend-sender' '2026-11-23T09:00:00'; "
                     "$d = [xml]$x; $n = New-Object Xml.XmlNamespaceManager($d.NameTable); $n.AddNamespace('t','http://schemas.microsoft.com/windows/2004/02/mit/task'); "
                     "'LOGON=' + $d.SelectSingleNode('//t:LogonType',$n).InnerText; 'RUNLEVEL=' + $d.SelectSingleNode('//t:RunLevel',$n).InnerText; "
                     "'ENABLED=' + $d.SelectSingleNode('//t:Settings/t:Enabled',$n).InnerText; 'MULTI=' + $d.SelectSingleNode('//t:MultipleInstancesPolicy',$n).InnerText; "
                     "'LIMIT=' + $d.SelectSingleNode('//t:ExecutionTimeLimit',$n).InnerText; 'SAME=' + ($d.SelectSingleNode('//t:Arguments',$n).InnerText -ceq $a); "
                     "'USER=' + $d.SelectSingleNode('//t:UserId',$n).InnerText")
        out = p.stdout
        for want in ("LOGON=Password", "RUNLEVEL=LeastPrivilege", "ENABLED=false", "MULTI=IgnoreNew", "LIMIT=PT15M",
                     "SAME=True", "USER=PC\\jarvis-sender"):
            self.assertIn(want, out, out + p.stderr)

    def test_installer_refuses_send_day_and_outside_queues(self):
        root = make_send_root(self.tmp)
        for q in (str(REPO / "areas" / "network" / "outbox" / "send-day" / "2026-11-20.json"), str(self.tmp / "q.json")):
            p = ps_file(HERE / "install-sender-task.ps1", "-Queue", q, "-SendRoot", str(root), "-RepoRoot", str(REPO))
            self.assertNotEqual(p.returncode, 0, q)

    def test_installer_dry_run_not_ready_without_a_pin(self):
        root = make_send_root(self.tmp)
        p = ps_file(HERE / "install-sender-task.ps1", "-Queue", "areas/network/outbox/q.json", "-SendRoot", str(root), "-RepoRoot", str(REPO))
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("Not ready to register", p.stdout)
        self.assertIn("no pin file", p.stdout)


# ---------------------------------------------------------------- 6. the patch file

class PatchFile(Tmp):
    def base_hashes(self) -> dict[str, str]:
        head = PATCH.read_text(encoding="utf-8").split("\ndiff --git", 1)[0]
        return dict((m.group(2), m.group(1)) for m in re.finditer(r"^#\s+([0-9a-f]{64})\s+os/forge/st-autosend/(\S+)$", head, re.M))

    def test_new_file_hunk_equals_the_kit_copy(self):
        text = PATCH.read_text(encoding="utf-8")
        m = re.search(r"diff --git a/os/forge/st-autosend/sender_layout.py b/os/forge/st-autosend/sender_layout.py\n"
                      r"new file mode \d+\nindex \S+\n--- /dev/null\n\+\+\+ b/os/forge/st-autosend/sender_layout.py\n"
                      r"@@ -0,0 \+1,(\d+) @@\n(.*?)(?=\ndiff --git |\Z)", text, re.S)
        self.assertIsNotNone(m, "no new-file hunk for sender_layout.py")
        body = "\n".join(line[1:] for line in m.group(2).split("\n") if line.startswith("+")) + "\n"
        self.assertEqual(body, (HERE / "patch" / "sender_layout.py").read_text(encoding="utf-8"))

    def test_header_records_five_base_hashes(self):
        self.assertEqual(sorted(self.base_hashes()), sorted(["ledger.py", "policy.py", "run.py", "transport.py", "writethrough.py"]))

    def test_applies_to_the_recorded_base_or_says_it_moved(self):
        want = self.base_hashes()
        have = {n: sha((ST / n).read_bytes()) for n in want}
        moved = [n for n in want if want[n] != have[n]]
        if moved:
            self.skipTest(f"base moved since the patch was cut ({', '.join(moved)}): rebuild with patch/make_patch.py")
        g = self.tmp / "g"
        (g / "os" / "forge" / "st-autosend").mkdir(parents=True)
        for n in want:
            shutil.copyfile(ST / n, g / "os" / "forge" / "st-autosend" / n)
        subprocess.run(["git", "init", "-q"], cwd=g, check=True)
        r = subprocess.run(["git", "apply", "--check", str(PATCH)], cwd=g, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_make_patch_reproduces_the_patch_on_its_base(self):
        want = self.base_hashes()
        have = {n: sha((ST / n).read_bytes()) for n in want}
        if any(want[n] != have[n] for n in want):
            self.skipTest("base moved: make_patch is exercised by the E2E class on the live base")
        out = self.tmp / "out"
        r = subprocess.run([sys.executable, "-B", str(HERE / "patch" / "make_patch.py"), "--base", str(ST), "--out", str(out)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        g = self.tmp / "g2"
        (g / "os" / "forge" / "st-autosend").mkdir(parents=True)
        for n in want:
            shutil.copyfile(ST / n, g / "os" / "forge" / "st-autosend" / n)
        subprocess.run(["git", "init", "-q"], cwd=g, check=True)
        # core.autocrlf=false: with this account's global autocrlf=true, git apply writes CRLF
        # and the pinned files would change bytes (README, "Landing the patch").
        r = subprocess.run(["git", "-c", "core.autocrlf=false", "apply", str(PATCH)], cwd=g, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        for f in out.iterdir():
            self.assertEqual((g / "os" / "forge" / "st-autosend" / f.name).read_bytes(), f.read_bytes(), f.name)


# ---------------------------------------------------------------- 7. end to end (SENDER_E2E=1)

@unittest.skipUnless(E2E, "set SENDER_E2E=1 (builds a temp sender interpreter, about a minute)")
class EndToEnd(unittest.TestCase):
    """The promoted, patched lane running in a temp send root under the sender's own interpreter."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="sp-e2e-"))
        cls.root = cls.tmp / "root"
        for d in ("pin", "state", "receipts", "chrome", "code"):
            (cls.root / d).mkdir(parents=True)
        r = ps_file(HERE / "setup-sender.ps1", "-Step", "Python", "-SendRoot", str(cls.root), "-Apply")
        assert r.returncode == 0, r.stdout + r.stderr
        cls.py = cls.root / "python" / "python.exe"
        # a code-source repo: the live pinned files, with st-autosend patched by make_patch
        cls.src = cls.tmp / "src"
        rels = cls.pinned_rels()
        for rel in rels:
            if rel.startswith("os/forge/st-autosend/"):
                continue
            (cls.src / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / rel, cls.src / rel)
        st = cls.src / "os" / "forge" / "st-autosend"
        r = subprocess.run([sys.executable, "-B", str(HERE / "patch" / "make_patch.py"), "--base", str(ST), "--out", str(st)],
                           capture_output=True, text=True)
        assert r.returncode == 0, r.stdout + r.stderr
        shutil.copyfile(cls.root / "pin" / "python-pin.json", st / "venv-pin.json")
        rels = cls.pinned_rels(st / "run.py")
        cls.rels = rels
        m = manifest_of(cls.src, rels)
        (st / "MANIFEST.json").write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
        cls.digest = m["digest"]
        (cls.src / "os" / "forge" / "audits").mkdir(parents=True, exist_ok=True)
        cls.audit = cls.src / "os" / "forge" / "audits" / "2099-01-01-st-autosend-e2e.md"
        cls.audit.write_text(f"# e2e\n\nst-autosend-pin: {cls.digest} SHIP\n", encoding="utf-8")
        r = ps_file(HERE / "promote.ps1", "-Digest", cls.digest, "-Audit", str(cls.audit), "-RepoRoot", str(cls.src),
                    "-SendRoot", str(cls.root), "-Apply")
        assert r.returncode == 0, r.stdout + r.stderr
        cls.run_py = cls.root / "code" / "os" / "forge" / "st-autosend" / "run.py"

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    @staticmethod
    def pinned_rels(run_py: Path | None = None) -> list[str]:
        text = (run_py or ST / "run.py").read_text(encoding="utf-8")
        block = re.search(r"^PINNED = \[(.*?)^\]", text, re.S | re.M).group(1)
        names = {"HERE": "os/forge/st-autosend", "P.OUTBOUND": "bin/outbound", "P.OUTREACH": "os/career/outreach",
                 "P.SLOP": "bin/slop", "P.SEND_DAY": "bin/career", "P.REPO": ""}
        out = []
        for item in re.findall(r"(HERE|P\.[A-Z_]+)((?:\s*/\s*\"[^\"]+\")*)", block):
            if item[0] == "P.CLAIMS_OK":
                out.append("os/career/outreach/confirmed-claims.json")
                continue
            segs = re.findall(r'"([^"]+)"', item[1])
            out.append("/".join(([names[item[0]]] if names[item[0]] else []) + segs))
        return out

    def env(self, data: Path | None) -> dict:
        e = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON") and k not in ("ST_AUTOSEND_ALLOW", SL.DATA_ENV)}
        if data is not None:
            e[SL.DATA_ENV] = str(data)
        return e

    def sender(self, *args: str, data: Path | None = REPO, stdin: str | None = None, script: Path | None = None) -> subprocess.CompletedProcess:
        return subprocess.run([str(self.py), "-I", "-S", "-B", str(script or self.run_py), *args], input=stdin,
                              capture_output=True, text=True, encoding="utf-8", errors="replace",
                              env=self.env(data), timeout=600, cwd=str(self.root / "code"))

    def test_status_in_send_root_mode(self):
        r = self.sender("status")
        out = r.stdout + r.stderr
        self.assertEqual(r.returncode, 0, out)
        self.assertIn("layout    : send-root", out)
        self.assertIn("audit pin : OK, pinned by", out)
        self.assertIn("code      : OK", out, out)
        self.assertIn(str(self.root / "state"), out)

    def test_repo_pin_counts_for_nothing(self):
        """A forged pin in the data repo's audits changes nothing: the send root reads only pin\\."""
        pin = self.root / "pin" / "st-autosend-pin.txt"
        keep = pin.read_bytes()
        try:
            pin.write_text("st-autosend-pin: " + "0" * 64 + " SHIP\n", encoding="ascii")
            r = self.sender("status")
            self.assertIn("NOT LIVE", r.stdout, r.stdout + r.stderr)
        finally:
            pin.write_bytes(keep)

    def test_check_matches_the_repo_lane_on_the_same_queue(self):
        packs = sorted((REPO / "areas" / "network" / "outbox").glob("*-gmail-eclub-format/drafts.json"))
        if not packs:
            self.skipTest("no E-Club pack in the outbox")
        q = str(packs[-1])
        r = self.sender("check", "--summary", "--queue", q)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        mine = r.stdout.strip().splitlines()[0]
        base = subprocess.run([sys.executable, "-B", "-I", str(ST / "run.py"), "check", "--summary", "--queue", q],
                              capture_output=True, text=True, encoding="utf-8", errors="replace", env=self.env(None),
                              timeout=600, cwd=str(REPO))
        self.assertEqual(base.returncode, 0, base.stdout + base.stderr)
        self.assertEqual(mine, base.stdout.strip().splitlines()[0])
        self.assertEqual(r.stdout.strip().splitlines()[1:], base.stdout.strip().splitlines()[1:])

    def test_writethrough_writes_data_and_runs_nothing_from_it(self):
        data = make_data_repo(self.tmp / "wt")
        slug = "pat-test"
        (data / "areas" / "network" / "contacts" / f"{slug}.md").write_text(
            '---\nname: "Pat"\ntier: "vp"\nfirm: "Example"\nemail: "p@example.com"\n---\n\n## Why them\n\nx\n', encoding="utf-8")
        (data / "areas" / "network" / "learning" / "outcomes.jsonl").write_text("", encoding="utf-8")
        marks = []
        for rel, name in (("os/career/outreach", "snapshot"), ("os/career/connect", "connect"), ("bin/network", "json")):
            d = data / rel
            d.mkdir(parents=True, exist_ok=True)
            mark = self.tmp / f"ran-{name}.mark"
            (d / f"{name}.py").write_text(f"open(r'{mark}', 'w').write('ran')\n", encoding="utf-8")
            marks.append(mark)
        wt = self.root / "code" / "os" / "forge" / "st-autosend" / "writethrough.py"
        r = self.sender(slug, "2026-11-20", data=data, stdin="Hi Pat,\n\nbody\n", script=wt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("written through", r.stdout)
        text = (data / "areas" / "network" / "contacts" / f"{slug}.md").read_text(encoding="utf-8")
        self.assertIn("first_touch: 2026-11-20", text)
        self.assertIn("first_touch_by: st-autosend", text)
        row = json.loads((data / "areas" / "network" / "learning" / "outcomes.jsonl").read_text(encoding="utf-8").splitlines()[-1])
        self.assertEqual((row["id"], row["source"], row["mailbox"]), (slug, "st-autosend", "gmail"))
        for m in marks:
            self.assertFalse(m.exists(), f"a module planted in the data repo ran: {m.name}")
        self.assertEqual(list((self.root / "code").rglob("*.mark")), [])

    def test_layout_refusals_stop_the_process(self):
        r = self.sender("status", data=None)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("layout refused", r.stderr)
        r = self.sender("status", data=self.root / "state")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("inside the send root", r.stderr)

    def test_manifest_write_refused_in_the_send_root(self):
        r = self.sender("manifest", "--write")
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
        self.assertIn("never rewritten in place", r.stdout)

    def test_wrong_interpreter_is_reported(self):
        """The promoted code run by lionelke's venv python: status reports code problems (the venv
        is not the pinned interpreter), and the layout module names the exact one."""
        r = subprocess.run([sys.executable, "-B", "-I", str(self.run_py), "status"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=self.env(REPO), timeout=600, cwd=str(self.root / "code"))
        line = [x for x in r.stdout.splitlines() if x.startswith("code      :")]
        self.assertTrue(line and "problem" in line[0], r.stdout + r.stderr)
        probe = ("import importlib.util, sys; s = importlib.util.spec_from_file_location('sl', sys.argv[1]); "
                 "m = importlib.util.module_from_spec(s); s.loader.exec_module(m); print(m.sender_python_problems())")
        r = subprocess.run([sys.executable, "-B", "-I", "-c", probe, str(self.run_py.parent / "sender_layout.py")],
                           capture_output=True, text=True, env=self.env(REPO), timeout=120)
        self.assertIn("not the sender's interpreter", r.stdout, r.stdout + r.stderr)

    def test_installer_verifies_code_and_catches_a_tamper(self):
        packs = sorted((REPO / "areas" / "network" / "outbox").glob("*-gmail-eclub-format/drafts.json"))
        q = str(packs[-1]) if packs else str(REPO / "areas" / "network" / "outbox" / "q.json")
        args = ("-Queue", q, "-SendRoot", str(self.root), "-RepoRoot", str(REPO))
        r = ps_file(HERE / "install-sender-task.ps1", *args)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("hashes to the pinned digest", r.stdout)
        self.assertIn("python verifies against pin", r.stdout)
        pol = self.root / "code" / "os" / "forge" / "st-autosend" / "policy.py"
        keep = pol.read_bytes()
        try:
            pol.write_bytes(keep + b"\n# tamper\n")
            r = ps_file(HERE / "install-sender-task.ps1", *args)
            self.assertIn("promote again", r.stdout)
            self.assertIn("Not ready to register", r.stdout)
        finally:
            pol.write_bytes(keep)


if __name__ == "__main__":
    unittest.main(verbosity=1)
