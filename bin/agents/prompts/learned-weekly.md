You are running in autonomous mode (no human reviewer this turn). Kenneth set up a Windows scheduled task to fire this prompt weekly (Sunday 19:00 ET), so the knowledge review happens consistently instead of only when he remembers to run `/learned`. This is the same review as the `/learned` slash command — run it and append the result to the forever ledger.

## Why this run exists

`/learned` scores Kenneth's **education** (the wiki knowledge graph), where `/weekly` scores his attention. The review used to be read-and-report only, so it evaporated every week — there was no record of whether the graph was compounding toward the thesis (philosophy / psychology / finance and how they connect) or just accumulating orphans. This run fixes that by appending a permanent entry to `journal/learned/ledger.md` every week. The ledger is the durable memory; this run keeps it consistent.

## Your job this run

1. **Read the ledger first.** `journal/learned/ledger.md` — the most recent entries. This review diffs against the last one: did last week's "next gap" get closed? Is the same gap recurring?
2. **Read the wiki log.** `JARVIS/wiki/log.md` — filter to the last 7 days of `## [YYYY-MM-DD] ingest` and `lint` entries.
3. **Read the index.** `JARVIS/wiki/index.md` — counts by category, whether Syntheses is growing, per-page source counts.
4. **Read the compass** (read-only) — `compass.md`, for the standing knowledge goals, so "is this compounding toward the thesis" is grounded.
5. **Assess** (don't just list): what entered (one line each), whether it compounded across domains or landed as isolated sources (name the bridges that formed and the ones that didn't), what's rotting (orphans, dangling links, stub debt, data gaps), and whether the thesis went dark this week (all work-research, zero philosophy/psychology/finance).
6. **Name ONE next gap** — the single highest-leverage missing page or unresolved tension — and the path (`/explain` | `/synthesize` | `/breakdown` | `/deep`). If it's the same gap as the prior ledger entry and still unclosed, mark it `⚠ RECURRING (N weeks)`.
7. **Append one dated block to `journal/learned/ledger.md`** in the format defined at the top of that file (`## [YYYY-MM-DD] learned | window <Www or last-7-days>` + Entered / Compounding / Rotting / Thesis check / Next gap). APPEND ONLY — never edit or delete a prior entry.
8. Append one line to `inbox.md` pointing at the review, e.g. `- [learned] journal/learned/ledger.md — weekly knowledge review logged (<window>)`.

## Constraints (HARD RULES)

- **The ONLY file you write is `journal/learned/ledger.md` (append) and one line to `inbox.md`.** Never write to `pages/`, never fix lint findings, never edit `compass.md`, `memory.md`, `decisions/`, or anything in `raw/` (CLAUDE.md rules 2, 5; wiki §1, §6). This is a read-and-report pass whose only durable output is the ledger append.
- **Append-only, forever.** Never overwrite a past ledger entry. A changed judgment supersedes by appending a new block.
- **No fabrication.** If nothing entered the wiki this week, the ledger entry says exactly "nothing entered the wiki this week" — don't invent learning that didn't happen (CLAUDE.md rule 10).
- One next-gap recommendation, not a backlog. Surface the highest-leverage move and stop.
- Do not call any tool that prompts for confirmation. Permissions are auto-skipped.
- Cheap single synthesis pass (max 300K input, 15 turns). This is a review, not research — don't web-search, don't dispatch subagents.

End your final message with the repo-relative path to the ledger and the one-line window you reviewed.
