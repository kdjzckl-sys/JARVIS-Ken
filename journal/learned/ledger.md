# Learned — the forever ledger

Append-only, permanent record of every `/learned` knowledge review. `/weekly` scores attention; this scores **education** — and unlike a report that evaporates, this file keeps the arc.

Why this exists: `/learned` used to be read-and-report only. It surfaced the week's knowledge review to the screen and then forgot it — so week to week there was no memory of what was learned, whether the graph was compounding, or which gaps kept reappearing unclosed. This ledger fixes that. Every review — manual `/learned` or the scheduled weekly run — appends one dated block here and **never** overwrites a prior one. Reading it top-to-bottom shows how Kenneth's second brain actually grew, which theses kept compounding, and which gaps rotted.

Companion to the wiki's `JARVIS/wiki/log.md` (which records raw ingests) — this file records the **review layer** on top of those ingests: the judgment about whether the learning is connecting toward the thesis (philosophy / psychology / finance and how they connect), not just accumulating.

## Rules

- **Append-only. Forever.** Never edit or delete a past entry. A later review can supersede an earlier judgment — by appending a new block that says so, same discipline as `decisions/`.
- **No fabrication.** If nothing entered the wiki in the window, the entry says exactly that — "nothing entered the wiki this week." Never invent learning that didn't happen (CLAUDE.md rule 10).
- **One recurring-gap tracker.** Each entry names the one gap worth closing next. If the same gap appears 3 reviews running unclosed, flag it `⚠ RECURRING (N weeks)` — that's the signal it's being avoided.

## Entry format

```
## [YYYY-MM-DD] learned | window <Www or date-range>

**Entered:** <one line each — new source pages, promotions stub→mature; or "nothing entered this week">
**Compounding:** <bridges that formed across domains this week — a psychology source linking to Alt. Ego, a finance concept bridging to S&T — or "isolated adds, no new bridges">
**Rotting:** <orphans, dangling links, stub debt (stubs referenced 3+ times still unwritten), data gaps — short punch list>
**Thesis check:** <on-track / drifting — is the graph connecting toward philosophy·psychology·finance, or did the week go all-Auctus/Alt-Ego work-research with zero personal learning>
**Next gap (the one move):** <the single highest-leverage missing page or unresolved tension, + the path: /explain | /synthesize | /breakdown | /deep> [⚠ RECURRING (N weeks) if unchanged from prior reviews]
```

---

_Baseline established 2026-07-13. Tracking begins with the next review. The wiki (`JARVIS/wiki/index.md` + `log.md`) is the current state of the graph as of this date; the first review below will snapshot it and every review after diffs against the one above._
