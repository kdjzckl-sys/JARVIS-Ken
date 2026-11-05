---
title: "KV-PRM: Efficient Process Reward Modeling via KV-Cache Transfer for Multi-Agent Test-Time Scaling"
type: source
created: 2026-11-05
last_updated: 2026-11-05
raw: raw/web/2026-11-05-kv-prm-efficient-process-reward-modeling-via-kv-cache-transf.md
source_id: 2026-11-05-kv-prm-efficient-process-reward-modeling-via-kv-cache-transf
author: unknown
published: 2026-07
url: https://arxiv.org/abs/2607.09153
sources: []
tags: [process-reward-model, test-time-scaling, kv-cache, multi-agent, llm-inference, efficiency]
status: stub
---

# KV-PRM: Efficient Process Reward Modeling via KV-Cache Transfer

arXiv:2607.09153v2 (cs.AI). Abstract only. Paper #199 in JARVIS multi-agent cluster. Auctus delivery surface #125.

## Summary

KV-PRM addresses the O(L²) computational bottleneck in existing text-based Process Reward Models (PRMs) during test-time scaling (TTS). Standard PRMs re-encode the entire trajectory text from scratch each scoring step — cost grows quadratically with sequence length L. KV-PRM eliminates this by reading the KV cache produced naturally during generation, processing only a single "verify token" against the pre-existing cache. This reduces scoring cost from O(L²) to O(L).

The paper formally proves that the KV cache contains strictly greater information capacity than text, making it more efficient (not merely faster) for downstream reward modeling. Evaluated on MATH, GSM8K, and AIME benchmarks under three TTS methods (Beam Search, MCTS, Weighted Voting): KV-PRM matches or strictly outperforms text-PRMs.

## Key claims

- **load-bearing**: "KV-PRM reduces the scoring cost from O(L²) to O(L)" by processing a single verify token against the pre-existing KV cache rather than re-encoding trajectory text from scratch.
- **load-bearing**: The KV cache contains strictly greater information capacity than text — formally proved — making it a more information-rich input for reward modeling, not merely a speedup.
- KV-PRM matches or strictly outperforms text-PRMs on MATH, GSM8K, AIME across Beam Search, MCTS, and Weighted Voting.
- Up to 5,000× FLOP reduction, 37× latency reduction, 34× per-sequence memory footprint reduction vs. text-based PRMs.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #125: for any Auctus client build deploying PRM-guided agentic pipelines (Beam Search, MCTS, or Weighted Voting over multi-step LLM trajectories), text-based PRM scoring becomes impractical at production context lengths — the O(L²) bottleneck is a hard cost ceiling; KV-PRM's KV-cache-transfer architecture is the solution; KV cache must come from the same backbone as the PRM (architecture-specific); abstract only.
- [[jarvis]] — JARVIS quality-gate design: if any JARVIS evaluation loop or coordinator uses stepwise PRM scoring to rank candidate agent trajectories, the KV-cache-transfer approach reduces scoring overhead from quadratic to linear in context length — directly applicable to overnight loops with long rollouts.
- [[reward-model-variants]] — third source; adds a third architectural axis (efficiency / implementation): KV-cache-transfer PRM achieves O(L) complexity vs. O(L²) for text-based PRMs; formally proved information-capacity superiority of KV cache over text for reward modeling.
- [[test-time-scaling]] — new concept stub; KV-PRM is a TTS efficiency paper; Beam Search, MCTS, and Weighted Voting are the three TTS methods evaluated.
- [[kv-prm]] — new entity stub for the specific system.
- [[agentic-evaluation]] — D114 in [[agentic-evaluation]] (efficiency axis for PRM scoring during multi-agent TTS rollouts).
