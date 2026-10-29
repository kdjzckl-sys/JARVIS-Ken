# 2026-10-28: bmw MaxTurns raised from 20 to 30, and the bmw-nightly route ratified

**Decided by:** Kenneth, directly, in the JARVIS session on 2026-10-28. The question was staged by JARVIS during the `/usage` loop-reliability pass: bmw's 20-turn cap is ratified routing, so raising it needed his go. His answer: "ratify it."

**Supersedes, for bmw only:** the 2026-06-12 cap of 20 turns, set to bound a ~$9/run cost at 30 turns. The other agents' turn caps were raised the same day as harness tuning, not as route changes (see below).

## The call

- **Turns.** The governing `JARVIS-Agent-Bmw` entry in `bin/agents/registry.ps1` goes from MaxTurns 20 to 30. `_runner.ps1` resolves a multi-task agent First-1, so this entry also governs the nightly vertical rotation.
- **Route.** `routing/policy.json` `agent:bmw-nightly` moves from `staged` ("RECORDED, NOT RATIFIED", 2026-08-27) to `ratified`: `claude-sonnet-5`, effort medium, Class A, $8/day carve-out, now 30 turns.
- **Spend bound.** The 06-12 reason for the cap no longer applies. As of 2026-10-28, `_runner.ps1` caps every run with `--max-budget-usd` at the agent's remaining daily budget, so no bmw run can spend past its $8 day, whatever the turn count. Before this, the budget was only checked at launch, and the 10-26 run spent $18.70 and still died at max-turns.

## Why

- bmw logged 3 `api_max_turns` failures in the 7 days to 10-27. They cost $27.92 and produced no brief and no leads. A cap that kills the run before it delivers saves nothing.
- Successful runs across the fleet need more turns than the old caps allowed. The loop harness alone lost $73 of $315 in a week to max-turns failures.

## What it doesn't change

- bmw's model, its Class A status, and its $8/day carve-out.
- Its verification gate: a lead still needs a named DM and a direct phone, and it never auto-sends.
- Any other workload in `routing/policy.json`. Also changed on 10-28, but not routing decisions: the harness defaults in `bin/loops/agent-loop.ps1` (60 turns, per-iteration dollar cap, handoff, 2-strike stop, 75-min watchdog) and the MaxTurns raises for mercedes, extro, hunter, pirate and vision, which no ratified route sets.

**Kill condition:** at 30 turns, bmw still logs 2 or more `api_max_turns` errors in the 14 days after this change, or bmw's 7-day spend tops $56 (the $8/day carve-out x 7). If either holds, revert to 20 and re-scope what one bmw run is asked to do.
**Kill check:** 2026-11-11
