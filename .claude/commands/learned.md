---
description: Weekly knowledge review — what entered the second brain, what's compounding, what's rotting, and the one gap worth closing next. Appends a permanent entry to the forever ledger.
---

# /learned [Www or date-range]

/weekly scores Kenneth's attention; this scores his education. Kenneth's long-term thesis is to be deeply educated in philosophy, psychology, and finance and how they connect — so the question isn't "did I read things," it's "is the graph actually connecting, or am I piling up orphan sources." This reads the wiki's log and index, reports what entered this week, whether it's compounding across domains, and names the one gap worth closing next — **and it writes that review to the forever ledger, so the knowledge review is tracked permanently instead of surfaced once and forgotten.**

## Read

1. `journal/learned/ledger.md` — the forever ledger. Read the most recent entries FIRST so this review diffs against the last one: did last week's "next gap" get closed? Is the same gap recurring?
2. `JARVIS/wiki/log.md` — the chronological record. Filter to this week's `## [YYYY-MM-DD] ingest` and `lint` entries (default: last 7 days, or the range Kenneth passed).
3. `JARVIS/wiki/index.md` — counts by category, the Syntheses section (is it growing?), and per-page source counts.
4. `compass.md` to know the standing knowledge goals (philosophy/psychology/finance), so "is this compounding toward the thesis" is grounded — never edit it.

## Steps

1. Resolve the window. Default to the last 7 days; if Kenneth passes `Www` or a date range, use it.
2. From `log.md`, list what entered: new source pages, what they touched, what got promoted from stub to mature. One line each, no editorializing.
3. Assess compounding, not volume. Did this week's adds connect across domains (a psychology source linking to an Alt. Ego entity, a finance concept bridging to S&T) or land as isolated sources? Name the bridges that formed and the ones that didn't.
4. Run a light lint read (don't fix): orphan pages, dangling links, stub debt (stubs referenced 3+ times still unwritten), and data gaps (questions the wiki couldn't answer). Report as a short punch list (wiki §6).
5. Name **one** gap worth closing next week — the highest-leverage missing page or unresolved tension — and offer the path: `/explain`, `/synthesize`, `/breakdown`, or `/deep`. One recommendation, not five. If this same gap was the prior ledger entry's "next gap" and is still unclosed, mark it `⚠ RECURRING (N weeks)`.
6. Surface a drift line if relevant: weeks where nothing entered the wiki at all, or where everything was Auctus/Alt-Ego work-research and zero philosophy/psychology/finance — the thesis going dark.
7. **Append the review to the forever ledger.** Write one dated block to `journal/learned/ledger.md` in the format defined at the top of that file (`## [YYYY-MM-DD] learned | window <...>` + Entered / Compounding / Rotting / Thesis check / Next gap). **Append only — never edit or delete a prior entry.** The on-screen report and the ledger block say the same thing. Then tell Kenneth in one line that it was logged, with the path.

## Rules

- **Append to the ledger every run — that is the "track it forever" contract.** The ONLY file /learned writes is `journal/learned/ledger.md`, and only ever by appending a new dated block. It still never writes to `pages/`, never fixes lint findings, never touches `compass.md`, `decisions/`, or anything in `raw/` (CLAUDE.md rules 2, 5; wiki §1, §6). It surfaces; Kenneth decides.
- **Append-only, forever.** Never overwrite or edit a past ledger entry. A changed judgment supersedes by appending a new block that says so — same discipline as `decisions/`.
- No fabrication. If nothing entered the wiki this week, the report AND the ledger entry say "nothing entered the wiki this week" — don't invent learning that didn't happen (CLAUDE.md rule 10).
- Don't duplicate /weekly. This is the knowledge graph, not area state or attention drift. If Kenneth wants area scoring, point him to /weekly.
- Don't editorialize the ingest list — one line per entry, numbers over vibes (drift-watch style, CLAUDE.md §5).
- One next-gap recommendation, not a backlog. JARVIS is not a task manager — surface the highest-leverage move and stop (CLAUDE.md rule 8).
