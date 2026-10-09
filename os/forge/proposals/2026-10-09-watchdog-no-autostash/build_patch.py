"""Build the staged watchdog patch: never pull --autostash over a dirty tree.

Reads bin/jarvis-watchdog.ps1 (UTF-8 BOM, LF), applies exact-match replacements,
writes the patched copy next to this script, and records the source sha256 so the
apply step can refuse if the live file changed since. Never writes bin/.
Usage: python -I build_patch.py <repo_root>
"""
import hashlib
import os
import sys

ROOT = sys.argv[1]
SRC = os.path.join(ROOT, "bin", "jarvis-watchdog.ps1")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "jarvis-watchdog.ps1")
BOM = bytes([0xEF, 0xBB, 0xBF])

raw = open(SRC, "rb").read()
assert raw[:3] == BOM, "expected UTF-8 BOM"
assert raw.count(bytes([13])) == 0, "expected LF-only"
src_sha = hashlib.sha256(raw).hexdigest()
text = raw[3:].decode("utf-8")


def once(old, new, count=1):
    global text
    n = text.count(old)
    assert n == count, "expected %d match(es), found %d for: %r" % (count, n, old[:80])
    text = text.replace(old, new)


# 1. Header comment: the pull no longer autostashes.
once(r'''# Pull anything new on origin down (rebase --autostash so local auto-commits
# never block it), then push the box's own auto-committed work back up so origin
''', r'''# Pull anything new on origin down (rebase, NEVER --autostash: a tree with
# uncommitted edits defers the pull to a clean tick - see the dirty-tree branch
# below), then push the box's own auto-committed work back up so origin
''')

# 2. Shared push helper, defined before the sync block runs.
once(r'''# ---------------------------------------------------------------------------
# Off-box backup git sync.
''', r'''# ---------------------------------------------------------------------------
# Push the box's committed work to origin when it is ahead. Shared by the clean
# path (after a pull) and the dirty-tree path (fetch only). A push never touches
# the working tree, so it is safe while uncommitted edits sit there; a rejected
# push (origin moved) is logged and left for the next clean tick's pull.
# ---------------------------------------------------------------------------
function Invoke-SyncPush {
    $ahead = (& git -C $RepoRoot rev-list --count origin/main..main 2>$null)
    if ($ahead -and ([int]$ahead) -gt 0) {
        $pushOut = (& git -C $RepoRoot push origin main 2>&1)
        if ($LASTEXITCODE -ne 0) {
            $msg = ($pushOut -join ' ') -replace '\s+', ' '
            if ($msg.Length -gt 300) { $msg = $msg.Substring(0, 300) + '...' }
            Write-Dedup 'git-push' "ERROR git-push - $msg"
        } else {
            Clear-Dedup 'git-push'
            Write-WatchdogLog "SYNC push - $ahead local commit(s) sent to origin"
        }
    } else {
        # Nothing to push is also "not failing". Without this, a past push
        # error stays pending in the state file until the next commit
        # happens to land, and then reports a stale repeat count.
        Clear-Dedup 'git-push'
    }
}

# ---------------------------------------------------------------------------
# Off-box backup git sync.
''')

# 3. Dirty-tree branch ahead of the pull.
once(r'''    } else {
        $before      = (& git -C $RepoRoot rev-parse HEAD 2>$null)
''', r'''    } elseif (& git -C $RepoRoot status --porcelain --untracked-files=no 2>$null) {
        # Uncommitted edits in the tree (ANVIL, 2026-10-09). Never pull/rebase over
        # them: `pull --rebase --autostash` stashed the tree every tick, and each
        # time the pull then failed the stash was orphaned - 65 of them between
        # 08-02 and 10-09, one of which swallowed an agent's in-progress edits.
        # Fetch only (it never touches the working tree), keep the off-box backup
        # current by pushing when we are ahead, and leave the pull for the next
        # clean tick (the auto-commit Stop hook lands the tree). Origin is a
        # backup, not a capture path, so a deferred pull costs nothing.
        & git -C $RepoRoot fetch --quiet origin main 2>&1 | Out-Null
        if ($LASTEXITCODE -ne 0) {
            Write-Dedup 'git-sync' "ERROR git-fetch - could not reach origin (tree dirty, pull deferred)"
        } else {
            $behind = (& git -C $RepoRoot rev-list --count main..origin/main 2>$null)
            if ($behind -and ([int]$behind) -gt 0) {
                Write-Dedup 'git-sync' "SKIP git-pull - uncommitted edits in the tree and origin/main is $behind commit(s) ahead; pulling on the next clean tick, never with autostash"
            } else {
                Clear-Dedup 'git-sync'
                Invoke-SyncPush
            }
        }
    } else {
        $before      = (& git -C $RepoRoot rev-parse HEAD 2>$null)
''')

# 4. Both pulls (first try + post-stuck-rebase retry) stop autostashing. Explicit
#    --no-autostash also overrides any rebase.autoStash config a future setup adds.
once("pull --rebase --autostash origin main", "pull --rebase --no-autostash origin main", count=2)

# 5. The clean path's inline push block becomes the shared helper.
once(r'''            $ahead = (& git -C $RepoRoot rev-list --count origin/main..main 2>$null)
            if ($ahead -and ([int]$ahead) -gt 0) {
                $pushOut = (& git -C $RepoRoot push origin main 2>&1)
                if ($LASTEXITCODE -ne 0) {
                    $msg = ($pushOut -join ' ') -replace '\s+', ' '
                    if ($msg.Length -gt 300) { $msg = $msg.Substring(0, 300) + '...' }
                    Write-Dedup 'git-push' "ERROR git-push - $msg"
                } else {
                    Clear-Dedup 'git-push'
                    Write-WatchdogLog "SYNC push - $ahead local commit(s) sent to origin"
                }
            } else {
                # Nothing to push is also "not failing". Without this, a past push
                # error stays pending in the state file until the next commit
                # happens to land, and then reports a stale repeat count.
                Clear-Dedup 'git-push'
            }
''', r'''            Invoke-SyncPush
''')

assert "--autostash origin" not in text.replace("--no-autostash origin", "")
out = BOM + text.encode("utf-8")
assert out.count(bytes([13])) == 0
open(OUT, "wb").write(out)
open(os.path.join(HERE, "SOURCE_SHA256"), "w", encoding="ascii", newline="").write(src_sha + "  bin/jarvis-watchdog.ps1\n")
print("source sha256", src_sha)
print("patched sha256", hashlib.sha256(out).hexdigest())
print("wrote", OUT)
