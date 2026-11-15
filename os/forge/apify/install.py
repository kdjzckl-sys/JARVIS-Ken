"""install.py -- copy the audited runner out of the auto-committed repo. Stdlib only.

Refuses unless an ultron audit in os/forge/audits/ carries, OUTSIDE any fenced code block,
for THESE bytes:
    apify-pin: apify_run.py <sha256>
    apify-pin: allowlist.json <sha256>
    apify-verdict: SHIP
Each copy is verified against the AUDITED hash before it replaces anything, then marked
read-only in %LOCALAPPDATA%\\jarvis\\apify\\app\\. `run` refuses from anywhere else, and the
runner itself refuses an allowlist that differs from the hash it carries. No pip, no
venv, no network.

    py -3 -I os/forge/apify/install.py            # verify + install
    py -3 -I os/forge/apify/install.py --verify   # verify only, change nothing
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import stat
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUDITS = HERE.parent / "audits"
FILES = ("apify_run.py", "allowlist.json")
AUDIT_GLOB = "*apify*.md"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _unfenced(text: str) -> str:
    return re.sub(r"(?ms)^\s*(```|~~~).*?^\s*\1[^\n]*$", "", text)


def audit_ok(audits: Path = AUDITS) -> tuple[bool, str, dict]:
    want = {f: sha(HERE / f) for f in FILES}
    for audit in sorted(audits.glob(AUDIT_GLOB), reverse=True):
        text = _unfenced(audit.read_text(encoding="utf-8", errors="replace"))
        pins = dict(re.findall(r"(?m)^apify-pin:\s*(\S+)\s+([0-9a-f]{64})\s*$", text))
        verdicts = re.findall(r"(?m)^apify-verdict:\s*(\S+)\s*$", text)
        if pins == want and verdicts and verdicts[-1] == "SHIP":
            return True, f"{audit.name} pins these bytes, verdict SHIP", want
    return False, "no audit pins these exact bytes with apify-verdict: SHIP " + str(want), want


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    ok, why, want = audit_ok(AUDITS)
    print(why)
    if not ok:
        return 2
    if "--verify" in argv:
        return 0
    lad = os.environ.get("LOCALAPPDATA")
    if not lad:
        print("LOCALAPPDATA is unset")
        return 4
    app = Path(lad) / "jarvis" / "apify" / "app"
    app.mkdir(parents=True, exist_ok=True)
    for f in FILES:
        tmp = app / (f + ".tmp")
        shutil.copyfile(HERE / f, tmp)
        if sha(tmp) != want[f]:
            tmp.unlink()
            print(f"{f} changed since the audit check; nothing replaced")
            return 5
        dest = app / f
        if dest.exists():
            os.chmod(dest, stat.S_IREAD | stat.S_IWRITE)
        os.replace(tmp, dest)
        os.chmod(dest, stat.S_IREAD)
    print(f"installed {', '.join(FILES)} -> {app} (read-only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
