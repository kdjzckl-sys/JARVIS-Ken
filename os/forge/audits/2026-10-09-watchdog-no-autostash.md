---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-09
scope: Staged change to the off-box git sync in bin/jarvis-watchdog.ps1 (os/forge/proposals/2026-10-09-watchdog-no-autostash/), covering the patched copy, patch.diff, build_patch.py, selftest.py and apply.py. Also the backup path the patch depends on, which was not part of the change.
p0_count: 0
p1_count: 1
p2_count: 2
p3_count: 3
vision_topics: 2
top_finding: Patch is sound, SHIP. Separately, the off-box backup it protects has been dead for 17 days. GitHub has rejected every push since 2026-09-22 10:07 because of a 149.6 MB contacts.json, and 532 commits exist only on this disk. 238+ ERROR lines in watchdog.log, and nothing reads that log.
verdict: SHIP
audited_sha256: 40ada8f1df099ad36d16adc556f1cba057f8747d4c57c92c3ad70882dfabf44e
---

# Watchdog no-autostash patch: pre-apply gate, 2026-10-09

## Verdict: SHIP

Apply this build, sha256 `40ada8f1df099ad36d16adc556f1cba057f8747d4c57c92c3ad70882dfabf44e`, and nothing else. The patch removes a confirmed, live data-loss mechanism. I found no regression in it other than one minor visibility loss (P3-1).

There is one condition before apply (P2-1). apply.py checks the live file's hash but not the staged file's hash, so what gets applied could differ from what was audited. The fix is XS: three lines in apply.py, or a manual `sha256sum` check against the hash above.

Do the follow-ups (P2-2, P3-1, P3-2) as a second patch with its own gate. Folding them in now would change the hash and restart this gate while the bug keeps swallowing edits. One was swallowed today.

The most important thing I found is **not in the patch**: **P1-1, the off-box backup is dead.** The patch keeps pushing correctly, but every one of those pushes is being refused.

## Scope

**In scope**
- `os/forge/proposals/2026-10-09-watchdog-no-autostash/`: all five files plus `SOURCE_SHA256`.
- The live `bin/jarvis-watchdog.ps1`, read only. Its sha256 is `4abc92b1…`, which still matches `SOURCE_SHA256`.
- The real repo's git state, read only. I set `GIT_OPTIONAL_LOCKS=0` and ran one `git ls-remote`.

**Not done.** I did not modify `bin/jarvis-watchdog.ps1` or run `apply.py --apply` (the dry run only). I did not touch, pop or drop any stash in the real repo, and I did not run the real watchdog. All test repos live under the session scratchpad.

**Verification run**

| Check | Result |
|---|---|
| Reproducible build | `build_patch.py` copied to scratch and rerun against the live file gives a byte-identical `40ada8f1…`. |
| Encoding | Both files: UTF-8 BOM, 0 non-ASCII bytes, 0 CR, trailing LF. The file's own "ASCII-only on purpose" rule holds. |
| PS 5.1 parse | `Parser::ParseFile` on 5.1.26100: 0 errors. `Invoke-SyncPush` is defined before the sync block calls it. |
| `selftest.py` | Each file run into its own new dir. Patched **19/19**. Original **16/19** (reproduces S2 x2 and S6). I opened the original S6 tree: `UU a.txt`, full conflict markers, `stash@{0}: autostash`, and the log says only "SYNC pull - new commits". |
| My extra scenarios | `scratchpad/ultron-tools/extra_scenarios.py`. Patched **21/22**. Original **11/22**. The one patched failure (E7) is pre-existing; see P2-2. |
| `apply.py` dry run | "DRY RUN ok: live matches 4abc92b1ad83". |

**The extra scenarios**

| ID | Scenario | Patched result |
|---|---|---|
| E1 | Dirty tree, origin unreachable | `$LASTEXITCODE` after `\| Out-Null` correctly logs `ERROR git-fetch`. No stash. |
| E2 | Dirty tree, diverged | No push attempted, origin untouched, SKIP logged. |
| E3 | Dirty tree, GitHub-style pre-receive rejection | `ERROR git-push` logged, tree intact. |
| E4 | TOCTOU race: the gate is forced to see "clean" via a PS `git` shim, then a real dirty tree hits the pull | `pull --rebase --no-autostash` refuses before fetching. No stash, no markers, HEAD unchanged. The original turns the same race into an orphaned stash plus `UU` markers. |
| E5/E6 | The box's real `core.autocrlf=true` (selftest pins `false`) | Same behaviour. No phantom-dirty starvation. |
| E7 | A foreign autostash lands during a failed pull | See P2-2. |

## Threat model

Nobody attacks this file. The adversaries are the box and the fleet:

1. **Concurrent writers on one working tree.** Dozens of agent sessions, the auto-commit Stop hook, and daemons (Kenny, the reaper) all write tracked files outside sessions.
2. **Silent failure in an unattended job.** It logs into a file nobody reads. This is the fourth instance of this class (07-29 stuck rebase, 09-01 twelve orphaned autostashes, the auto-commit lock outages, and now P1-1).
3. **Gate drift.** The proposals folder is writable by any agent between this audit and apply.

## The questions asked

**PS 5.1 parse and encoding traps.** Clean (see the table above). The new strings contain `;`, `(s)` and `$behind`, and all of them are safe inside double quotes.

**`$LASTEXITCODE` after `| Out-Null`.** Correct. Piping to a cmdlet does not reset the native exit code, and the same pattern already exists at `:431` and `:510`. E1 proves it on a real failing fetch.

**`elseif (& git status ...)` truthiness.**
- Empty output gives `$null`, which is falsy. One line gives a non-empty string and more than one gives an array; both are truthy.
- If `git status` fails, it prints nothing to stdout (stderr goes to `$null`). The tick then falls through to the clean path, where `--no-autostash` makes the pull refuse a dirty tree. **It fails safe.**
- `--untracked-files=no` matches what a rebase actually requires. S5 covers that.
- Submodules: none. Conflicted or mid-merge trees show `UU`, which counts as dirty, so they are now protected.
- `Invoke-SyncPush` inherits the block's `ErrorActionPreference=Continue` through dynamic scope, the same way `Restore-OrphanedAutostash` already does.

**Push while dirty.** A push touches neither the worktree nor the index. The dirty path pushes only when a fresh fetch shows `behind == 0`, so it never attempts a non-fast-forward push (E2).
- If origin moves between the fetch and the push, the push is rejected, logged, and causes no tree effect.
- `remote.origin.fetch` is the default `+refs/heads/*:refs/remotes/origin/*`, so `git fetch origin main` really does refresh `origin/main`. I confirmed the cached ref equals `ls-remote`.

**Fetch racing other writers.** This is not new. The old `pull` fetched on every tick too, so fetch frequency is unchanged.
- A fetch writes `FETCH_HEAD` and `refs/remotes/origin/main`. The auto-commit hook writes `index.lock` and `refs/heads/main`. They don't overlap.
- The new `git status` takes `index.lock` opportunistically, for milliseconds, to write its refresh. That is still far less lock time than the old stash, reset and rebase sequence. P3-2 removes it entirely.

**Starvation.**

*Pull deferral is theoretical today.* Origin has exactly one writer:
- GitHub's `main` has been `13b6a6ef` (made on this box) for 17 days, checked by `ls-remote`.
- All 1,119 commits on `origin/main` since 08-01 carry the box's identity.
- The only workflow has `contents: read`.

That answers the brief's open question: nothing depends on dirty-tick pulls, and there is no phone or capture path. With `behind == 0` the dirty path always pushes, so the backup push is **not** starved by the patch.

*If a second writer ever appears,* daemon writes to tracked files keep the tree dirty overnight until the next session Stop. Pull and push would both wait for a clean tick, possibly 8 hours or more.

**Is the dedup'd SKIP line enough visibility? No, and there's production evidence.** The same log, written the same way, has carried 238+ `ERROR git-push` lines since 09-22, and nobody noticed a 17-day backup outage. Nothing outside the watchdog reads `watchdog.log` or `watchdog-state.json`. A log line is not an alarm. The fix belongs in `loop-health.ps1`, which already raises the "Auto-commit BLOCKED" alarm into the morning brief (see P1-1, fix 4). That one check covers both the current outage and any future deferred pull.

**Anything still able to create a stash or leave conflict markers?**
- The watchdog's own pulls can no longer create a stash: both pull calls use `--no-autostash`, which also overrides any future `rebase.autoStash` config.
- `Clear-StuckRebase` still runs `git stash store` on a stale rebase dir's autostash file. That is a rescue, not a loss, and the watchdog can no longer produce such a file.
- **One residual path to conflict markers exists, and it predates the patch: P2-2.**
- A clean-tree pull that hits real conflicts stops mid-rebase, and `rebase --abort` then hard-resets (S4). That window is milliseconds, and unreachable with one writer.

**Is apply.py safe mid-tick?** Yes, for the running tick: PowerShell parses the whole script before executing, so a tick already in flight keeps the old code. A tick starting during the copy, a window of microseconds, could read a truncated file. That most likely means a parse error and no execution, or a partial run of the daemon checks without the sync. The risk is negligible; P2-1's snippet makes the copy atomic anyway.

## Findings

### P1 (adjacent to the patch, pre-existing): fix today

#### [P1-1] The off-box backup has been dead since 2026-09-22 10:07; 532 commits exist only on this disk

**Where**
- `JARVIS/wiki/raw/agents/bmw/_pm/contacts.json`: 149.6 MB, blob `c1f6955d`. It was committed in `183e622d` (09-22 10:07:44) on top of a 0-byte version on origin, which means the Stop hook captured it mid-download.
- `.claude/hooks/auto-commit.ps1:43`: blind `git add -A`, with no size guard on what gets staged.

**What**
- GitHub's hard limit is 100 MB per file. It rejects every push whose range contains that blob, and the whole unpushed range does.
- `ls-remote` confirms origin `main` = `13b6a6ef`, dated 2026-09-22 10:02.
- `main` is 532 commits ahead: 11,021 objects, about 1,083 MB on disk.
- Also in the range: `bldgs.json` (56.5 MB) and `dos.json` (49.8 MB), which draw warnings only, and a 42.4 MB mp4.
- `contacts.json` holds 469,563 records. Its schema matches public property-registration contact data, so it can be regenerated. I printed key names only, not values.

**Why it matters**
- 17 days of work, including today's recovery of stashed work, sit on one disk with no off-box copy. One disk failure, one bad restore (it has happened before: the repo-restore wipe) or one corrupt `.git` and all of it is gone.
- GitHub checks file size after the push upload, so every rejected attempt re-uploads a pack on the order of 1 GB. The log shows 8 attempts in the 35 minutes before this audit.
- The outage was invisible:
  - Each rejection carries a unique `Trace:` id, which defeats `Write-Dedup`, so it writes a new line every tick.
  - Nothing reads the log.
  - The morning brief has no backup-freshness check.

**Fix.** Steps 1-2 need Kenneth's go-ahead, because step 1 is a history rewrite. Sequence it with JARVIS's stash recovery.

1. Strip the oversized files from the **unpushed range only**. None of these commits is on any remote, so no other clone is affected. Steps:
   - Disable the `JarvisWatchdog` task.
   - Pause agent sessions so the Stop hook is quiet.
   - Wait until the tree is committed clean (filter-branch requires a clean tree).
   - `git branch backup/pre-strip-2026-10-09 main`
   - `git filter-branch --index-filter "git rm -q --cached --ignore-unmatch JARVIS/wiki/raw/agents/bmw/_pm/contacts.json JARVIS/wiki/raw/agents/bmw/_pm/bldgs.json JARVIS/wiki/raw/agents/bmw/_pm/dos.json" -- origin/main..main`
   - `git push origin main`
   - Re-enable the task.

   Dry-run it on a scratch clone first. Stash entries keep their own base commits alive, so stash recovery is unaffected.
2. Add `JARVIS/wiki/raw/agents/bmw/_pm/*.json` to `.gitignore`. It's regenerable source data and does not belong in git.
3. **Root-cause control, XS.** In `auto-commit.ps1`, after `git add -A`, unstage anything over 50 MB and log it. `$RepoRoot` here means the hook's repo-root variable.
   ```powershell
   foreach ($p in @(& git diff --cached --name-only --diff-filter=AM)) {
       $f = Join-Path $RepoRoot $p
       if ((Test-Path -LiteralPath $f) -and (Get-Item -LiteralPath $f).Length -gt 50MB) {
           & git reset -q -- $p
           Add-Content -LiteralPath (Join-Path $RepoRoot 'inbox.md') -Value "- [auto-commit] refused to stage $p (>50 MB; GitHub limit is 100 MB)"
       }
   }
   ```
4. **Visibility, XS, Class C.** In `bin/loops/loop-health.ps1`, next to the `gitLock` block:
   ```powershell
   $env:GIT_OPTIONAL_LOCKS = '0'
   $repo   = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
   $oldest = (& git -C $repo log --reverse --format=%ct origin/main..main 2>$null | Select-Object -First 1)
   $behind = [int](& git -C $repo rev-list --count main..origin/main 2>$null)
   if ($oldest) {
       $ageH = [math]::Round(((Get-Date) - [DateTimeOffset]::FromUnixTimeSeconds([int64]$oldest).LocalDateTime).TotalHours)
       if ($ageH -ge 24) { $backupStall = @{ ageHours = $ageH; ahead = [int](& git -C $repo rev-list --count origin/main..main) } }
   }
   if ($behind -gt 0) { $pullDeferred = $behind }   # only possible with a second writer
   ```
   Then render it as `- **Off-box backup STALLED**: N commits, oldest X h, not on origin.` This is the alarm that would have fired on 09-23.
5. In `Invoke-SyncPush`, normalize the message before dedup (`-replace 'Trace: [0-9a-f]+', 'Trace: <id>'`). Back off pushes after 3 consecutive failures to once an hour, so a stuck push stops re-uploading about 1 GB per tick.

**Effort:** S. Steps 3-5 are XS each; step 1 is the only careful one.

### P2: fix this month (P2-1 before apply)

#### [P2-1] apply.py verifies the live file, not the staged file, so what ships can differ from what was audited

**Where:** `apply.py:19-29`.

**What:** It refuses only if the live file changed. Between this audit and apply, any agent can rewrite the staged `jarvis-watchdog.ps1`, and apply.py will copy whatever is there. That file is a script that runs every 5 minutes, unattended, holding Kenneth's git credentials.

**Fix.** Required before apply, or verify manually that `sha256sum` of the staged file equals `40ada8f1…`. The same edit makes the copy atomic:
```python
AUDITED = "40ada8f1df099ad36d16adc556f1cba057f8747d4c57c92c3ad70882dfabf44e"  # Ultron gate 2026-10-09
data = open(staged, "rb").read()
got = hashlib.sha256(data).hexdigest()
if got != AUDITED:
    print("REFUSED: staged watchdog %s is not the audited build %s - re-gate it" % (got[:12], AUDITED[:12])); sys.exit(4)
# ... existing live-hash check, dry-run branch, then:
shutil.copyfile(live, backup)
tmp = live + ".apply-tmp"
with open(tmp, "wb") as f:
    f.write(data)
os.replace(tmp, live)   # atomic on one volume: a starting tick never reads a half-written script
```
**Effort:** XS.

#### [P2-2] Restore-OrphanedAutostash can pop a foreign autostash onto the wrong base, leave conflict markers, and log "SAFE"

**Where:** `Restore-OrphanedAutostash`, `:484-516` in live; unchanged by the patch.

**What:** Its safety rule assumes the new stash was taken against `$HeadBefore`, the watchdog's own commit. After this patch the watchdog never autostashes, so any autostash it sees is foreign by construction, and the rule's premise no longer holds.

E7 shows it on both files. Steps:
- A foreign `autostash` based on an older commit lands during a failed pull.
- The tree is clean and HEAD is unchanged, so the function pops it.
- The result is `UU a.txt` with full markers.
- The log says "would not re-apply - it is SAFE in refs/stash", which is false: the markers are in the live tree.

Reaching this takes another process's failed `--autostash` in a window of a few seconds. No automation in the repo produces one; only the tests do. Probability is low, but the result is exactly the class this patch exists to close.

**Fix.** Follow-up patch. A stash re-applies conflict-free only onto its own base, so prove it:
```powershell
    $base = ("" + (& git -C $RepoRoot rev-parse "$top^1" 2>$null)).Trim()
    if ($base -ne $head) {
        Write-WatchdogLog "ERROR autostash $short was taken on a different commit - not popping. Recover by hand: git stash list"
        return
    }
```
Put it after the existing HEAD-moved check. Add E7 to `selftest.py`.

**Effort:** XS.

### P3: backlog (next watchdog patch)

#### [P3-1] The stash-backlog WARN now runs only on clean ticks

**Where:** Patched `:634-643`, inside the final `else`.

**What:** With the tree dirty on most ticks, the "WARN N stash entry(ies)" line stops updating, including while JARVIS drains the 66 stashes.

**Fix:** Hoist that block below the `if/elseif/else`, still inside `try`. `git stash list` reads refs only, so it's safe in every branch.

**Effort:** XS.

#### [P3-2] Harden the unattended git environment

**Where:** The top of the sync block.

**What:**
- `git status` opportunistically takes `index.lock` to write its refresh, which can collide with the Stop hook's `git add`.
- A credential prompt can hang a tick while it holds `Global\JarvisWatchdog`, and that stalls the daemon self-heal too.

Both predate the patch.

**Fix:**
```powershell
$env:GIT_OPTIONAL_LOCKS = '0'
$env:GIT_TERMINAL_PROMPT = '0'
$env:GCM_INTERACTIVE = 'never'
```
The process is per-tick, so this needs no restore.

**Effort:** XS.

#### [P3-3] The selftest's S6 assertion passes on the buggy code

**Where:** `selftest.py:159`.

**What:** "edit intact" is a substring check, and `MINE-UNCOMMITTED` survives *inside* conflict markers, so it passes on the original. The test catches the bug only through the stash count.

**Fix:**
- Assert there are no `<<<<<<<` markers and that porcelain is not `UU`.
- Add E4 (the TOCTOU shim) and E7 from `scratchpad/ultron-tools/extra_scenarios.py`; copy them into the proposal, because the scratchpad is session-scoped.
- Add an `autocrlf=true` variant, since that is the box's real config.

**Effort:** XS.

## Not changed by the patch (pre-existing, noted)

- **"SYNC pull - new commits brought down from origin" lies.** It has been logged 8 times since 09-22 while origin never moved. HEAD moved because a concurrent auto-commit landed mid-pull. Compare `origin/main` before and after, not HEAD.
- **A clean-tree failed pull runs `rebase --abort`, which is a hard reset.** That would abort a human's legitimately paused rebase, for example an `edit` stop. A conflicted rebase is dirty, so the patch now protects that case. Gating on rebase-dir age would close the rest.

## Not checked

- I did not measure the real push pack size on the wire. 1,083 MB on disk is an upper-bound proxy, and delta compression may shrink it.
- I can't see GitHub-side state: LFS quota, branch protection, rulesets.
- I did not verify that `git filter-repo` is installed. The fix uses `filter-branch` to avoid the dependency.
- I did not check what is signed into the machine-wide `gh` and git credentials. That's a standing note: no per-agent isolation exists for them.
- I did not run the existing `bin/tests/watchdog-autostash.tests.ps1`. It's hard-wired to the live path and `%TEMP%`, and it covers only `Get-StashTop` and `Restore-OrphanedAutostash`. The diff leaves both byte-identical.

## For Vision (knowledge-gap topics)

- Unattended git automation on a live shared working tree: which git operations mutate the worktree, index or refs, and which are safe to run concurrently. Why `--autostash`, `rebase --abort` (a hard reset) and `stash pop` are hazards in a daemon, and what a read-only, fetch-and-push-only sync looks like. [ultron jarvis 2026-10-09 P1]
- Silent-failure detection for unattended jobs: freshness and heartbeat SLOs ("last successful push < 24 h") versus error logs. Why dedup'd log lines are not alerting, and how error ids like GitHub's per-attempt `Trace:` defeat dedup. [ultron jarvis 2026-10-09 P1]

## Next pass

Gate the follow-up watchdog patch (P2-2, P3-1, P3-2) and the `auto-commit.ps1` size guard together; both are XS. After the P1-1 strip-and-push, re-run `ls-remote` and confirm the loop-health stall line clears.
