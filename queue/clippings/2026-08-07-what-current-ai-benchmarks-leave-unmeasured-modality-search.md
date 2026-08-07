---
source_id: 2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search.md
queued: 2026-08-07 12:36:43
status: ingested
---

# Brief: Benchmarks Obscure Behavioral Variation Across Modality and Search

- **Source.** arXiv:2608.06202v1 (2026-08-07, cs.AI). Empirical audit comparing ChatGPT chat UI vs OpenAI API on BBQ and SafetyBench benchmarks with/without web search, measuring accuracy, consistency, citations, abstention over 4,812 responses from 401 prompts (3 runs each).
- **Strongest claim.** "Even within a model family, reporting only simple accuracy metrics can obscure important forms of model behavioral variation relevant to AI safety assessments." Web search reduced accuracy up to 8%, modality differences reversed performance trends for one benchmark, and 21% of prompts produced inconsistent responses across runs.
- **Touches.** [[agentic-evaluation]], [[jarvis]]
- **If right, what changes.** Strengthens the case that simple benchmarks (accuracy alone) mask behavioral variation that matters in deployment; deployed systems must be tested under actual operating conditions (search enabled, UI vs API, repeated runs).
- **Recommendation.** INGEST (foundational for understanding AI system reliability in practice; directly relevant to building safe systems for Auctus and Alt. Ego, and to Kenneth's S&T career trajectory).

INGESTED — 2026-08-07-benchmarks-leave-unmeasured (touched 2 pages: agentic-evaluation, jarvis)
