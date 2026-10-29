---
title: Hedge-Bench
type: entity
created: 2026-10-28
last_updated: 2026-10-28
sources: [2026-10-28-hedge-bench-benchmarking-agents-on-hard-realistic-tasks-pert]
tags: [benchmark, ai-evaluation, financial-ai, hedge-fund]
status: stub
---

# Hedge-Bench

Benchmark of 92 real-world environments derived from hedge fund analysts' reasoning traces. Each environment pairs a frozen information snapshot (no look-ahead) with a subsequently resolved prediction question. Evaluates agents on a **joint success metric**: correct forecast AND >60% research coverage — both required.

Produced by Trata Inc. arXiv:2606.03918.

## Known facts

- 92 environments; evaluation against real-world outcomes
- 11 frontier models evaluated; joint success rates: 2.54%–31.52%
- GRPO-trained Muse-Glimmer improves coverage: 17.17%→33.36% (low effort), 30.19%→47.02% (extra-high effort)
- Trained low-effort model exceeds base model's extra-high-effort coverage at 47.9% fewer tokens
- OOD generalization to GDPval (+3.94), GDP.pdf (+2.29), Harvey LAB (+7.07), Frontier Finance (+4.96)

## TODO: source needed

Full author list, publication venue, precise task distribution across financial domains, scoring methodology details.

## Connections

- [[finance-career]] — benchmarks AI agent capability at hedge fund analyst-level forecasting tasks
- [[agentic-evaluation]] — D109; benchmark entry
- [[gdpval-benchmark]] — OOD evaluation target in the same study
- [[agentic-rl-training]] — GRPO training approach; turn-level credit assignment
- [[supervised-financial-nlp]] — adjacent financial NLP benchmark cluster
- [[2026-10-28-hedge-bench-benchmarking-agents-on-hard-realistic-tasks-pert]] — founding source
