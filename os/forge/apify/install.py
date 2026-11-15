"""install.py -- copy the audited runner out of the auto-committed repo. Stdlib only.

Refuses unless an ultron audit in os/forge/audits/ carries, for THESE bytes:
    apify-pin: apify_run.py <sha256>
    apify-pin: allowlist.json <sha256>
    apify-verdict: SHIP
Then copies both files to %LOCALAPPDATA%\\jarvis\\apify\\app\\ and re-hashes the copies.
`run` refuses from anywhere else. No pip, no venv, no network.

    py -3 -I os/forge/apify/install.py            # verify + install
    py -3 -I os/forge/apify/install.py --verify   # verify only, change nothing
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUDITS = HERE.parent / "audits"
FILES = ("apify_run.py", "allowlist.json")
AUDIT_GLOB = "*apify*.md"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def audit_ok(audits: Path = AUDITS) -> tuple[bool, str]:
    want = {f: sha(HERE / f) for f in FILES}
    for audit in sorted(audits.glob(AUDIT_GLOB), reverse=True):
        text = audit.read_text(encoding="utf-8", errors="replace")
        pins = dict(re.findall(r"(?m)^apify-pin:\s*(\S+)\s+([0-9a-f]{64})\s*$", text))
        verdicts = re.findall(r"(?m)^apify-verdict:\s*(\S+)\s*$", text)
        if pins == want and verdicts and verdicts[-1] == "SHIP":
            return True, f"{audit.name} pins these bytes, verdict SHIP"
    return False, "no audit pins these exact bytes with apify-verdict: SHIP " + str(want)


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    ok, why = audit_ok()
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
        os.replace(tmp, app / f)
        if sha(app / f) != sha(HERE / f):
            print(f"copy of {f} does not hash-match; removed")
            (app / f).unlink()
            return 5
    print(f"installed {', '.join(FILES)} -> {app}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
