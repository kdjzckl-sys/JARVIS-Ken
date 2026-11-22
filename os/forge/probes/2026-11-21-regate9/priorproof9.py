"""Can the first run's 13:32 logs for Regate5Guard / Regate8Probes stand in for a live run? Prove by hash
that every input those two classes read is byte-identical now to 13:32 (read-only).
Inputs: the pinned set (guard.ps1 among them), test_st_autosend.py (GUARD_ROWS live in it), and the regate-8
probe scripts Regate8Probes runs. py -3 -I -B priorproof9.py <repo> <ultron9 scratch>"""
import hashlib, json, re, subprocess, sys
from pathlib import Path

repo, S = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
prior = repo / "os" / "forge" / "probes" / "2026-11-21-regate9-prior"


def git(*a):
    return subprocess.run(["git", "-c", "core.fsmonitor=false", "-C", str(repo), *a], capture_output=True, text=True).stdout


# 1. the pinned set: the first run's 13:20 digest, ANVIL's 00:00 snapshot, my live digest now
m9 = (prior / "mbase9.out").read_text(encoding="utf-8", errors="replace")
d1320 = re.search(r"LIVE DIGEST:?\s*([0-9a-f]{64})", m9) or re.search(r"([0-9a-f]{64})", m9)
live = json.loads((S / "base9r2" / "live-files.json").read_text())
snap = prior / "base9-recheck" / "live-files.json"
s00 = json.loads(snap.read_text()) if snap.exists() else {}
print("pinned digest 13:20 (mbase9.out):", d1320.group(1)[:16] if d1320 else "not found")
print("pinned digest now (mine):        ", live["digest"][:16])
print("per-file map now == ANVIL 00:00: ", live["files"] == s00.get("files"))

# 2. the test file and the regate-8 probe scripts: last commit time, and working tree == HEAD
tf = "os/forge/st-autosend/test_st_autosend.py"
r8 = "os/forge/probes/2026-11-21-regate8"
for p in (tf, r8):
    print(f"last commit touching {p}: {git('log', '-1', '--format=%h %ad', '--date=format:%m-%d %H:%M', '--', p).strip()}")
    print(f"  working tree vs HEAD: {git('diff', '--stat', 'HEAD', '--', p).strip() or 'identical'}"
          f" | untracked: {git('ls-files', '-o', '--exclude-standard', '--', p).strip() or 'none'}")

# 3. what the 13:32 logs say about the two classes
for tag in ("py3", "venv"):
    f = prior / f"{tag}_test_st_autosend.log"
    t = f.read_text(encoding="utf-8", errors="replace")
    lines = [l for l in t.splitlines() if re.search(r"Regate5Guard|Regate8Probes|^Ran |^OK|^FAILED|skipped", l)]
    print(f"--- {tag} 13:32 log: " + " | ".join(lines[-6:]))
