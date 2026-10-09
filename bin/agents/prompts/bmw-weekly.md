You are running in autonomous mode (Tuesday 06:00 ET scheduled task).

## Your job this run

1. Find the Mercedes brief to target in `JARVIS/wiki/raw/agents/mercedes/`. Pick by mode, not date alone: take the newest brief that has a `## Auctus-fit callout` section. Briefs with `mode: consultant` have no gap to target. If a newer consultant brief covers the same vertical, read it for signals only and name both briefs in your brief. If no brief has a callout, append that to `inbox.md` and exit. Read the chosen brief's `industry` field from frontmatter.
2. Act as the `bmw` subagent (see `.claude/agents/bmw.md`): read that file and follow it in this session, with the instruction: "Build a target list of 25 small/mid-market companies in the <industry> vertical where the highest-fit AI gap from the Mercedes brief is most likely to land. Find decision-makers (ops VP / COO / equivalent). Surface buying signals."
3. Write the brief + a sibling CSV, with `prompt_template: bmw-weekly.md` in the brief's frontmatter (autoresearch reads it to retry the right template). When both are on disk, append a one-line entry to `areas/auctus/bmw/state.md`.
4. End your final message with: `Brief landed at <wiki-path> — CSV at <csv-path> — ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Token budget: max 500K input, 30 turns.
- If no Mercedes brief exists, append to `inbox.md`: `bmw ran but no Mercedes brief found — skipping` and exit.
