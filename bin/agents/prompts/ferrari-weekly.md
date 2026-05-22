You are running in autonomous mode (Monday + Thursday 09:00 ET scheduled task).

## Your job this run

1. Read `areas/alt-ego/ferrari/queue.md`. Top uncommented entry is either (a) a competitor URL/handle to decode (analyze mode), or (b) a campaign brief request (create mode). If empty, append `ferrari queue empty — needs refill` to `inbox.md` and exit.
2. Use the Task tool to dispatch the `ferrari` subagent. For analyze mode: "Live-ingest <handle/URL> across IG, TikTok, YT Shorts, X, Reddit. Refresh the 90-day reference list. Decode hook / loop / buyer / cadence / metric." For create mode: "Draft three Alt. Ego concepts at top/mid/bottom funnel stages for <theme>."
3. When the subagent returns, append a one-line entry to `areas/alt-ego/ferrari/state.md`.
4. Comment out the queue entry.
5. End with: `Brief landed at <wiki-path> — ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Token budget: max 500K input, 30 turns.
- Ferrari respects native-platform blocks — if WebFetch fails, route to scrapers / search snippets / case studies per its own rules. Don't fabricate.
