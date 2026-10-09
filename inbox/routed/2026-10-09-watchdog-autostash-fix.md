# Routed to ANVIL: stop the watchdog's git sync from orphaning autostashes

**Kenneth's words (2026-10-09):** asked JARVIS to audit the stash backlog ("yes do that"), then chose "Route to ANVIL" for:
"Fix the watchdog so it stops stashing your edits".

**What the seat should do:**
Change the off-box git sync in `bin/jarvis-watchdog.ps1` (~:531-590) so it never runs `git pull --rebase --autostash`
against a dirty working tree. Recommended shape: if `git status --porcelain --untracked-files=no` is non-empty, skip the
pull this tick with a dedup'd log line (auto-commit lands the tree at the next Stop; the next tick pulls clean). Keep
`Restore-OrphanedAutostash` as a backstop for anything already in flight. Gate it as a normal forge change.

**What's known:**
- `:556` pulls with `--autostash`; on a failed pull, `Restore-OrphanedAutostash` (:484) pops only when the tree is clean
  and HEAD hasn't moved, which with agents editing all day almost never holds, so it logs ERROR and leaves the stash.
- 66 stashes since 2026-08-02 (65 autostashes). Today (14:16) one swallowed an agent's in-progress prompt edits and
  reverted a skill's frontmatter fix. Full audit: `inbox/routed/2026-10-09-orphaned-autostashes.md`.
- JARVIS is recovering the lost work separately (Kenneth approved). Do NOT drop or pop any stash; that's JARVIS's job
  with Kenneth's per-stash sign-off.

**Unknown:** whether anything else depends on the pull running every tick while the tree is dirty (e.g. phone-side
edits to the vault arriving via origin). Check before shipping.
