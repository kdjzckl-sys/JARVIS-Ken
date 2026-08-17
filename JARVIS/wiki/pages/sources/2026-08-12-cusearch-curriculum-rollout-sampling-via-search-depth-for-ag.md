---
title: "CuSearch: Curriculum Rollout Sampling via Search Depth for Agentic RAG"
type: source
created: 2026-08-12
last_updated: 2026-08-12
sources: []
raw: raw/web/2026-08-12-cusearch-curriculum-rollout-sampling-via-search-depth-for-ag.md
source_id: 2026-08-12-cusearch-curriculum-rollout-sampling-via-search-depth-for-ag
author: unknown
published: 2026-05
url: https://arxiv.org/abs/2605.11611
tags: [reinforcement-learning, rag, agentic-rl-training, curriculum-learning, search-depth]
status: stub
---

# CuSearch: Curriculum Rollout Sampling via Search Depth for Agentic RAG

arXiv:2605.11611v3 (cs.AI). Auto-clipped from arXiv cs.AI feed, ingested 2026-08-12. Abstract only.

## Summary

CuSearch proposes a curriculum rollout sampling framework for RLVR-based agentic RAG training. The core insight: trajectories generated during training differ substantially in how many retrieval decision points they contain (search depth), making deeper-search trajectories intrinsically more informative for training the retrieval sub-policy. Standard GRPO sampling treats all trajectories as equally informative — CuSearch replaces that uniform sampling with a batch-level reallocation operator (SDGA) that preferentially allocates the fixed update budget toward the deepest-search trajectories in each batch.

## Key claims

- **load-bearing**: "Per-trajectory search depth is a reliable, annotation-free proxy for retrieval supervision density in RLVR-based agentic RAG training." Depth heterogeneity within a training batch is exploitable as a free curriculum signal — no reward annotation, no human labeling, no separate world model required.
- Trajectory search-depth heterogeneity grows over training as the within-batch depth distribution shifts upward; uniform sampling remains blind to this shift and therefore wastes update budget on shallower, less-informative trajectories.
- SDGA-Auto: always targets the deepest available trajectories in the current batch — implicit curriculum because the depth distribution itself shifts upward as training progresses.
- SDGA-Phase: explicitly advances the curriculum threshold as deeper trajectories become sufficiently abundant — explicit phase-based curriculum.
- Up to **11.8 exact-match points** over standard GRPO on ZeroSearch across model types and retrieval frameworks.

## Connections

- [[jarvis]] — JARVIS dispatches RLVR-trained agentic RAG research agents; the CuSearch training paradigm informs what a well-trained retrieval sub-policy looks like and how depth-heterogeneity should be exploited during training
- [[auctus-systems-and-ops]] — Auctus deploys research-agent pipelines for clients; training quality of the underlying RAG agents (informed by this paper) is a capability floor for any such deliverable
- [[agentic-rl-training]] — fourth axis: curriculum sampling via trajectory depth heterogeneity; orthogonal to LiteResearcher (environment), Role-Agent (self-generated process rewards), and ACEvo (co-evolved training distribution)
- [[search-depth-curriculum]] — the concept this paper establishes; CuSearch is the founding source
