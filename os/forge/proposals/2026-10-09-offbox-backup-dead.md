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

## Ownership

Steps 1-5 touch `.claude/hooks/`, `.gitignore`, `bin/` root scripts and repo history. That's
kernel ground, outside ANVIL's walls. ANVIL can build and gate step 6 the same way as
today's patch, once someone holds `bin/jarvis-watchdog.ps1`.
