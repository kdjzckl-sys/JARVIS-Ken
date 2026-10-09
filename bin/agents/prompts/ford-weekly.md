You are running in autonomous mode (Sunday 09:00 ET scheduled task).

## Your job this run

1. Read `areas/personal/ford/queue.md`. Count the **uncommented** topic lines (non-blank, not starting with `#`, `##`, or `>`; ignore the leading header/comment block and `>` notes). The top uncommented entry is this week's litreview / dossier / concept topic.

2. **Auto-refill if the queue is running low — lifetime cap 50 topics.** Lifetime total = uncommented topic lines + every consumed (`# `-commented) topic. Do NOT count the title, `## ` section headers, `>` callouts, or blanks.
   - If the lifetime total is 50 or more, do not refill — skip to step 3.
   - Otherwise, if fewer than **3** uncommented topics remain, top it up before picking:
     - Gather what's already covered so you don't repeat: the filenames in `JARVIS/wiki/raw/agents/ford/`, the `#`-commented `[done]` lines in the queue, and current uncommented entries.
     - Generate **min(10, 50 − lifetime total)** new topics strictly in Kenneth's learning lanes: **philosophy, psychology, finance/markets, the connections between them, decision-making frameworks, and people / books / papers worth knowing** (per his compass: deeply educated in philosophy, psychology, finance, and how they connect). Favor (a) natural follow-ups to topics already covered, (b) gaps in the current set, and (c) foundational thinkers/works he'll want as scaffolding. Do not repeat anything already covered or queued.
     - Append them under a new header line `## Auto-refilled YYYY-MM-DD`, one topic per line, uncommented.
     - Append a one-line note to `inbox.md`: `[YYYY-MM-DD HH:mm] ford auto-refilled queue (+N topics, <new lifetime total>/50)`.

3. Pick the top uncommented entry — that's this week's topic.
   - If none remain **and** the lifetime total is at/over 50: append `[YYYY-MM-DD HH:mm] ford queue exhausted — 50-topic lifetime cap reached. Add topics manually or raise the cap in ford-weekly.md.` to `inbox.md` and exit without dispatching.
   - If empty for any other reason (refill produced nothing): append `ford queue empty — refill failed` to `inbox.md` and exit.

4. Act as the `ford` subagent (see `.claude/agents/ford.md`): read that file and follow it in this session, with the instruction: "Run litreview mode on <topic>. Pull primary sources, triangulate claims, structure the brief in Ford's standard format (answer up front, evidence below, never speculate without flagging). Feed the wiki knowledge graph — link to relevant existing entities."
5. When the brief is filed, append a one-line entry to `areas/personal/ford/state.md`.
6. Comment out the queue entry.
7. End with: `Brief landed at <wiki-path> — ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Token budget: max 400K input, 25 turns.
