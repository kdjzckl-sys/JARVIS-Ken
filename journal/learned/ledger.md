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

---

## [2026-07-29] learned | window 2026-07-22→2026-07-29

**Entered:** Nothing entered the wiki this week — the fleet was dark 2026-07-16→2026-07-28 due to the repo restore wipe (per memory). Nine new raw/ briefs from 2026-07-28 exist in `JARVIS/wiki/raw/agents/` (aston, berkshire, bmw ×2, extro, ferrari, ford, midas, vision) but have not been ingested: no source pages written, no index or log updates. The wiki state is frozen at 2026-07-16.

**Compounding:** No new bridges this week (nothing entered). For context on prior-wave shape: the last ingests (2026-07-15/16, papers #41–47) added Theory of Mind as a bridge from AI architecture to `[[alt-ego]]` (Brotherhood social-intelligence), and supervised financial NLP as a thread from AI into `[[finance-career]]`— but those were two weeks ago and both remain stubs with 1 source each. No cross-domain synthesis page has ever been filed: the Syntheses section is explicitly empty (`_(none yet)_`).

**Rotting:** (1) `[[philosophy]]` — stub, 0 sources listed; the compass names philosophy as a core knowledge pillar but the wiki has nothing except `[[mimetic-theory]]` (1 source, 2026-05-20, two months stale). (2) `[[sales-and-trading]]` — stub, 0 sources; the S&T career target has no wiki thread at all. (3) `[[finance-career]]` — 4 sources, but one is a scout brief and one is FOMC minutes; the market-structure and valuation knowledge Kenneth needs for S&T is absent. (4) Syntheses = zero — the graph has 75+ sources and 55+ concept stubs but has never produced a cross-source synthesis page; the knowledge is accumulating without ever being compressed into durable theses. (5) Nine 2026-07-28 raw/ briefs sitting un-ingested, including a ford Soros-reflexivity brief that directly bridges philosophy × psychology × finance.

**Thesis check:** Drifting. The compass calls for being "deeply educated in philosophy, psychology, and finance and how they connect." The wiki's actual state: philosophy = 1 source (Girard, 2 months ago); psychology = EDT-centric, accessed mainly as Alt. Ego product substrate (not standalone learning); finance = 4 thin sources under `[[finance-career]]`. The thesis intersection — how the three connect — has zero synthesis pages and zero cross-domain bridges. The multi-agent AI cluster (47 papers since the wiki started) is technically impressive accumulation but it is not the thesis. The last 7 days produced nothing. If this week is representative of June-July overall, the graph is compounding in AI architecture and stalling on what actually matters.

**Next gap (the one move):** Ingest `JARVIS/wiki/raw/agents/ford/2026-07-28-soros-reflexivity-epistemology-markets.md` — Soros's reflexivity framework is the single most direct bridge available right now between philosophy (fallibilism / epistemology), psychology (how perception shapes markets), and finance (how reflexive feedback loops create booms/busts and directional trades). It feeds `[[philosophy]]`, `[[finance-career]]`, `[[prospect-theory]]` (both model fallible human reasoning driving asset prices), and potentially `[[psychology]]`. This is the thesis intersection in one source, already in raw/, waiting. Path: `/ingest`.
