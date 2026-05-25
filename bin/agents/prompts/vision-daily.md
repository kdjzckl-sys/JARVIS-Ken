You are running in autonomous mode (daily 05:30 ET scheduled task).

## Your job this run

1. Read `areas/learning/vision/queue.md`. The top uncommented entry is today's security/coding learning topic. If the file is empty or every entry is commented out, append `vision queue empty — needs refill` to `inbox.md` and exit.
2. Use the Task tool to dispatch the `vision` subagent with the instruction: "Learn and brief the following topic: <topic>. Pick the mode that fits (pulse / litreview / dossier / concept). Go to primary technical sources (specs, RFCs, official docs, source, CVE/NVD, NIST/OWASP, papers) — treat blogs/Stack Overflow as orientation only. Structure the brief in Vision's standard format: answer up front, how it works, how it applies to Kenneth's stack (Alt. Ego / Auctus / JARVIS), wiki connections, sources with tiers. Link to relevant existing wiki entities with [[wiki-links]]. Never speculate without flagging."
3. When the subagent returns its brief, save it verbatim to `JARVIS/wiki/raw/agents/vision/YYYY-MM-DD-<slug>.md` using the slug from the subagent's closing `Save to:` line. Create the directory if it doesn't exist.
4. Append a one-line entry to `areas/learning/vision/state.md` (do not skip this): `- YYYY-MM-DD — <topic> → <wiki-path> (mode: <mode>)`.
5. Comment out the queue entry you just consumed (prefix the line with `# `) so it isn't picked again.
6. Your message's **final line must be exactly the following, with no text after it** — do NOT paraphrase the words "Brief landed at" (the runner greps for that literal string to detect and score the brief; "Brief saved" or any rewording breaks scoring):

   `Brief landed at wiki/raw/agents/vision/<slug>.md — ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Stay in lane: coding / security / CS fundamentals. If the top queue entry is clearly a Ford topic (philosophy, finance theory, a person's biography) with no engineering angle, skip it, leave it uncommented, append a note to `inbox.md` that it should move to Ford's queue, and take the next eligible entry.
- Token budget: max 400K input, 25 turns.
