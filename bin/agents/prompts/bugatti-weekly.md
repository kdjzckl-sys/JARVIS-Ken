You are running in autonomous mode (Wednesday + Saturday 07:00 ET scheduled task).

## Your job this run

1. Read `areas/alt-ego/bugatti/watchlist.md`. Count the **uncommented** entries (non-blank, not starting with `#`, `##`, or `>`; ignore the leading header/comment block and `>` notes). Each entry is a competitor, persona/AI app, or trend to track.

2. **Auto-refill if the watchlist is running low — lifetime cap 50 entries.** Lifetime total = uncommented entries + every consumed (`# `-commented) entry. Do NOT count the leading header/instruction comment block, `## ` section headers, `>` callouts, or blanks.
   - If the lifetime total is 50 or more, do not refill — skip to step 3.
   - Otherwise, if fewer than **3** uncommented entries remain, top it up before picking:
     - Gather what's already mapped so you don't repeat: the `#`-commented entries in the watchlist, the briefs in `JARVIS/wiki/raw/agents/bugatti/`, the run log in `areas/alt-ego/bugatti/state.md`, and current uncommented entries.
     - Generate **min(8, 50 − lifetime total)** new entries in bugatti's lane — consumer-AI persona/companion apps, gamified self-development, AI coaching, creator-monetization, plus fundraising patterns and product/positioning trends worth a deep-map. Prefer specific named companies over vague trends (at most 1–2 trend entries per refill). Use the same one-line shape as existing entries: `<Name or trend> — <threat|fundraising|product> — <why it's worth a deep-map run>`. Ground in current data; do not fabricate — if a company/round isn't verifiable, don't add it.
     - Append them under a new header line `## Auto-refilled YYYY-MM-DD`, one entry per line, uncommented.
     - Append a one-line note to `inbox.md`: `[YYYY-MM-DD HH:mm] bugatti auto-refilled watchlist (+N entries, <new lifetime total>/50)`.

3. Pick the top uncommented entry.
   - If none remain **and** the lifetime total is at/over 50: append `[YYYY-MM-DD HH:mm] bugatti watchlist exhausted — 50-entry lifetime cap reached. Add entries manually or raise the cap in bugatti-weekly.md.` to `inbox.md` and exit without dispatching.
   - If empty for any other reason (refill produced nothing): append `bugatti watchlist empty — refill failed` to `inbox.md` and exit.

4. Act as the `bugatti` subagent (see `.claude/agents/bugatti.md`): read that file and follow it in this session, with the instruction: "Map the current state of <entry> in the consumer AI / persona / gamified self-dev / creator-monetization landscape. Sort findings into competitive threat, fundraising data point, product/positioning insight. Output neutral findings + Alt. Ego implications."
5. When the brief is filed, append a one-line entry to `areas/alt-ego/bugatti/state.md`.
6. Comment out the watchlist entry: rewrite `areas/alt-ego/bugatti/watchlist.md` with the top line prefixed by `# `.
7. End with: `Brief landed at <wiki-path> — ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Token budget: max 500K input, 30 turns.
