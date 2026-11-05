---
title: KV-PRM
type: entity
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-kv-prm-efficient-process-reward-modeling-via-kv-cache-transf]
tags: [process-reward-model, kv-cache, test-time-scaling, efficiency, llm-inference]
status: stub
---

# KV-PRM

Efficient Process Reward Model that reads the KV cache produced during generation rather than re-encoding trajectory text from scratch. Founding source: arXiv:2607.09153v2 (paper #199 in JARVIS cluster).

**Core innovation**: O(L²) → O(L) scoring complexity; single verify token processed against pre-existing KV cache.

**Formal result**: KV cache contains strictly greater information capacity than text — proved, not asserted.

**Benchmarks**: MATH, GSM8K, AIME across Beam Search, MCTS, and Weighted Voting.

**Results**: up to 5,000× FLOP reduction, 37× latency, 34× memory vs. text-based PRMs, with matched or improved accuracy.

**Architecture note**: KV cache must come from the same backbone as the PRM — the approach is architecture-specific.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #125; applicable to production PRM-guided agentic pipelines where context length makes text-based scoring impractical.
- [[jarvis]] — scoring efficiency for JARVIS quality-gate loops with long rollouts.
- [[reward-model-variants]] — third-axis architecture variant (KV-cache-transfer efficiency layer, orthogonal to ORM/PRM accuracy axis and distributional-assumption axis).
- [[test-time-scaling]] — primary domain of application; evaluated under Beam Search, MCTS, Weighted Voting.
