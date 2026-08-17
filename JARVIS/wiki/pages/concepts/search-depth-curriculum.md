---
title: Search-Depth Curriculum
type: concept
created: 2026-08-12
last_updated: 2026-08-12
sources: [2026-08-12-cusearch-curriculum-rollout-sampling-via-search-depth-for-ag]
tags: [reinforcement-learning, curriculum-learning, rag, agentic-rl-training]
status: stub
---

# Search-Depth Curriculum

Using per-trajectory search depth as an annotation-free curriculum signal during RLVR-based training of agentic RAG systems.

## Core claim (CuSearch, 2026-08-12)

Trajectories in a training batch differ substantially in how many retrieval decision points they contain. Deeper-search trajectories provide denser direct supervision for the retrieval sub-policy and are therefore intrinsically more informative than shallow-search trajectories. Depth heterogeneity is thus a reliable, free proxy for supervision density — exploitable as a curriculum signal with no annotation cost.

The Search-Depth Greedy Allocation (SDGA) operator operationalizes this: given a fixed update budget per batch, reallocate it toward the deepest-search trajectories rather than sampling uniformly.

Two variants:
- **SDGA-Auto** — always picks the deepest available trajectories; implicit curriculum as the depth distribution shifts upward during training.
- **SDGA-Phase** — explicitly advances the curriculum threshold as deeper trajectories become abundant; explicit phase structure.

## Positioning within [[agentic-rl-training]]

Orthogonal to all three prior axes:
- LiteResearcher addresses the *environment stability* bottleneck (simulated virtual world).
- Role-Agent addresses the *signal quality* bottleneck (self-generated process rewards from world-model prediction alignment).
- ACEvo addresses the *training distribution* bottleneck (adversarially co-evolved generator + solver).
- CuSearch addresses the *sampling strategy* bottleneck (which trajectories within a fixed batch receive the update budget).

## Sources

- [[2026-08-12-cusearch-curriculum-rollout-sampling-via-search-depth-for-ag]] — founding source; abstract only

## Related

- [[agentic-rl-training]] — parent concept; CuSearch is the fourth axis
- [[jarvis]] — context for RLVR-trained research-agent deployment
- [[auctus-systems-and-ops]] — client research-agent builds where training quality is a capability floor

# TODO: source needed — full paper, empirical details beyond ZeroSearch benchmark
