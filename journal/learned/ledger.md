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

---

## [2026-08-16] learned | window 2026-07-30→2026-08-16

**Entered:** 37 arXiv AI/cs papers ingested (Papers #51–79 in the multi-agent cluster, plus the AI governance legitimacy paper and several RAG/memory sources). Main clusters: RAG architecture (5 sources — TraceBound adaptive KG retrieval, ToC-guided retrieval, multimodal hybrid RAG, RAG mental health/Wysa, legacy EAM RAG); agentic RL training (5 new sources, now the most-sourced concept page — CuSearch, ACEvo adversarial co-evolution, Role-Agent dual-role bootstrapping, Memory-Augmented RL CAD, SCALAR actor-critic pairing); agentic evaluation extended to D28 (EvalSafetyGap, M3MAD-Bench, Yokai env, Vero formal-verification bench, HumanTracker, Gricean Retreat, 5+ others); multi-agent behavior (Artificial Leviathan, LLM Memory/Cooperation Tradeoff, Self-Correction Illusion); alignment/safety (Corrigibility Transformation, Synthetic Persona Pretraining, LabGuard NL-to-runtime guards); cognition/HCI (AI Assistance Reduces Persistence RCT, Contextual Agentic Memory); agent identity (Autoreflection / strange loops). Three skips (HashAgent, CPU-GPU inference post, Cloudflare OS — all empty stubs). Two scheduled runs went unlogged (08-03, 08-10). Zero agent research briefs from `raw/agents/` ingested despite 9+ sitting there since 2026-07-28.

**Compounding:** Two genuine cross-domain bridges formed this window. (1) *Artificial Leviathan* (Hobbes → multi-agent social emergence) is the first source to touch [[philosophy-domain]] in the AI cluster — the Hobbesian arc (state-of-nature → social contract → commonwealth) maps onto emergent MAS governance risk and gives the philosophy pillar its first non-Girard entry in months. (2) *AI Assistance Reduces Persistence* (RCT, N=1,222) upgrades [[cognitive-offloading]] from observational to causal; sharpens the [[alt-ego]] anti-offloading wedge with the strongest empirical grounding it's had. *Autoreflection* (Ship of Theseus / instance-continuity) adds a philosophy-of-identity thread toward [[alt-ego]]. All three connections exist as source-page links only — no synthesis page was filed pulling these threads together. The finance pillar received zero new inputs this window. The ford Soros brief that would bridge philosophy × psychology × finance remains un-ingested in `raw/agents/ford/`.

**Rotting:** (1) [[philosophy]] — still a stub; 1 source (Girard, 2026-05-20, now 12+ weeks stale); Artificial Leviathan is the only new touch in months, as a source page not a concept update. (2) [[sales-and-trading]] — stub, 0 sources, no wiki thread for the S&T career target. (3) [[finance-career]] — thin, 4-5 sources, zero additions this window; FOMC input is now 6 weeks stale. (4) Syntheses = zero — 79+ source pages, zero cross-domain synthesis pages filed; the graph is accumulating without compressing. (5) Nine agent research briefs (aston, berkshire, bmw ×2, extro, ferrari, ford/Soros, midas, vision from 2026-07-28) sitting un-ingested in `raw/agents/` — the automated clipper is running faster than the ingest workflow; raw/agents/ is growing invisible to the wiki walk. (6) The Aug 3 and Aug 10 scheduled `/learned` runs were not logged — the compounding-check cadence broke twice without surfacing the stall.

**Thesis check:** Drifting, same verdict as 2026-07-29. The wiki added 37 sources this window, all AI/cs. Valuable for Auctus product awareness and JARVIS architecture knowledge — but zero philosophy sources filed, zero finance sources filed, zero synthesis pages. The AI architecture cluster (now 79 papers) has produced no cross-domain synthesis page connecting it to the compass thesis. "Deeply educated in philosophy, psychology, and finance and how they connect" remains a compass goal with no active wiki thread executing against it. Artificial Leviathan and the Persistence RCT are the only glimmers; both are source pages, not integrated into the concept graph or a synthesis.

**Next gap (the one move):** Ingest `JARVIS/wiki/raw/agents/ford/2026-07-28-soros-reflexivity-epistemology-markets.md` — Soros's reflexivity framework bridges philosophy (fallibilism, epistemology), psychology (perception shapes market expectations), and finance (reflexive feedback loops driving booms/busts, directional trades). Feeds [[philosophy]], [[finance-career]], [[prospect-theory]], [[psychology]]. The one source in raw/ hitting all three thesis pillars simultaneously. Path: `/ingest`. ⚠ RECURRING (2 reviews, unclosed since 2026-07-28)

---

## [2026-09-13] learned | window 2026-09-07→2026-09-13

**Entered:** 6 papers ingested (Papers #127–132): (1) Refusal suppression geometry — DiM vs. INLP comparison on five open-weight models; new concepts [[iterative-nullspace-projection]], [[concept-absence-encoding]] (2) RC-barrier multi-agent compliance loop (generation-validation-modification closed-loop); new concept [[multi-agent-engineering-design]] (3) LoRA fine-tuning for merchant financial NLP — Qwen 3.5 4B + JSON-Only = 96.60% F1 at 3.8× lower cost; 6th axis in [[supervised-financial-nlp]] (4) TIER threat-implicitness safety benchmark — new concept [[threat-implicitness-safety-evaluation]]; 19th instance in [[eval-safety-gap]] (5) Verifier-guided RLVR for transparent educational QA — new concept [[verifier-guided-rlvr]]; 9th axis in [[agentic-rl-training]] (6) DMoA clinical debate-MoA — 6th source in [[multi-agent-debate]]; 3rd source in [[healthcare-front-office]]. Three skips (hollow web-clipper grabs).

**Compounding:** Isolated adds — no new cross-domain bridges. All 6 ingests deepen the AI architecture / Auctus delivery thread (surfaces #53–58). [[activation-steering]] gained a second source with the geometric absence-vs-opposite finding (within-cluster deepening). [[multi-agent-debate]] gained clinical evidence. Zero philosophy, zero finance theory, zero psychology this week; no synthesis pages filed.

**Rotting:** (1) [[philosophy]] — stub, 0 sources; untouched for 3 consecutive reviews. (2) [[sales-and-trading]] — stub, 0 sources; the flagship S&T career target has no wiki thread at all. (3) Syntheses = 0 — the wiki now has 132 source pages and has never produced a cross-source synthesis page. (4) Ford Soros reflexivity brief (`JARVIS/wiki/raw/agents/ford/2026-07-28-soros-reflexivity-epistemology-markets.md`) un-ingested for 3 consecutive reviews. (5) [[prospect-theory]] — 1 source stub; no new finance inputs in 3 weeks despite being the primary behavioral-finance anchor for S&T.

**Thesis check:** Drifting (third consecutive review). The AI architecture cluster (132 papers, Auctus delivery surfaces #1–58) is compounding internally but has generated zero cross-domain synthesis connecting to the compass thesis. "Deeply educated in philosophy, psychology, and finance and how they connect" has no active wiki thread executing against it. All six papers this week contribute to Auctus delivery awareness; none touch the identity Kenneth is walking toward.

**Next gap (the one move):** Ingest `JARVIS/wiki/raw/agents/ford/2026-07-28-soros-reflexivity-epistemology-markets.md` — Soros's reflexivity framework bridges philosophy (fallibilism/epistemology), psychology (perception shapes market expectations), and finance (reflexive feedback loops, booms/busts, directional trade logic). Feeds [[philosophy]], [[finance-career]], [[prospect-theory]], [[psychology]]. The one source already in raw/ hitting all three thesis pillars simultaneously. Path: `/ingest`. ⚠ RECURRING (3 weeks, unclosed since 2026-07-28)
