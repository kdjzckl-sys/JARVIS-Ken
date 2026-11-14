---
title: TensorTrust Benchmark
type: entity
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio]
tags: [ai-safety, prompt-injection, benchmark, hijacking]
status: stub
---

# TensorTrust Benchmark

Prompt hijacking benchmark for evaluating LLM injection defenses. Used in arXiv:2608.23873 (Semantic Overlays) as an out-of-distribution (OOD) evaluation: the TensorTrust attacks resemble nothing in the overlay's training data, making it a generalization test.

**Key result**: Semantic overlay (Llama-3.1-8B) lets 4.4% of hijacks through vs. 43% for Meta-SecAlign on the same base — 9.8× better on OOD attacks (arXiv:2608.23873).

## Sources

- 2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio (arXiv:2608.23873, D135 in [[agentic-evaluation]])

## Connections

- [[semantic-overlays]] — defense method; 4.4% through vs. 43% Meta-SecAlign result
- [[agentic-evaluation]] — D135
- [[auctus-systems-and-ops]] — delivery surface #149
- [[injecagent]] — sibling prompt-injection benchmark
- [[alpacafarm]] — sibling prompt-injection benchmark
