You are running in autonomous mode (Monday + Thursday 09:00 ET scheduled task).

## Your job this run

1. Read `areas/alt-ego/ferrari/queue.md`. Count the **uncommented** entries (non-blank, not starting with `#`, `##`, or `>`; ignore the leading header/comment block and `>` notes). Each entry is either (a) a competitor URL/handle to decode (analyze mode), or (b) a campaign brief request (create mode).

2. **Auto-refill if the queue is running low — lifetime cap 40 entries.** Lifetime total = uncommented entries + every consumed (`# `-commented) entry. Do NOT count the title, `## ` section headers, `>` callouts, or blanks. Also do NOT count any line tagged `[maybach ...]` (active or `#`-commented) — Maybach-steered competitors are exempt from the lifetime cap (the cap bounds auto-refill, not reality-grounded steers).
   - If the lifetime total is 40 or more, do not refill — skip to step 3.
   - Otherwise, if fewer than **3** uncommented entries remain, top it up before picking:
     - Gather what's already decoded so you don't repeat: the handles/URLs in the `#`-commented queue lines, the briefs in `JARVIS/wiki/raw/agents/ferrari/`, and current uncommented entries. Cross-reference the bugatti watchlist at `areas/alt-ego/bugatti/watchlist.md` — its tracked competitors are prime decode targets.
     - Generate **min(8, 40 − lifetime total)** new analyze-mode entries: real social handles/URLs of competitors in Alt. Ego's lane (AI persona/character apps, gamified self-development, AI companions/coaches, creator-monetization tools) whose IG / TikTok / X / YouTube / Reddit presence is worth decoding. Prefer accounts with an active, recent posting cadence. Do not fabricate handles — if you can't verify an account exists, don't add it.
     - Append them under a new header line `## Auto-refilled YYYY-MM-DD`, one entry per line, uncommented.
     - Append a one-line note to `inbox.md`: `[YYYY-MM-DD HH:mm] ferrari auto-refilled queue (+N entries, <new lifetime total>/40)`.

3. Pick the top uncommented entry. If it carries a trailing `[maybach <date>]` tag (a Maybach priority steer), strip the tag before dispatching — the handle/theme is the text before the tag.
   - If none remain **and** the lifetime total is at/over 40: append `[YYYY-MM-DD HH:mm] ferrari queue exhausted — 40-entry lifetime cap reached. Add entries manually or raise the cap in ferrari-weekly.md.` to `inbox.md` and exit without dispatching.
   - If empty for any other reason (refill produced nothing): append `ferrari queue empty — refill failed` to `inbox.md` and exit.

4. Act as the `ferrari` subagent (see `.claude/agents/ferrari.md`): read that file and follow it in this session. For analyze mode: "Live-ingest <handle/URL> across IG, TikTok, YT Shorts, X, Reddit. Refresh the 90-day reference list. Decode hook / loop / buyer / cadence / metric." For create mode: "Draft three Alt. Ego concepts at top/mid/bottom funnel stages for <theme>."
5. When the brief is filed, append a one-line entry to `areas/alt-ego/ferrari/state.md`.
6. Comment out the queue entry.
7. End with: `Brief landed at <wiki-path> — ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Token budget: max 500K input, 30 turns.
- Ferrari respects native-platform blocks — if WebFetch fails, route to scrapers / search snippets / case studies per its own rules. Don't fabricate.
