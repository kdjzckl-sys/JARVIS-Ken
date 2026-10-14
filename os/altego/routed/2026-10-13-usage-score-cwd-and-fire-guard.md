# Routed by PRISM -> ANVIL: two quality-neutral spend fixes from /usage (2026-10-13)

Kenneth ran `/usage` in the PRISM seat, then said "continue" on the recommendation: do the quality-neutral cut now, route the guard bug to ANVIL. Both files are kernel-owned (`os/registry.py who` = owned by nobody), outside PRISM's walls, so PRISM did not edit them.

Source numbers: `runtime/agent-usage.log`, 2026-10-07..10-13. Measured spend $74.24/day ($519.71 over 7 days). Scripts that produced them: `C:/Users/lionelke/.claude/jobs/b9eff082/tmp/spend.py` and `spend2.py` (job scratch, may be cleaned; logic is a plain sum of cost_usd by day / base agent / lane).

## 1. Score lane runs from the repo root (do first; no behavior change)

- `bin/agents/_score.ps1` line 87: `Push-Location $RepoRoot`, then `claude -p --output-format json --max-turns 5` with the rubric + brief piped in from `$tempFile`.
- The prompt is self-contained text. It does not need to read repo files, yet every call pays the CLAUDE.md + MCP tool-definition preamble.
- `docs/jarvis-usage-control.md` "per-call preamble floor": $0.299 from the repo root vs $0.131 from a neutral cwd for the same one-word Sonnet reply (about 56% of the floor is recoverable). `app_bridge.py` already does this.
- Score lane = $53 over 7 days ($7.6/day, 10% of all spend). Expected saving is about $3.5/day. Same model, same prompt, same output.
- Ask: push to a neutral cwd (e.g. `%LOCALAPPDATA%/jarvis/score-cwd`) instead of `$RepoRoot`. Confirm nothing in the score prompt references repo paths, and confirm the JSON parse still works. Re-measure a week of `lane=score` rows.
- Same question for `_autoresearch.ps1:122` and `_runner.ps1:585` (both `Push-Location $RepoRoot`). Those agents probably DO need repo files, so check before moving them.

## 2. Per-fire / per-agent caps don't bound a pass (bug)

- `$JarvisAutoresearchConfig`: PerFireBudgetUsd=10, PerAgentDailyBudgetUsd=3, PerAgentMaxIter=5.
- Observed single passes far above them:
  - bmw 2026-10-13T06:23 $24.67 (matches the JARVIS-Autoresearch-Bmw last run at 06:23). bmw's own DailyBudgetUsd is 8.
  - extro 10-04T01:11 $11.25 and 09-30T04:05 $11.09.
  - pirate 10-02T13:57 $10.57.
  - There are 24 runs >= $8 in 14 days.
- Every guard checks spend BEFORE the run (`if ($thisAgentSpend -ge $cap)`; see the hunter comment in registry.ps1 ~L371). So a cap decides how many passes stack, not how big one pass gets. PerFireBudgetUsd=10 evidently did not bind on bmw at all.
- Ask: find out whether PerFireBudgetUsd is enforced anywhere in-run (turn cap, wall clock, or a streaming cost check). If not, decide the in-run limit. This is a gate decision, so stage it; don't ship a guard change without the usual verify.

## Not in this brief (Kenneth asked 2026-10-13: "None for now", so don't touch these)

- bmw backlog hold: deals.json has 1,110 sourced / 244 contacted / 0 won, and bmw spends $12.80/day adding more.
- extro autoresearch 247 -> window ($11.46/day).
- Drop kenny's autoresearch (7 market-hours runs stay).

Nothing here sends anything or changes routing/policy.json.
