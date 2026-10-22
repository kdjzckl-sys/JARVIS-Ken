# Proposal: every active goal works nonstop

**From:** OUTCRY, 2026-10-22. **Kenneth's words:** "i want every single goal thats active to be working nonstop"
**Whose call:** the cadence change is ANVIL's build (`bin/loops/` is forge's). Raising spend above the $30/day shared pool is a spending decision, so it is Kenneth's (`/decide`, or `/board` if it becomes permanent). OUTCRY can't edit `goals/` or `bin/loops/`. This file only proposes.

## What runs today

- One scheduled task, `JARVIS-Goal-Runner`, fires **once a day at 02:00** (`bin/loops/install-goal-runner-cron.ps1`). It walks every `status: active` goal and runs agent-loop on each goal whose gate is short.
- 7 active goals: career-pipeline (hunter, daily), network-outreach (extro, daily), auctus-content-quality (aston, daily), auctus-content (aston, weekly), auctus-pipeline (dyno, weekly), wall-street-os (stark, weekly), ultralearning (ford, weekly). 4 are paused.
- **Cost shape** (`docs/jarvis-usage-control.md`): the ceiling is about $114 a pass, but a goal whose gate is green no-ops at about $0. Most nights only about 3 goals are short. Everything draws on a **$30/day shared pool**, which fails loud as `status=skipped reason=budget`.

## The problem with literal nonstop

1. **The pool binds first.** Firing the runner every hour without raising the $30/day pool means most passes skip on budget. It looks like nonstop and does nothing.
2. **Green goals have nothing to do.** network-outreach is 12/12 and career-pipeline is 12/13. Re-firing a green goal either no-ops or makes the agent invent work, and invented work is where fabrication creeps in.
3. **Some lanes can't go faster.** extro's LinkedIn work is interactive-only, with no headless LinkedIn actions (CLAUDE.md §6, account risk). Extro's errors last week were 14 of 15 max_turns failures, which cost $35.89 for zero output. On the career side the bottleneck is Kenneth's sending, not drafting (OUTCRY memory 10-16).

## Recommendation: event-driven nonstop (C)

| Option | What it does | Cost | Verdict |
|---|---|---|---|
| A. Hourly runner, same pool | 24 passes a day | most skip on budget | looks busy, isn't |
| B. Hourly runner, pool raised to $X | 24 real passes | up to ~24x a pass on short goals | spend decision; only worth it with a measured gate |
| **C. Hourly gate check, fire on short** | a Class C (no-LLM) check every 60 min; a goal fires agent-loop the moment its gate goes red, with a per-goal cooldown (e.g. 3h) | $0 when green; spend only on real work | **recommended.** It's nonstop in effect without paying for no-ops. |

Build (ANVIL):
1. `bin/loops/goal-watch.ps1`: for each active goal, evaluate the gate via `goals-lib.ps1` (no model); if it's short and the last fire was more than the cooldown ago, launch the existing agent-loop for that goal. Respect the agent mutex and the $30 pool.
2. A scheduled task every 60 min, WakeToRun off the battery-sleep path, keeping the 02:00 full pass.
3. Log each fire or skip to the existing usage ledger so `/usage` shows real burn.
4. Kill condition: if 7-day spend rises more than 50% and gate-green time does not move, revert to daily.

For Kenneth: approve C, and optionally name a daily dollar ceiling if he wants B on top of it.
