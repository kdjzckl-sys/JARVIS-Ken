---
source_id: 2026-09-01-worldcuparena-fine-grained-evaluation-of-language-models-and
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-09-01-worldcuparena-fine-grained-evaluation-of-language-models-and.md
queued: 2026-09-01 20:47:05
status: ingest-error
---

# Brief: WorldCupArena — Dynamic Benchmark for LLM Forecasting

- **Source.** arXiv:2607.18084v2 (cs.AI); benchmark evaluating LLMs and deep-research agents on 2026 FIFA World Cup match predictions. Ingested 2026-09-01.
- **Strongest claim.** "Similar result accuracy can mask larger differences in detailed predictions" — aggregate metrics (match winner) hide meaningful divergence in granular prediction ability (exact score, events, player-level forecasts).
- **Touches.** [[agentic-evaluation]], [[eval-safety-gap]] (new angle: static-vs-dynamic metric divergence).
- **If right, what changes.** Strengthens the principle that binary-outcome accuracy (MESSIER, Mnemosyne safety gates) can conceal systematic failure modes in distribution prediction. Models passing aggregate checks may fold under demand for fine-grained output.
- **Recommendation.** INGEST — concrete dynamic benchmark extending the agentic-evaluation toolkit; sports domain as proof-of-concept for why real-world benchmarks expose gaps that static scorelines hide.

---

INGESTED — 2026-09-01-worldcuparena (touched 2 pages: `agentic-evaluation`, `eval-safety-gap`; updated index.md and log.md)
