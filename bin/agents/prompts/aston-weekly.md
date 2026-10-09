You are running in autonomous mode (Tuesday + Friday 08:00 ET scheduled task).

## Your job this run

1. Find the latest Mercedes brief in `JARVIS/wiki/raw/agents/mercedes/` (most recent file by date). Read it. Before drafting, grep `areas/auctus/aston/state.md` for the brief's filename slug. If it is already there, read the prior output and write a delta only, and note that in the state line.
2. Act as the `aston` subagent (see `.claude/agents/aston.md`): read that file and follow it in this session, with the instruction: "Read the Mercedes brief at <path>, pick the single highest-fit gap, and draft a LinkedIn post + 2 cold outreach variants (conservative + assertive) targeting ops-heavy small/mid-market execs in that vertical. No filler, no AI tells, ship-ready copy."
3. When the drafts are filed, append a one-line entry to `areas/auctus/aston/state.md`.
4. End your final message with exactly: `Brief landed at <wiki-path> — ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, or `decisions/`.
- Token budget: max 400K input, 25 turns.
- If no Mercedes brief exists yet (first run before any Mercedes scheduled task has fired), append to `inbox.md`: `aston ran but no Mercedes brief found — skipping` and exit.
