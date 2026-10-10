# P1: the off-box backup has been dead since 2026-09-22 10:07

**Found by:** ultron, while gating the watchdog autostash patch (full detail:
`os/forge/audits/2026-10-09-watchdog-no-autostash.md`, finding P1-1).
**Verified by ANVIL, 2026-10-09.**
**Needs:** Kenneth's go-ahead (history rewrite), plus kernel-side edits outside ANVIL's walls.

## The facts (verified)

- `git ls-remote origin refs/heads/main` returns `13b6a6ef` (2026-09-22 10:02:37), and local
  `main` is `417cd110`, **533 commits ahead**. Seventeen days of work, about 1.08 GB of
  objects per ultron, exist on this one disk only.
- **Blocker:** `JARVIS/wiki/raw/agents/bmw/_pm/contacts.json` is **156,851,307 bytes**, over
  GitHub's 100 MB per-file limit. It was first committed small (mid-download, in `13b6a6ef`,
  which did reach GitHub) and then re-committed at full size by the auto-commit Stop hook's
  blind `git add -A`. Every push since is rejected.
- Neighbours under 100 MB but large: `dos.json` 52 MB and `bldgs.json` 59 MB. These are
  regenerable public-record pulls.
- **Why nobody saw it:** each rejection carries a unique GitHub `Trace:` id, so the watchdog's
  dedup never fires. 238+ `ERROR git-push` lines went into a log nothing reads.
- **Cost while it stays broken:** each tick's push re-uploads a pack of roughly 1 GB (ultron
  counted 8 attempts in 35 minutes).

## Proposed fix (in order)

1. **Freeze writers:** watchdog task disabled, tree committed clean. Sequence this with
   JARVIS's stash recovery. Don't run both at once.
2. **Rewrite ONLY the unpushed range** (`origin/main..main`) to drop `_pm/*.json`. Dry-run
   on a scratch clone first and confirm the push succeeds there. Nothing already on GitHub
   gets rewritten. **Needs Kenneth's explicit go-ahead.**
3. Add `JARVIS/wiki/raw/agents/bmw/_pm/*.json` to `.gitignore`. The data is regenerable.
4. Make the auto-commit hook (`.claude/hooks/auto-commit.ps1:43`) refuse to stage any file
   over 50 MB, and log the files it skips.
5. Add a backup-freshness alarm to `loop-health.ps1`: "origin/main older than 24 h" is a
   finding.
6. Watchdog follow-up patch, gated separately: back off pushes after repeated failures and
   normalize the `Trace:` id before dedup. Fold in ultron's P2-2 (Restore-OrphanedAutostash
   base check), P3-1 (stash WARN on every tick) and P3-2 (non-interactive git env).

## Applied 2026-10-09 on Kenneth's "yes apply everything"

- [x] Watchdog autostash fix (ultron SHIP, audited sha256 `40ada8f1...`, live file verified).
- [x] Step 3: `.gitignore` covers `JARVIS/wiki/raw/agents/bmw/_pm/*.json`.
- [x] Step 5: backup-freshness alarm in `bin/loops/loop-health.ps1`. Patch: `os/forge/proposals/2026-10-09-backup-freshness-alarm/`. First run: "545 commit(s) exist only on this box; the oldest is 416.1h old."
- [ ] Step 2: NOT DONE. The first rewrite (`git filter-branch`, about 25 min for 545 commits) was
      stopped by Claude Code under system memory pressure at roughly 140/545 on 2026-10-09. Nothing
      was rewritten: the scratch clone's main and the live repo are both unchanged. Redo it, when
      Kenneth asks, with a `git fast-export --no-data | (drop the _pm/*.json lines) | git fast-import`
      pipeline (the filter-repo method): minutes, and far less memory. Free disk and RAM first. The live swap is
      `os/forge/proposals/2026-10-09-offbox-backup-repair-swap.sh`, which compares-and-swaps, keeps
      `refs/forge-backup/pre-rewrite-main`, and resets only the index. **The safety classifier blocked
      ANVIL from running it ([Git Destructive]), so Kenneth runs it.** Once main is swapped, the patched
      watchdog pushes on its next tick (a fast-forward from 13b6a6ef).
- [ ] Step 4: the auto-commit hook's 50 MB guard. `.claude/**` is outside ANVIL's walls, so JARVIS or
      Kenneth applies it. Add it right after `& git add -A` in `.claude/hooks/auto-commit.ps1` (:43):

```powershell
    # >50 MB guard (2026-10-09): GitHub rejects any file over 100 MB, and one blocked every
    # push for 17 days. Unstage anything over 50 MB that was just added or modified.
    if (-not $DryRun) {
        foreach ($f in @(& git diff --cached --name-only --diff-filter=AM 2>$null)) {
            $p = Join-Path (Get-Location) $f
            if ((Test-Path -LiteralPath $p) -and ((Get-Item -LiteralPath $p).Length -gt 50MB)) {
                & git reset -q -- "$f" 2>$null | Out-Null
            }
        }
    }
```

Then parser-check it (the PS 5.1 traps in MEMORY apply).

## Ownership

Steps 1-5 touch `.claude/hooks/`, `.gitignore`, `bin/` root scripts and repo history. That's
kernel ground, outside ANVIL's walls. ANVIL can build and gate step 6 the same way as
today's patch, once someone holds `bin/jarvis-watchdog.ps1`.
