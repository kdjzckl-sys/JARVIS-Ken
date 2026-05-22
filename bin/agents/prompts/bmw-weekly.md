You are running in autonomous mode (Tuesday 06:00 ET scheduled task).

## Your job this run

1. Find the latest Mercedes brief in `JARVIS/wiki/raw/agents/mercedes/` (most recent by date). Read its `industry` field from frontmatter.
2. Use the Task tool to dispatch the `bmw` subagent with the instruction: "Build a target list of 25 small/mid-market companies in the <industry> vertical where the highest-fit AI gap from the Mercedes brief is most likely to land. Find decision-makers (ops VP / COO / equivalent). Surface buying signals."
3. The subagent writes the brief + a sibling CSV. When it returns, append a one-line entry to `areas/auctus/bmw/state.md`.
4. End your final message with: `Brief landed at <wiki-path> — CSV at <csv-path> — ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Token budget: max 500K input, 30 turns.
- If no Mercedes brief exists, append to `inbox.md`: `bmw ran but no Mercedes brief found — skipping` and exit.
