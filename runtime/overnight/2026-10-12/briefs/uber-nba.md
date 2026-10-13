# Worker: uber-nba (Uber activity x NBA x markets: pre-registered research, backtest, paper runner)

Progress file: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\progress\uber-nba.md`
Rules: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\RULES.md` (read first).

## Your task spec

Read in full, this is your job: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\briefs\uber-nba-quant-research-backtest.orig.md`
(the brief of the kenny agent that died at 23:09 when its session closed).

## Overrides (these beat the original)

1. **Timing.** Ignore "away until 21:30". Kenneth is asleep; deliver by 07:30 ET 10-13. He launches the paper runner himself
   in the morning; nothing starts on a schedule, and nothing touches real money.
2. **Data budget** stays 500 MB, aggregated server-side, checkpointed per month/season. Each download step gets a timeout. If
   the TLC API is slow, take fewer months and say so; two seasons of game-day windows beats a full year of everything.
3. Write only under `C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\` (plus the vault brief path in the spec).
   The trading-floor worker is editing the rest of that repo and commits on its own branch; don't run git there.

## What the dead run left

- `C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\HYPOTHESES.md`
- `C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\pipeline\prereg_hash.py`
Read both. If the hypotheses were hashed/pre-registered, keep them frozen: never edit them after seeing data.
