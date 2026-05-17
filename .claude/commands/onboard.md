---
description: One-shot orientation pass over the JARVIS repo. Reads CLAUDE.md, compass, memory, area states; reports back.
---

# /onboard

Run this when Kenneth's been away from JARVIS for >1 week, after a major refactor, or before starting a session that touches multiple areas. The point: rebuild the situational picture fast, without a wall of recall.

## Read

1. `CLAUDE.md` — standing brief + operating rules.
2. `compass.md` — current bet, non-negotiables, refresh date.
3. `memory.md` — long-term context.
4. `inbox.md` — count unrouted items.
5. `journal/daily/` — last 3 daily notes that exist.
6. `journal/weekly/` — most recent weekly review.
7. For each area in `areas/*/state.md` (skip empty files): one-line read.
8. `decisions/` — last 5 decisions by mtime.

## Report

```markdown
## Where we stand
- Compass bet: <one line, or "unset">
- Active areas (most recent first): <list>
- Inbox: <n> unrouted
- Last weekly: <YYYY-Www, one-line takeaway>
- Last decisions: <3, one-line each>

## Watch items
- <drift or open thread that needs attention>
- <…>

## Suggested next action
<one line — either /morning, /weekly, or a specific area's /resume>
```

## Rules

- **Don't fabricate.** Empty area state = leave it blank. Don't paper over with guesses.
- **Don't update anything.** This is read-only. If something needs updating, surface it; don't write.
- **Skip subagent dispatches.** This is local. No `/dispatch` here.
- Keep the report under 30 lines. Kenneth wants picture, not transcript.
