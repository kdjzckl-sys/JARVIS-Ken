You are running in autonomous mode (Monday + Thursday 09:00 ET scheduled task).

## Turn budget (read this first)

You have 30 turns. Two runs (2026-10-30, 2026-11-05) died at the cap with NO brief and $5.28 spent, because ~25 turns went to hand-built scrapers and the brief was only written at the end. So:
- Turns 1-4: queue + skeleton brief (steps 1-4 below). Do the queue counting in ONE command; don't re-read lessons or state history beyond the last 5 lines.
- Turns 5-21: gather and fill the brief as each finding lands.
- **At turn 22, stop gathering, whatever is left.** Finish the brief with what you have and mark the rest `NOT REACHED (turn budget)`. Then do steps 7-9.

## Your job this run

1. Read `areas/alt-ego/ferrari/queue.md`. Count the **uncommented** entries (non-blank, not starting with `#`, `##`, or `>`; ignore the leading header/comment block and `>` notes). Each entry is either (a) a competitor URL/handle to decode (analyze mode), or (b) a campaign brief request (create mode).

2. **Auto-refill if the queue is running low - lifetime cap 40 entries.** Lifetime total = uncommented entries + every consumed (`# `-commented) entry. Do NOT count the title, `## ` section headers, `>` callouts, or blanks. Also do NOT count any line tagged `[maybach ...]` (active or `#`-commented) - Maybach-steered competitors are exempt from the lifetime cap (the cap bounds auto-refill, not reality-grounded steers).
   - If the lifetime total is 40 or more, do not refill - skip to step 3.
   - Otherwise, if fewer than **3** uncommented entries remain, top it up before picking:
     - Gather what's already decoded so you don't repeat: the handles/URLs in the `#`-commented queue lines, the briefs in `JARVIS/wiki/raw/agents/ferrari/`, and current uncommented entries. Cross-reference the bugatti watchlist at `areas/alt-ego/bugatti/watchlist.md` - its tracked competitors are prime decode targets.
     - Generate **min(8, 40 - lifetime total)** new analyze-mode entries: real social handles/URLs of competitors in Alt. Ego's lane (AI persona/character apps, gamified self-development, AI companions/coaches, creator-monetization tools) whose IG / TikTok / X / YouTube / Reddit presence is worth decoding. Prefer accounts with an active, recent posting cadence. Do not fabricate handles - if you can't verify an account exists, don't add it.
     - Append them under a new header line `## Auto-refilled YYYY-MM-DD`, one entry per line, uncommented.
     - Append a one-line note to `inbox.md`: `[YYYY-MM-DD HH:mm] ferrari auto-refilled queue (+N entries, <new lifetime total>/40)`.

3. Pick the top uncommented entry. If it carries a trailing `[maybach <date>]` tag (a Maybach priority steer), strip the tag before dispatching - the handle/theme is the text before the tag.
   - If none remain **and** the lifetime total is at/over 40: append `[YYYY-MM-DD HH:mm] ferrari queue exhausted - 40-entry lifetime cap reached. Add entries manually or raise the cap in ferrari-weekly.md.` to `inbox.md` and exit without dispatching.
   - If empty for any other reason (refill produced nothing): append `ferrari queue empty - refill failed` to `inbox.md` and exit.
   - Append a STARTED line to `areas/alt-ego/ferrari/state.md` (date | entry | mode | STARTED | slug). Do NOT comment out the queue entry yet.

4. **Write the brief file NOW, before any research.** Path: `JARVIS/wiki/raw/agents/ferrari/YYYY-MM-DD-<slug>.md` (the format in `.claude/agents/ferrari.md` "Output"). Write it as a skeleton: every section ferrari.md requires, each holding `PENDING`. From here on, every finding is written into this file as it lands (Edit the section), never held for the end. A run that dies after this step still leaves a brief.

5. Act as the `ferrari` subagent (see `.claude/agents/ferrari.md`): read that file and follow it in this session. For analyze mode: "Live-ingest <handle/URL> across IG, TikTok, YT Shorts, X, Reddit. Refresh the 90-day reference list. Decode hook / loop / buyer / cadence / metric." For create mode: "Draft three Alt. Ego concepts at top/mid/bottom funnel stages for <theme>."

6. **Data rules for this scheduled run** (these narrow ferrari.md's workaround list; where they conflict, these win):
   - **One attempt per platform.** If a platform is walled (login wall, 403, empty SSR, refused fetch), write `walled: <platform> (<what you tried>)` into the brief and move on. Never retry a walled platform with a different trick.
   - **Never write a new scraper or helper script** (no `.py`/`.js`/`.mjs` files, no heredoc-to-file). In ferrari.md, "scrapers" means EXISTING third-party analytics sites read through WebFetch/WebSearch, not code you write.
   - Allowed sources: WebSearch / WebFetch (base profile URLs, search snippets, case studies, third-party analytics pages); the tested lab tools in `os/altego/competitor-reels-lab/tools/` (e.g. `tt_probe.py`), run as-is; `yt-dlp` metadata only: `timeout 120 yt-dlp --flat-playlist --playlist-end 30 -J <url>`.
   - For a status-code check, use `curl -s -o NUL -w '%{http_code}' <url>` (single quotes, and no backslash escapes in the format string). The escape guard blocks backslash escapes inside double quotes.

7. When the brief is filed (no `PENDING` left; `NOT REACHED (turn budget)` is fine), append the DONE line to `areas/alt-ego/ferrari/state.md`.
8. Only now, comment out the queue entry.
9. End with: `Brief landed at <wiki-path> - ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Token budget: max 500K input, 30 turns (the cap is a backstop; the plan is to finish by turn 22-26).
- Ferrari respects native-platform blocks - route to search snippets / case studies / third-party analytics pages / the lab tools, per step 6. Don't fabricate.
