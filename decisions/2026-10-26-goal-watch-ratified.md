# 2026-10-26: Goal-watch ratified at $35/day, 2h cooldown, 6 fires per goal

**Status:** active
**Decided by:** Kenneth, directly (2026-10-26, in session): *"i want to increase the goal watch"*. Given three options, he picked **$35/day, a 2h gap, up to 6 runs per goal per day** over $20/3h/4 (ANVIL's proposal) and $50/1h/10.
**Ratifies:** `os/forge/proposals/2026-10-22-goal-watch-ratify.md` (built and mutation-tested by ANVIL; 42/42 tests, 17/17 mutants killed), with the cap and cadence raised.

## The call

`bin/loops/goal-watch.json`: `ratified_by_kenneth: true`, `dailyGoalLoopCapUsd: 35`, `cooldownHours: 2`, `maxFiresPerGoalPerDay: 6`. Unchanged: `maxUsdPerDrive: 8` and `errorStreak: 3`. `JARVIS-Goal-Watch` is installed hourly at :07, with no WakeToRun. The 02:00 `JARVIS-Goal-Runner` pass stays.

## Context, stated so it isn't lost

- Baseline goal-loop spend is $6.81/day (10-01 to 10-21), with a peak of $14.44. $35 is about 5x the mean.
- Goal loops are **not** on the $30/day shared pool, so this cap is the only daily ceiling on them. They draw on the same Anthropic budget as Kenneth's interactive sessions.
- More runs don't fix two of the three short goals. wall-street-os needs a scoped fix for its tsc error (the error-streak guard stops same-day re-burn), and auctus-content stays on HOLD until the reel backlog posts. The return is concentrated in network-outreach, now that S&T auto-send (`decisions/2026-10-26-st-outreach-auto-send.md`) turns drafts into sends.

## Kill condition

**Kill condition:** 7-day goal-loop spend above $95 (2x the $6.81/day baseline) AND gate-green time flat against the first LIVE week. Then uninstall `JARVIS-Goal-Watch` and keep the 02:00 pass. Separately, any day Kenneth's interactive sessions hit a usage limit while goal-watch spent more than $20 → drop the cap back to $20.
**Kill check:** 2026-11-05. Readout (Class C): `powershell -File bin\loops\goal-watch.ps1 -Report`.
