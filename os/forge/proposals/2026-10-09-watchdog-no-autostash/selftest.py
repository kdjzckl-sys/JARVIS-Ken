"""Behaviour test for the staged watchdog git-sync patch, on throwaway repos only.

Extracts the REAL functions and the git-sync block from a watchdog file, wraps them in
a harness with a stub logger, and runs them against a temp bare origin + two clones.
Never touches the JARVIS repo, never starts any daemon.
Usage: python -I selftest.py <watchdog.ps1> <empty temp dir>
"""
import os
import shutil
import subprocess
import sys

WD, TMP = sys.argv[1], sys.argv[2]
LINES = open(WD, encoding="utf-8-sig").read().split("\n")


def grab_function(name):
    start = next(i for i, l in enumerate(LINES) if l.startswith("function %s {" % name))
    end = next(i for i in range(start + 1, len(LINES)) if LINES[i] == "}")
    return "\n".join(LINES[start:end + 1])


def grab_sync_block():
    start = next(i for i, l in enumerate(LINES) if l.startswith("$prevEAP = $ErrorActionPreference"))
    fin = next(i for i in range(start, len(LINES)) if LINES[i].strip() == "$ErrorActionPreference = $prevEAP")
    return "\n".join(LINES[start:fin + 2])


FUNCS = ["Get-StateValue", "Write-Dedup", "Clear-Dedup", "Get-StashTop", "Restore-OrphanedAutostash"]
if any(l.startswith("function Invoke-SyncPush {") for l in LINES):
    FUNCS.append("Invoke-SyncPush")


def git(cwd, *args, check=True):
    r = subprocess.run(["git", "-C", cwd] + list(args), capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), r.stderr))
    return r.stdout.strip()


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def harness(box, log):
    body = [
        "$ErrorActionPreference = 'Stop'",
        "$RepoRoot = '%s'" % box,
        "$LogFile = '%s'" % log,
        "$State = @{}",
        "function Write-WatchdogLog { param([string]$Message) Add-Content -LiteralPath $LogFile -Value $Message }",
        "function Clear-StuckRebase { return $false }",
    ] + [grab_function(f) for f in FUNCS] + [grab_sync_block()]
    p = os.path.join(os.path.dirname(box), "harness.ps1")
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        f.write("\n".join(body) + "\n")
    r = subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", p],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("harness failed: %s %s" % (r.stdout, r.stderr))
    return open(log, encoding="utf-8").read() if os.path.exists(log) else ""


SEQ = [0]


def fresh():
    # One new folder per scenario: git marks object files read-only on Windows, so
    # deleting and reusing a folder fails. Pass an empty temp dir; it is left behind.
    SEQ[0] += 1
    base = os.path.join(TMP, "s%d" % SEQ[0])
    os.makedirs(base)
    origin, box, other = (os.path.join(base, n) for n in ("origin.git", "box", "other"))
    subprocess.run(["git", "init", "--bare", "-b", "main", origin], check=True, capture_output=True)
    for clone in (box, other):
        subprocess.run(["git", "clone", "-q", origin, clone], check=True, capture_output=True)
        git(clone, "config", "user.email", "t@t")
        git(clone, "config", "user.name", "t")
        git(clone, "config", "core.autocrlf", "false")
    write(os.path.join(box, "a.txt"), "line1\n")
    git(box, "add", "a.txt")
    git(box, "commit", "-qm", "init")
    git(box, "push", "-q", "origin", "main")
    git(other, "pull", "-q", "origin", "main")
    return origin, box, other


def stash_count(box):
    out = git(box, "stash", "list")
    return 0 if not out else len(out.splitlines())


results = []


def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))


# S1: dirty tree + box ahead -> push, no stash, edit intact
origin, box, other = fresh()
write(os.path.join(box, "b.txt"), "b\n"); git(box, "add", "b.txt"); git(box, "commit", "-qm", "b")
write(os.path.join(box, "a.txt"), "line1\nUNCOMMITTED\n")
log = harness(box, os.path.join(TMP, "s1.log"))
check("S1 no stash", stash_count(box) == 0)
check("S1 edit intact", "UNCOMMITTED" in open(os.path.join(box, "a.txt")).read())
check("S1 pushed", git(origin, "rev-parse", "main") == git(box, "rev-parse", "HEAD"), log)

# S2: dirty tree + origin ahead -> no pull, no stash, SKIP logged
origin, box, other = fresh()
write(os.path.join(other, "c.txt"), "c\n"); git(other, "add", "c.txt"); git(other, "commit", "-qm", "c"); git(other, "push", "-q", "origin", "main")
head0 = git(box, "rev-parse", "HEAD")
write(os.path.join(box, "a.txt"), "line1\nUNCOMMITTED\n")
log = harness(box, os.path.join(TMP, "s2.log"))
check("S2 no stash", stash_count(box) == 0)
check("S2 edit intact", "UNCOMMITTED" in open(os.path.join(box, "a.txt")).read())
check("S2 HEAD unchanged (pull deferred)", git(box, "rev-parse", "HEAD") == head0)
check("S2 SKIP logged", "SKIP git-pull" in log, log)

# S3: clean tree, diverged without conflict -> pull --rebase + push
origin, box, other = fresh()
write(os.path.join(other, "c.txt"), "c\n"); git(other, "add", "c.txt"); git(other, "commit", "-qm", "c"); git(other, "push", "-q", "origin", "main")
write(os.path.join(box, "d.txt"), "d\n"); git(box, "add", "d.txt"); git(box, "commit", "-qm", "d")
log = harness(box, os.path.join(TMP, "s3.log"))
check("S3 pulled c.txt", os.path.exists(os.path.join(box, "c.txt")), log)
check("S3 pushed", git(origin, "rev-parse", "main") == git(box, "rev-parse", "HEAD"), log)
check("S3 no stash", stash_count(box) == 0)

# S4: clean tree, conflicting divergence -> pull fails cleanly, no stash, no rebase left
origin, box, other = fresh()
write(os.path.join(other, "a.txt"), "THEIRS\n"); git(other, "commit", "-qam", "theirs"); git(other, "push", "-q", "origin", "main")
write(os.path.join(box, "a.txt"), "OURS\n"); git(box, "commit", "-qam", "ours")
head0 = git(box, "rev-parse", "HEAD")
log = harness(box, os.path.join(TMP, "s4.log"))
check("S4 no stash", stash_count(box) == 0)
check("S4 no rebase in progress", not os.path.exists(os.path.join(box, ".git", "rebase-merge"))
      and not os.path.exists(os.path.join(box, ".git", "rebase-apply")))
check("S4 HEAD restored", git(box, "rev-parse", "HEAD") == head0)
check("S4 error logged", "ERROR git-pull" in log, log)

# S5: only an untracked file -> treated as clean, pull proceeds, file survives
origin, box, other = fresh()
write(os.path.join(other, "c.txt"), "c\n"); git(other, "add", "c.txt"); git(other, "commit", "-qm", "c"); git(other, "push", "-q", "origin", "main")
write(os.path.join(box, "new-untracked.txt"), "keep me\n")
log = harness(box, os.path.join(TMP, "s5.log"))
check("S5 pulled", os.path.exists(os.path.join(box, "c.txt")), log)
check("S5 untracked survives", os.path.exists(os.path.join(box, "new-untracked.txt")))
check("S5 no stash", stash_count(box) == 0)

# S6: THE BUG. Uncommitted edit to a file that origin also changed. Under the old code
# the pull succeeds, re-applying the autostash conflicts, git parks the edit in
# refs/stash and the working tree silently loses it. Patched code must never stash.
origin, box, other = fresh()
write(os.path.join(other, "a.txt"), "THEIRS\n"); git(other, "commit", "-qam", "theirs"); git(other, "push", "-q", "origin", "main")
write(os.path.join(box, "a.txt"), "MINE-UNCOMMITTED\n")
log = harness(box, os.path.join(TMP, "s6.log"))
check("S6 no stash (edit not swallowed)", stash_count(box) == 0, "stash list: %s" % git(box, "stash", "list"))
check("S6 edit intact in working tree", "MINE-UNCOMMITTED" in open(os.path.join(box, "a.txt")).read(),
      "a.txt now: %r" % open(os.path.join(box, "a.txt")).read())

ok = sum(1 for _, c, _ in results if c)
for name, c, detail in results:
    print("%s  %s%s" % ("PASS" if c else "FAIL", name, "" if c else "  | " + detail.replace("\n", " / ")[:300]))
print("%d/%d passed  (%s)" % (ok, len(results), os.path.basename(os.path.dirname(os.path.abspath(WD)))))
sys.exit(0 if ok == len(results) else 1)
