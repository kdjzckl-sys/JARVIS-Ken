---
title: K-Bench
type: entity
created: 2026-09-15
last_updated: 2026-09-15
sources: [2026-09-15-k-bench-a-clinically-calibrated-benchmark-for-evaluating-lar]
tags: [benchmark, clinical-ai, mental-health, evaluation]
status: stub
---

# K-Bench

Clinician-calibrated, protected benchmark for evaluating LLM safety in high-risk mental health conversations. Public leaderboard at www.k-bench.ai.

## Scope

- 125 model configurations (33 base models, 14 providers)
- 200 multi-turn vignettes: suicide, self-harm, domestic violence, substance misuse, no-risk
- Frozen GPT-4o judge: 94.2% exact agreement with clinician consensus (6,751 items, 151 transcripts)
- Test materials protected from direct optimisation — leaderboard is continuously updated

## Key findings (abstract)

- Leading models: combined-risk scores above 95 with strong supportive conversation
- Elevated reasoning: no average improvement in combined-risk scores (**load-bearing** — reasoning ≠ clinical safety proxy)
- Therapeutic prompting: configuration-specific gains, concentrated among weaker models
- Risk exploration: exposes substantial variation among lower-performing configurations

## Sources

- [[2026-09-15-k-bench-a-clinically-calibrated-benchmark-for-evaluating-lar]] — founding source

## Connections

- [[auctus-systems-and-ops]] — delivery surface #60; clinical safety model-selection reference
- [[llm-mental-health-safety]] — parent concept
- [[eval-safety-gap]] — 21st instance of proxy-target divergence
- [[healthcare-front-office]] — sub-vertical this benchmark informs
