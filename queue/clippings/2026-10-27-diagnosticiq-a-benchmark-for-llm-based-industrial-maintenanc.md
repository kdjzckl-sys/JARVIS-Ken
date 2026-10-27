---
source_id: 2026-10-27-diagnosticiq-a-benchmark-for-llm-based-industrial-maintenanc
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-27-diagnosticiq-a-benchmark-for-llm-based-industrial-maintenanc.md
queued: 2026-10-27 12:34:39
status: ingested
---

# Brief: DiagnosticIQ—LLM Brittleness in Industrial Maintenance Rule-to-Action Translation

- **Source.** arXiv:2605.08614 (auto-clipped 2026-10-27): benchmark of 6,690 multiple-choice questions from 118 expert-authored rule-action pairs across 16 industrial asset types, evaluating whether LLMs can translate symbolic sensor-triggered rules into maintenance steps.

- **Strongest claim.** Frontier LLMs converge in raw metrics (top 3 within 1 Macro point) but mask critical brittleness: leader loses 13.8 Macro points under distractor expansion, smaller models lose >60%, and under condition inversion the top model still selects the original answer 63% of the time. Models handle template detection but break under structural perturbation.

- **Touches.** `[[agentic-evaluation]]`, `[[auctus-systems-and-ops]]`, `[[eval-safety-gap]]`; new concept stub: `[[industrial-maintenance-benchmark]]`.

- **If right, what changes.** Strengthens eval-safety-gap with evidence that frontier-model brittleness under adversarial perturbation extends to symbolic rule interpretation—a domain Auctus operates in.

- **Recommendation.** INGEST. Clear signal, fits robustness/evaluation thread, direct operational relevance (rule-to-action is Auctus delivery surface).
