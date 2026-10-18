# Proposal: stop extro's wasted daily runs

**From:** OUTCRY, 2026-10-16. The fix lives in `bin/agents/registry.ps1` and `bin/agents/prompts/extro-daily.md`, which are outside career's walls, so ANVIL edits them once Kenneth picks an option.

## Finding (runtime/agent-usage.log, 10-09 to 10-16)
- 15 extro errors this week; 14 are `max_turns` (12 `api_max_turns` on the daily task, 2 `api_error_max_turns` on the network-outreach loop) and 1 is `no_brief`.
- The 14 max_turns runs cost **$35.89** and produced nothing. A run that exhausts its turns files no brief, so the whole spend is lost.
- Cap: `JARVIS-Agent-Extro` has `MaxTurns = 20` (registry.ps1, around line 336); the loop is at 31.
- Context: about 100 SHU drafts from 10-12 are still unsent, and 9 more landed today. The constraint on the north star is sending, not drafting.

## Options (Kenneth picks)
1. **Narrow the daily prompt (recommended).** While the unsent backlog is over 25, extro's daily pass only does follow-ups due, replies to log, and reconciling sent mail. No new sourcing. That fits in 20 turns and stops the waste without raising spend. (It also follows the "volume gates vs backlog" lesson: check the backlog before raising caps.)
2. Raise MaxTurns from 20 to 35, the way dyno went from 20 to 40. Same work, roughly $1-3 more per run, and it keeps feeding a backlog nobody is sending.
3. Pause the daily extro task until the backlog drops under 25. Cheapest, but nothing logs replies in the meantime.

**Kill condition:** if max_turns errors are still at 3 or more a week after the change, revert and re-scope.
**Kill check:** 2026-10-23
