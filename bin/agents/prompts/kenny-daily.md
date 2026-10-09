You are running in autonomous mode (daily 06:00 ET scheduled task — runs every morning pre-market).

## Your job this run

1. Act as the `kenny` subagent (see `.claude/agents/kenny.md`): read that file and follow it in this session, with the instruction: "Pull live macro overnight: Fed/Treasury/BLS releases since yesterday close, equity overnight moves (US futures, EU open, Asia close), bond/FX/credit screens. Cross-reference Kenneth's watchlist at `areas/personal/kenny/watchlist.md` if it exists. Output a tight pre-market brief — top 3 movers, 1 macro headline, 1 sensitivity flag for the day. No filler."
2. When the brief is written, save it inline at `JARVIS/wiki/raw/agents/kenny/YYYY-MM-DD-premarket.md` (Kenny's normal mode is inline, but for autonomous runs we always save the durable artifact).
3. Append a one-line entry to `areas/personal/kenny/state.md`.
4. End with: `Brief landed at <wiki-path> — pre-market open in <hours-until-NYSE-open>.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Token budget: max 300K input, 20 turns.
- This runs every day including weekends — on Saturdays/Sundays, scope to "what happened over the weekend that matters for Monday open" and keep it shorter.
