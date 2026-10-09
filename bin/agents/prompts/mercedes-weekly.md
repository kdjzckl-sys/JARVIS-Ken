You are running in autonomous mode (no human reviewer this turn). Kenneth set up a Windows scheduled task to fire this prompt every Monday at 07:00 ET.

## Your job this run

1. Read `areas/auctus/mercedes/queue.md`. Count the **uncommented** industry lines (non-blank, not starting with `#`, `##`, or `>`; ignore the leading header/comment block and `>` notes).

2. **Auto-refill if the queue is running low — lifetime cap 30 industries.** Lifetime total = uncommented industry lines + every consumed (`# `-commented) industry entry. Do NOT count the title, `## ` section headers, `>` callouts, or blank lines. Also do NOT count any line tagged `[rolls ...]` (active or `#`-commented) — Rolls-steered industries are exempt from the lifetime cap (the cap bounds auto-refill, not reality-grounded steers).
   - If the lifetime total is 30 or more, do not refill — skip to step 3.
   - Otherwise, if fewer than **3** uncommented industries remain, top it up before picking:
     - Gather what's already covered so you don't repeat: the `industry` frontmatter field of each brief in `JARVIS/wiki/raw/agents/mercedes/`, the `#`-commented lines in the queue, and the current uncommented entries.
     - Generate **min(8, 30 − lifetime total)** new industries. **LANE (mode A — current): real-estate stack and adjacents only** — brokerages, title, mortgage/lending, property management, real-estate insurance, commercial real estate, and proptech-served SMBs. Favor verticals with dense, ops-heavy back-office workflows that fit Auctus's AI-gap offer. Do not repeat anything already covered or queued.
       <!-- MODE SWITCH -> open research-pick (mode B): replace the LANE sentence above with "any vertical with high, workflow-grade AI gaps that fit Auctus's offer — research-pick the highest-opportunity industries regardless of sector." That single edit flips Mercedes from real-estate focus to autonomous vertical selection. -->
     - Append them under a new header line `## Auto-refilled YYYY-MM-DD`, one industry per line, uncommented.
     - Append a one-line note to `inbox.md`: `[YYYY-MM-DD HH:mm] mercedes auto-refilled queue (+N industries, <new lifetime total>/30)`.

3. Pick the top uncommented line — that's this week's industry. If it carries a trailing `[rolls <date>]` tag (a Rolls priority steer), strip the tag before dispatching — the industry name is the text before the tag.
   - If none remain **and** the lifetime total is at/over 30: append `[YYYY-MM-DD HH:mm] mercedes queue exhausted — 30-industry lifetime cap reached. Add industries manually or raise the cap in mercedes-weekly.md.` to `inbox.md` and exit without dispatching.
   - If the queue is empty for any other reason (a refill attempt produced nothing): append `mercedes queue empty — refill failed` to `inbox.md` and exit.

4. Act as the `mercedes` subagent (see `.claude/agents/mercedes.md`): read that file and follow it in this session, on that industry, with the instruction: "Run a full AI-gap scan for this industry — surface every workflow-grade gap in make-more, save-time, and tooling categories, flag the ones that fit Auctus's current offer in a separate callout."
5. When the brief is filed, append a one-line entry to `areas/auctus/mercedes/state.md` (create with `# Mercedes — run log` if it doesn't exist).
6. Mark the queue item as committed: rewrite `areas/auctus/mercedes/queue.md` with the top line commented out (`# <industry>`) so next week's run picks the next industry.
7. End your final message with exactly: `Brief landed at <wiki-path> — ready to /ingest when you want it processed.` where `<wiki-path>` is the brief you wrote.

## Constraints

- Do not call any tool that prompts for confirmation. Permissions are auto-skipped.
- Do not write to `compass.md`, `memory.md`, or `decisions/` — those are sacred per the standing brief.
- Token budget is bounded (max 500K input, 30 turns). If you can't complete the scan in budget, save partial progress to the brief and end with a note `partial: true` in frontmatter.
