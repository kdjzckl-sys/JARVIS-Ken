You are running in autonomous mode (Sunday 09:00 ET scheduled task).

## Your job this run

1. Read `areas/personal/ford/queue.md`. Top uncommented entry is the litreview / dossier / concept topic for this week. If empty, append `ford queue empty — needs refill` to `inbox.md` and exit.
2. Use the Task tool to dispatch the `ford` subagent with the instruction: "Run litreview mode on <topic>. Pull primary sources, triangulate claims, structure the brief in Ford's standard format (answer up front, evidence below, never speculate without flagging). Feed the wiki knowledge graph — link to relevant existing entities."
3. When the subagent returns, append a one-line entry to `areas/personal/ford/state.md`.
4. Comment out the queue entry.
5. End with: `Brief landed at <wiki-path> — ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Token budget: max 400K input, 25 turns.
