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

## Ultron verdict

Pending: `os/forge/audits/2026-10-09-watchdog-no-autostash.md`.
