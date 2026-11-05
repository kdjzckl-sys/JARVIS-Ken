---
title: Human Task Horizon
type: concept
created: 2026-07-03
last_updated: 2026-07-03
sources: [2026-07-03-bridge-predicting-human-task-completion-time-from-model-perf, 2026-11-05-using-profiles-of-cognitive-capability-to-assess-ai-suitabil]
tags: [ai-evaluation, capability-scaling, psychometrics, irt, benchmarking, metr]
status: stub
---

# Human Task Horizon

The frontier AI capability planning metric: the length (in human time) of the hardest task that a model can complete at 50% success rate. Doubles approximately every 6 months under current frontier scaling (per METR; independently reproduced by BRIDGE).

## BRIDGE framework (arXiv:2602.07267)

BRIDGE operationalizes this concept via a psychometric bridge between model performance data and human-interpretable time units:

1. **2-PL IRT model**: jointly estimates latent task difficulty and model capability from model response patterns across benchmarks.
2. **Log-linear anchor**: latent task difficulty varies linearly with log(human completion time). This is the key empirical finding — the IRT latent scale and the log-human-time scale are the same thing, up to a linear transformation.
3. **Benchmark-free prediction**: once the log-linear relationship is established, human task completion time can be inferred for any new benchmark from model performance alone, without additional human annotation.

## METR scaling result (independently reproduced)

METR's original analysis: the 50% solvable task horizon doubles approximately every 6 months for frontier models. BRIDGE independently reproduces this result using its psychometric framework — adding a second source and a different methodology to the same quantitative claim. One source (abstract only) — treat as preliminary.

## Relevance to Kenneth's stack

- **JARVIS capability planning**: the 6-month doubling rate sets the tempo for what JARVIS's research and agentic dispatch can accomplish over a 1–2 year horizon.
- **Auctus sales framing**: "the task complexity that AI can handle doubles every 6 months" is a legible, empirically-grounded claim for non-technical buyers.
- **Agentic evaluation**: BRIDGE adds a human-time axis to benchmark evaluation that none of the prior [[agentic-evaluation]] layers provide — they evaluate quality, fairness, and capability ceilings, but not interpretable human-effort equivalence.

## Connections

- [[jarvis]] — capability planning context; BRIDGE is paper #30 in JARVIS multi-agent cluster
- [[auctus-systems-and-ops]] — capability timeline framing for client deliverables
- [[agentic-evaluation]] — BRIDGE adds psychometric calibration as an 8th evaluation dimension (human-time anchor, distinct from the 7 prior quality/fairness/capability layers)
- [[cognitive-capability-profiling]] — complementary approach (arXiv:2608.25623): where HTH measures AI capability as a human-time horizon, cognitive capability profiling measures it as a vector of cognitive dimension scores matched against task requirements; both answer "what can AI handle" but at different granularities and for different use cases (scaling/planning vs. deployment scoping)
- [[2026-07-03-bridge-predicting-human-task-completion-time-from-model-perf]] — founding source
- [[2026-11-05-using-profiles-of-cognitive-capability-to-assess-ai-suitabil]] — complementary source

# TODO: source needed
METR's original 50% solvable task horizon report (the study BRIDGE independently reproduces). Worth a direct ingest once captured.
