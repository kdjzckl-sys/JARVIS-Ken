# Content pipes, 2026-10-09: edits ANVIL staged because the files are outside its walls

Companion to the fixes ANVIL applied today (items 1, 2, 7, 8, 9 of JARVIS's routed list). Each entry below is a file ANVIL cannot write. JARVIS or Kenneth applies them. None is needed for the applied fixes to work.

## A. Pin the rubric judge in the auctus-content-quality gate (goals/, kernel)

`goals/auctus-content-quality.md` runs `bin/loops/gates/eval-gate.ps1 ... -Model sonnet` in its `gate:` line. That's a bare alias, and the routing law says to pin full ids: "an alias that shifts under a Class A workload is a silent re-route". It is also a judge, and judge work routes to Opus. Proposed change to the gate line:

```
-Model sonnet   ->   -Model claude-opus-5
```

Cost note: today's ledger shows ~30 judge calls at ~$0.26 on the Sonnet alias. On Opus, expect roughly 1.7x per call. The loop's own model is now Opus 4 iters / $5 (item 2), so the judge is the remaining Sonnet piece. Kenneth's call whether the gate judge follows the loop. No routing/policy.json workload covers the gate judge today. If the council wants one, it's a new `judge:aston-content` entry.

## B. `/posted` should pass a keyword through (.claude/commands/posted.md)

`log-post.ps1` now takes `-Keyword` and reads the `(//word)` reel form (item 7). Add one line under "Run", next to JARVIS's `--platform`/`--via` passthrough:

> Pass `--keyword` through as `-Keyword <word>`, only when given. Use it when the copy coins its CTA keyword in a form the extractor doesn't read.

Usage line: `# /posted [brand] [--id <id>] [--draft <path>] [--platform <p>] [--via <source>-ep<N>] [--keyword <word>]`

## C. Optional: let the auto-commit hook heal its own lock (.claude/hooks/auto-commit.ps1)

The watchdog now clears a provably stale `.git/index.lock` every 5 min via `bin/agents/git-lock-heal.ps1` (item 9). That bounds the outage at ~15 min, where it used to run 11 h to 4 days. If you want zero wait, add this after `Set-Location $repo` in the hook. It is local-only and never pushes. The healer touches nothing unless the lock is 0 bytes, older than 10 min, and no git.exe is running:

```powershell
    $healer = Join-Path $repo 'bin\agents\git-lock-heal.ps1'
    if ((Test-Path (Join-Path $repo '.git\index.lock')) -and (Test-Path $healer)) {
        & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $healer -RepoRoot $repo | Out-Null
    }
```

Restore the BOM and parse-check the hook after editing (memory `project_ps1_traps.md`).

## D. Optional: teach os/gates.py the HOLD verdict (os/gates.py, unowned instrument)

`content-drop.ps1` now prints `content-drop[<brand>]: HOLD - backlog N ... [HOLD]` and exits 0 when the posting-ready backlog is over the cap. Since 2026-09-17, `agent-loop.ps1` writes `gate.jsonl` with the exit code, and gates.py reads that first, so new runs are already classified. The prose dialect `RE_CONTENT_DROP` only matters for pre-09-17 logs. If you want the HOLD verdict readable in the prose fallback too, widen `\[(OK|SHORT)\]` to `\[(OK|SHORT|HOLD)\]` and map HOLD to `result: "hold"`, not `pass`.
