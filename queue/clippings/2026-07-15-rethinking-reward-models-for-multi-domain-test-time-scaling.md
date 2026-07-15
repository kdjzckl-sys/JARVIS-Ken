---
source_id: 2026-07-15-rethinking-reward-models-for-multi-domain-test-time-scaling
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-07-15-rethinking-reward-models-for-multi-domain-test-time-scaling.md
queued: 2026-07-15 10:32:54
status: ingested
---

# Brief: Rethinking Reward Models for Multi-Domain Test-Time Scaling

- **Source.** arXiv:2510.00492v3 (cs.AI, July 2026). Comparative evaluation of four reward model variants (discriminative/generative × outcome/process) across 14 diverse domains testing LLM reasoning verification during inference-time scaling.

- **Strongest claim.** "gORM is the most robust, yielding significant and consistent gains across every tested domain"—contradicting the conventional belief that process-level (step-wise) supervision is superior. Mechanism: stepwise scoring in PRMs inherits and compounds label noise from LLM-based auto-labeling, especially in long reasoning chains.

- **Touches.** [[auctus-systems-and-ops]], new concepts [[reward-models]], [[test-time-scaling-verification]].

- **If right, what changes.** Directly informs Kenneth's deployed eval-gate architecture (currently using judge-scored rubrics). Suggests outcome-level verification is more robust than step-level scoring for multi-domain agent evaluation.

- **Recommendation.** INGEST—foundational research directly relevant to Kenneth's agent evaluation infrastructure; the outcome-vs-process distinction shapes how to build reliable verification systems for autonomous loops.

---

INGESTED – 2510-00492-reward-models (touched 1 existing page + 2 new stubs)
