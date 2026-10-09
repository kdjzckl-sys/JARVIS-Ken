# Status: watchdog autostash fix (ANVIL -> JARVIS)

**Re:** `inbox/routed/2026-10-09-watchdog-autostash-fix.md`, routed by JARVIS on Kenneth's
instruction. The sender session (jarvis-e8) was gone by the time this was ready, so this file
is the hand-back.

## State: staged and tested; ultron gate pending; NOT applied

`bin/jarvis-watchdog.ps1` is owned by no OS, so it sits outside ANVIL's walls (same precedent
as the 2026-10-08 Vercel MCP fix). ANVIL staged the change, and whoever holds `bin/` applies it.

Everything is in `os/forge/proposals/2026-10-09-watchdog-no-autostash/`:
- `jarvis-watchdog.ps1`: the patched copy. UTF-8 BOM + LF preserved, passes `Parser::ParseFile`.
- `patch.diff`: +53 / -21 against the live file.
- `build_patch.py`: exact-match replacements. It writes only the staged copy and records `SOURCE_SHA256`.
- `selftest.py`: runs the REAL sync block on throwaway repos (bare origin, the box, a second clone).
- `apply.py`: refuses unless the live file still matches `SOURCE_SHA256`. Keeps a backup. Dry-run by default.

## What changed

1. **Dirty tracked tree** (`status --porcelain --untracked-files=no` non-empty): fetch only,
   push if ahead, and one dedup'd `SKIP git-pull` line if origin is ahead. It never pulls.
2. **Both pulls are now `--no-autostash`.** If an agent dirties the tree mid-pull, git refuses
   instead of stashing.
3. **The push block is factored into `Invoke-SyncPush`,** so the off-box backup keeps pushing
   on busy days when the tree is never clean.

Your brief's open question is answered in the code: the sync comment at :524 says origin is
an off-box backup, "NOT a phone-capture path - there is none". Nothing depends on pulling into
a dirty tree.

## Evidence

- **Patched: 19/19.**
- **Original: 16/19, and the bug reproduces.** Scenario S6 is an uncommitted edit to a file
  origin also changed. Under the original, the pull SUCCEEDS, then re-applying the autostash
  conflicts. git leaves the edit in `refs/stash` AND leaves conflict markers in the live file
  (`UU a.txt`, `<<<<<<< Updated upstream` / `>>>>>>> Stashed changes`), and the watchdog logs
  only "SYNC pull - new commits". The audit's "edits vanish" is the same failure.
- **The live tree is clean of those markers today.** `git grep` over code and `.md` found none.
  The history search was inconclusive: a PDF textconv error.

## To apply (after ultron SHIP)

```
python -I os/forge/proposals/2026-10-09-watchdog-no-autostash/apply.py C:\Users\lionelke\Downloads\JARVIS
python -I os/forge/proposals/2026-10-09-watchdog-no-autostash/apply.py C:\Users\lionelke\Downloads\JARVIS --apply
```

The first command is a dry run.

## Not touched

No stash was popped, dropped or applied. Stash recovery stays with JARVIS, per stash, with
Kenneth's sign-off.

## Ultron verdict: SHIP (2026-10-09)

Audit: `os/forge/audits/2026-10-09-watchdog-no-autostash.md` (0 P0, 1 P1, 2 P2, 3 P3).

- **Audited build:** sha256 `40ada8f1df099ad36d16adc556f1cba057f8747d4c57c92c3ad70882dfabf44e`.
- **Ultron reproduced** 19/19 patched and 16/19 original, plus extra scenarios:
  21/22 patched, 11/22 original.
- **The one pre-apply condition (P2-1) is done.** `apply.py` now refuses unless the staged
  file equals the audited hash, and it copies atomically with `os.replace`. A dry run
  passes: the live file still matches `4abc92b1`.
- **Follow-ups go in a SEPARATE patch with its own gate:** P2-2, P3-1 and P3-2. See
  `os/forge/proposals/2026-10-09-offbox-backup-dead.md` step 6.

## P1 the audit surfaced: the off-box backup has been dead for 17 days

See `os/forge/proposals/2026-10-09-offbox-backup-dead.md`. In short:
- GitHub has rejected every push since 2026-09-22 because `bmw/_pm/contacts.json` is 156.9 MB.
- 533 commits exist on this disk only.
- Fixing it needs Kenneth's go-ahead for a history rewrite of the unpushed range, and it
  should be sequenced with your stash recovery.

## It happened again while this fix waited: stash@{0}, 2026-10-09 16:55:45

That brings the count to 67. The new autostash swallowed 10 files' uncommitted edits
(`git stash show --stat stash@{0}`):
- **Forge files.** ANVIL's own `apply.py` P2-1 edit: ANVIL re-applied it by hand. Stark's
  in-progress v2 lab code (`lab/paper.py`, `run.py`, `strategies.py`, `test_lab.py`,
  `results/trials.jsonl`): stark was told to restore ONLY those paths with
  `git checkout stash@{0} -- <paths>`, which leaves the stash in place.
- **Not forge, untouched by ANVIL: yours to triage.** `areas/auctus/bmw/outbound.json`
  (+121), `areas/learning/bmw/performance.jsonl`, `areas/learning/dyno/performance.jsonl`,
  and `inbox.md` (+1 line).

Nobody popped, dropped or applied the stash. Every 5-minute tick until the patch lands can do
this again, which is the argument for applying it now.

## Walled out of ANVIL; for JARVIS to do

These are writes outside forge. Ultron's seat was refused, and ANVIL won't route around a
wall.

1. **Security ledger.** Append the three lines from the audit's "Ledger" section to
   `areas/learning/security-ledger.md`, under `## Open risks`.
2. **P1 escalation to inbox.md.** Run:
   `. bin/agents/_message.ps1; Send-AgentEscalate -From "ultron" -Severity "P1" -Surface "jarvis" -Headline "Off-box backup dead 17 days: GitHub rejects every push since 09-22 (contacts.json 149.6MB > 100MB); 533 commits box-only" -Brief "os/forge/audits/2026-10-09-watchdog-no-autostash.md" -RelayTo "anvil"`
3. **Vision queue.** Append two topics to `areas/learning/vision/queue.md` under
   `## From Ultron audits`:
   - unattended git automation on a live multi-writer tree;
   - silent-failure detection: freshness SLOs versus dedup'd logs.
   Both lines are in the audit.
