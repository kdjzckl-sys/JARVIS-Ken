---
title: Test-Time Scaling
type: concept
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-kv-prm-efficient-process-reward-modeling-via-kv-cache-transf]
tags: [test-time-scaling, inference-compute, search, prm, orm, mcts, beam-search, weighted-voting]
status: stub
---

# Test-Time Scaling

Allocating additional compute at inference time — rather than training time — to improve LLM output quality. Methods include best-of-N sampling, Beam Search, MCTS, and Weighted Voting, typically guided by a reward model (ORM or PRM) that scores candidate outputs or intermediate steps.

## Why it matters

TTS allows fixed-weight models to trade compute for quality without retraining. The reward model used to guide search is the central design choice — ORM (outcome-level, scores final answers) vs. PRM (process-level, scores intermediate steps) differs in granularity, label noise, and scoring cost.

## Scoring cost bottleneck

The O(L²) scoring cost of text-based PRMs is the central efficiency problem in long multi-agent TTS rollouts: each scoring step re-encodes the entire trajectory text from scratch, and cost grows quadratically with sequence length L. KV-PRM (arXiv:2607.09153) resolves this to O(L) via KV-cache transfer.

## Key sources

- **arXiv:2607.09153 (KV-PRM, paper #199)**: founding source for KV-cache-based PRM efficiency in TTS. Three TTS methods evaluated: Beam Search, MCTS, Weighted Voting.
- **arXiv:2510.00492 (via [[reward-model-variants]])**: ORM/PRM comparative performance across 14 domains; gORM most robust, gPRM worst due to stepwise label noise.

## Connections

- [[auctus-systems-and-ops]] — applies to Auctus multi-agent pipeline design where agents must select among candidate plans or trajectories.
- [[jarvis]] — JARVIS dispatch loops that rank candidate trajectories.
- [[reward-model-variants]] — TTS reward model architecture choice (ORM vs. PRM); KV-PRM adds efficiency axis.
- [[kv-prm]] — founding entity for KV-cache-based TTS efficiency.
