"""Apply the staged watchdog patch. Run by whoever holds bin/ (JARVIS / Kenneth), not ANVIL.

Refuses unless the live bin/jarvis-watchdog.ps1 still has the exact sha256 the patch was
built against (SOURCE_SHA256), so a concurrent edit is never overwritten. Keeps a backup.
Usage: python -I apply.py <repo_root>            (dry run: prints what it would do)
       python -I apply.py <repo_root> --apply
"""
import hashlib
import os
import shutil
import sys

AUDITED = "40ada8f1df099ad36d16adc556f1cba057f8747d4c57c92c3ad70882dfabf44e"  # ultron gate 2026-10-09: SHIP

root = sys.argv[1]
do_it = "--apply" in sys.argv
here = os.path.dirname(os.path.abspath(__file__))
live = os.path.join(root, "bin", "jarvis-watchdog.ps1")
staged = os.path.join(here, "jarvis-watchdog.ps1")
data = open(staged, "rb").read()
got = hashlib.sha256(data).hexdigest()
if got != AUDITED:
    print("REFUSED: staged watchdog %s is not the audited build %s - re-gate it with ultron" % (got[:12], AUDITED[:12]))
    sys.exit(4)
want = open(os.path.join(here, "SOURCE_SHA256"), encoding="ascii").read().split()[0]
have = hashlib.sha256(open(live, "rb").read()).hexdigest()
if have != want:
    print("REFUSED: live watchdog changed since the patch was built (%s != %s). Rebuild: python -I build_patch.py <repo_root>" % (have[:12], want[:12]))
    sys.exit(3)
backup = os.path.join(here, "jarvis-watchdog.ps1.pre-patch")
if not do_it:
    print("DRY RUN ok: live matches %s. --apply would back up to %s and copy the staged file over bin/jarvis-watchdog.ps1" % (want[:12], backup))
    sys.exit(0)
shutil.copyfile(live, backup)
tmp = live + ".apply-tmp"
with open(tmp, "wb") as f:
    f.write(data)
os.replace(tmp, live)   # atomic on one volume: a tick starting mid-apply never reads a half-written script
print("APPLIED. Backup: %s. The watchdog task re-reads the script each tick, so no restart is needed (confirm with the next 'SYNC' or 'SKIP git-pull' line in its log)." % backup)
