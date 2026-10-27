---
source_id: 2026-10-27-measuring-cross-modal-synergy-a-benchmark-for-vlm-explainabi
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-27-measuring-cross-modal-synergy-a-benchmark-for-vlm-explainabi.md
queued: 2026-10-27 04:31:19
status: ingested
---

# Brief: Measuring Cross-Modal Synergy: A Benchmark for VLM Explainability

- **Source.** arXiv:2605.22168v2 (Serval / Université du Luxembourg, published 2026). Addresses critical methodological gap: current unimodal perturbation metrics for evaluating Vision-Language Model explainers fail because VLMs exhibit cross-modal redundancy—they answer visual queries using text alone—triggering "evaluation collapse" where visual and textual rankings contradict each other.

- **Strongest claim.** Proposes Synergistic Faithfulness (F_syn), a Shapley Interaction Index–rooted metric that isolates joint cross-modal synergy with 0.93 correlation accuracy and 88× computational speedup. Empirical finding across 9 XAI methods: "explainers proposed for VLMs heavily over-index on visual salience and significantly underperform adapted attention-based methods in capturing true cross-modal synergy."

- **Touches.** [[eval-safety-gap]], [[agentic-evaluation]]; new territory—would create stubs for [[vlm]], [[xai-explainability]], [[cross-modal-synergy]].

- **If right, what changes.** Strengthens [[eval-safety-gap]]: current evaluation frameworks for frontier models systematically miss failure modes (previously agents, now VLMs); establishes mathematically grounded measurement for a class Kenneth may encounter (Auctus clients, Alt. Ego visual component).

- **Recommendation.** INGEST. Solid empirical methodology, clear practical implication for high-stakes deployments, extends existing evaluation-gap work into multimodal territory.

---

INGESTED — would write pages/sources/2026-10-27-measuring-cross-modal-synergy-vlm-explainability.md, touch [[eval-safety-gap]] + [[agentic-evaluation]], create 3 new stubs, update index.md and log.md (5 pages touched).
