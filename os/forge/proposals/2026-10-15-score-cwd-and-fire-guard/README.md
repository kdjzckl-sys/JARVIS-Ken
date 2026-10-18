# Score lane cwd + autoresearch in-run guard (2026-10-15, ANVIL)

Source: PRISM brief `os/altego/routed/2026-10-13-usage-score-cwd-and-fire-guard.md` (Kenneth: "continue" on /usage).
Ownership: `bin/agents` + `bin/lib` are in forge's manifest (`registry.py who` says "owned by nobody", the known quirk). Nothing here touches routing/policy.json, compass, decisions or another OS.

## 1. APPLIED: the scorer runs from a neutral cwd

What changed (backups in `os/forge/backups/2026-10-15-score-cwd/`):
- `bin/lib/neutral-cwd.ps1` (new, ASCII). `Get-NeutralCwd` returns `%LOCALAPPDATA%\jarvis\score-cwd` and creates it. `$JarvisNeutralCwdDeny` = Bash, PowerShell, Write, Edit, NotebookEdit.
- `bin/agents/_score.ps1` and `bin/agents/_autoresearch.ps1` (Get-BriefScore): `Push-Location` goes to the neutral dir, not `$RepoRoot`, and falls back to the repo root if the dir can't be made. `--disallowedTools` = the fleet deny list + `$JarvisNeutralCwdDeny`. BOM, CRLF and every non-ASCII byte are preserved (705/273 non-ASCII bytes before and after). Both scripts parse clean on PS 5.1.
- `_runner.ps1:585` is UNCHANGED. It is the agent run itself, and agents read and write the repo.

Why the tool deny is part of the change, not scope creep: from a neutral cwd the project hooks (`escape-guard`, `compass-protect`, `auto-commit`) don't load. The scorer runs `--dangerously-skip-permissions` over agent briefs that carry web-sourced text. A text grader needs no exec or write tools, so it gets none. Read, Grep and Glob stay.

Checks:
- No model pin in any settings file (project, local, user), so the model is the CLI default from both cwds. The A/B showed `claude-opus-5-5` on both. No silent re-route.
- Nothing in any `.claude/scoring/*.md` rubric needs repo access. The prompt is rubric + brief inline.
- No CLAUDE.md or .mcp.json in the neutral dir's parent chain (`C:\Users\lionelke`, `AppData`, `AppData\Local`, `C:\`).

Live A/B, same prompt, same brief (ferrari 2026-10-15-picpet-friend-gate-ugc-farm), ledgered as `agent=anvil-probe lane=probe`:

| cwd | cost | cache_create tokens | model | turns |
|---|---|---|---|---|
| repo root | $0.484 | 58,416 | claude-opus-5-5 | 1 |
| neutral | $0.342 | 39,623 | claude-opus-5-5 | 1 |

That is **29% lower per call ($0.142)**, not the 56% the brief projected. The 56% was measured on a one-word prompt, where the preamble is nearly the whole bill; a scoring prompt carries a full brief, so it is not. Baseline (`measure.py`): 106 calls over 8 days, $7.34/day. Expected saving is **about $2.1/day, not $3.5**.

Re-measure on or after **2026-10-22**: `py -I -B os/forge/proposals/2026-10-15-score-cwd-and-fire-guard/measure.py` (Class C). It splits at 2026-10-15T12:10 and refuses to call it before 30 post-cutover calls.

## Status 2026-10-15 ~13:10 ET: items 2 and 3 APPLIED (Kenneth: "yes")

- Item 2 = option A. The regex is fixed. A retry is capped at the agent's remaining DailyBudgetUsd, or $2 when it has none, and is skipped (logged `status=retry_unaffordable`, ⚠️ inbox line) when its 14-day median run won't fit. The check runs before the hint write, so a skipped retry leaves no stale `retry-hint.txt`.
- Item 3 = option (a), the caps as already configured (PerAgentBudgetUsd $2, PerAgentDailyBudgetUsd $3, PerFireBudgetUsd $10). Nothing was loosened. Each iteration passes the smallest remaining cap as `-MaxBudgetUsd`. The same affordability check also runs BEFORE the initial scoring call (`skip reason=cannot_afford`), so an agent that can't iterate no longer pays to be scored. To choose (b) instead, raise `PerAgentBudgetUsd` in registry.ps1; that is one line.
- New: `bin/lib/spend-guard.ps1` (Get-MedianRunCost, Get-AgentSpendToday, Test-RunAffordable, Get-ScoreRetryBudget).
- Backups of the pre-patch scripts: `os/forge/backups/2026-10-15-spend-guard/`.
- Verified in an isolated tree (fake claude returning pretty-printed JSON, fake runner, fake ledger, LOCALAPPDATA redirected), 5 scenarios, all pass:
  - S1: score 9, affordable: 3 retries at `-MaxBudgetUsd 2`, then the quality warning.
  - S2: score 9, median $2.52: retry skipped, no runner call, no hint left.
  - S3: score 15: kept.
  - S4: autoresearch, median $1.50: 1 iteration at `-MaxBudgetUsd 2`, then `cannot_afford` at $0.50 headroom.
  - S5: median $2.52: skipped before scoring, 0 claude calls.
  The live files are byte-identical (`cmp`) to the tested copies.
- Live decision on the real ledger at apply time: autoresearch iterates bugatti ($1.86) and midas ($0.64) only. kenny ($1.38) iterates on days its daytime spend leaves room under the $3/day cap.
- Known, not fixed: a `_score.ps1` retry still calls the runner with no `-PromptTemplate`, so a multi-template agent retries its FIRST registry template (the autoresearch #1167 bug). bmw is the only multi-template scored agent, and its retry is unaffordable (daily $8 vs median $9.84), so it is moot for now.

## 2. `_score.ps1` throws away about 90% of its scores (APPLIED, option A)

Found while verifying item 1. `_score.ps1` extracts the inner JSON with `$resultText -match '\{.*\}'`. In .NET, `.` doesn't match a newline, so a pretty-printed JSON reply never matches. `runtime/autoresearch.log` 10-10..10-15: **9 of 10 calls `status=score_invalid`**, each paid (~$0.60). `_autoresearch.ps1` uses `'\{[^{}]*"total"[^{}]*\}'`, which spans newlines, and parses fine (47 scored lines 10-13..10-15). My two probes, which used the `_score` regex, also failed to parse, so the bug is reproducible.

Why it isn't shipped: a working parse REVIVES the floor/retry path. Below 12/20, `_score.ps1` re-runs the agent with `-IgnoreBudget`, up to 3 times. That path has been effectively dead since at least 10-10. Fixing the regex is a spend-gate change.

The options for Kenneth:
- **A (recommended): fix the regex AND cap the retry.** Use the autoresearch regex, and pass the retry `-MaxBudgetUsd` = the agent's remaining DailyBudgetUsd (or $2 where it has none) in place of a bare `-IgnoreBudget`.
- **B: drop `_score.ps1` scoring for runs autoresearch already covers.** That saves ~$1.20/day of mostly discarded calls, but autoresearch only rescues briefs under 48 h old.
- **C: fix the regex only.** This revives an uncapped retry. Not recommended.

## 3. Autoresearch caps don't bound an iteration (APPLIED, option a)

Brief's claim, checked:
- **Confirmed for extro.** 2026-09-30 04:05 ($11.09) and 2026-10-04 01:11 ($11.25) were each autoresearch iteration 1. Every guard in the `while` loop (`fire_budget`, `agent_budget`, `daily_budget`, wall clock, weekly group) runs BEFORE the runner call, and the runner goes out with `-IgnoreBudget` and no `-MaxBudgetUsd`. extro has no registry `MaxBudgetUsd`, so the only in-run bound is MaxTurns 20. `fire_budget` fired AFTER the spend both times, and on 10-04 the $11.25 produced `no_new_brief`. bmw 10-09 07:41 is the same shape: $18.52 for delta 0.
- **Wrong for bmw 10-13 06:23 ($24.67).** That autoresearch task SKIPPED bmw (`brief_too_old hours=64.5`, 06:23:37). The $24.67 row (06:23:26) is a direct runner run under bmw's own registry `MaxBudgetUsd = 30.00`. registry.ps1 L74-92 documents that cap as a deliberate blowout preventer (median bmw run $24.84 at the time; $9.84 since 10-01). Its comment names the real lever: bmw has no Model pin and inherits the CLI default (Opus). That is a Routing Council call (CLAUDE.md §8), not a guard bug.
- **Wrong for pirate 10-02 13:57 ($10.57).** It was a daytime runner run; the 12:24 autoresearch fire for that window was extro, and it skipped.

So PerFireBudgetUsd IS enforced, but only between iterations, never inside one. Same with PerAgentBudgetUsd ($2/fire) and PerAgentDailyBudgetUsd ($3). With PerAgentMaxIter 5, a fire's real bound is `MaxTurns x the model's cost per turn`, about $11-25 per agent.

Proposed patch (`_autoresearch.ps1`, right before `& $Runner ...`). Stage-only; apply on Kenneth's yes, isolated runner test first (the 10-09 MEMORY pattern: fake claude.cmd, temp LOCALAPPDATA):

```powershell
# In-run cap. Every guard above is pre-flight, so before this an iteration could
# spend any amount (extro 10-04: $11.25 against a $2 per-agent cap, for no brief).
$headroom = [math]::Min([math]::Min(
    $Cfg.PerAgentBudgetUsd - $agentSpend,
    $Cfg.PerFireBudgetUsd - $fireSpend),
    $Cfg.PerAgentDailyBudgetUsd - $todaySpendNow)
# Don't start a run the cap can't pay for: a capped run that dies mid-way is
# pure waste. Median of the agent's own non-lane runs, last 14 days.
$typical = Get-MedianRunCost -Agent $agentName -UsageLog $usageLog -Days 14
if ($headroom -le 0 -or ($typical -gt 0 -and $typical -gt $headroom)) {
    Write-LoopLog "agent=$agentName stop reason=cannot_afford median=$typical headroom=$headroom" $nightId
    break
}
& $Runner -Agent $agentName -PromptTemplate $c.Template -IgnoreBudget -SkipScoring -MaxBudgetUsd $headroom
```

`Get-MedianRunCost` doesn't exist yet. It is part of the patch: the median `cost_usd` of the agent's own ledger rows with no `lane=` and `status!=skipped`, last N days, same exact-token match as `Read-LatestSpendForAgent`.

What it does to the fleet, per the 10-01..10-15 medians (non-lane runs): kenny ($1.38), midas ($0.64) and bugatti ($1.86) still iterate under the $2 per-agent cap. aston ($2.43), extro ($2.52), vision ($2.54), ferrari ($2.27), mercedes ($2.78), ford ($3.16), hunter ($3.32), pirate ($3.61) and bmw ($9.84) stop iterating. In practice the config already says they can't afford it; it just never bound. Kenneth's real choice is between:
- **(a) enforce the caps as written.** Autoresearch shrinks to the cheap agents. Saves most of the ~$9/day of autoresearch runner spend.
- **(b) raise PerAgentBudgetUsd to what an iteration actually costs** (~$4) and still pass the headroom as a hard in-run stop.

Context for that call, not acted on (Kenneth said "None for now" on autoresearch scope 10-13): since 10-08, autoresearch ran 43 iterations, 4 improved a score, 38 produced no new brief, and it spent $72.89 on runner calls plus ~$49 on its own scoring. That is about $15/day for 4 improvements.

## Also found (other owners)

- **Unpinned models (Routing Council, kernel).** The scorer passes no `--model`, and most registry entries carry no `Model`, so they run on the CLI default, observed today as `claude-opus-5-5`. The hard rule is to pin full ids. Pinning the scorer to a Sonnet id would cut it further, but that is a route change: `/council`.
- **Connectors still reach the scorer.** claude.ai connectors (including M365 `teams_send_*`) load from any cwd. The project `.mcp.json` servers (linkedin, instagram publish) no longer do, which is a net reduction. A full allow-list for the scorer (`--tools` with no MCP) would be the clean fix. ultron should look at it before anyone treats the scorer as sandboxed.
