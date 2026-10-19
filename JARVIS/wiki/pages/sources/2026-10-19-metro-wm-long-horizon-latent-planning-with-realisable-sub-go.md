---
title: "Metro-WM: Long-Horizon Latent Planning with Realisable Sub-Goals"
type: source
created: 2026-10-19
last_updated: 2026-10-19
source_id: 2026-10-19-metro-wm-long-horizon-latent-planning-with-realisable-sub-go
raw: raw/web/2026-10-19-metro-wm-long-horizon-latent-planning-with-realisable-sub-go.md
author: unknown
published: 2026-10
url: https://arxiv.org/abs/2609.31868
sources: []
tags: [hierarchical-planning, world-models, jepa, model-predictive-control, deep-research]
status: stub
---

# Metro-WM: Long-Horizon Latent Planning with Realisable Sub-Goals

Abstract-only source. arXiv:2609.31868v2 (cs.AI, Oct 2026). Paper #177 in JARVIS multi-agent cluster. D95 in [[agentic-evaluation]]. Auctus delivery surface #103. 15th axis in [[agentic-rl-training]].

## Summary

Metro-WM addresses a structural failure in hierarchical JEPA (Joint-Embedding Predictive Architecture) world model planners: unconstrained latent sub-goal prediction routinely produces physically unrealisable intermediate states, causing the micro planner to fail at execution. Metro-WM fixes this by replacing sub-goal *generation* with sub-goal *retrieval* from observed experience: a graph is constructed from frames of offline expert demonstrations or random trajectories; planning finds graph routes to the goal and issues retrieved real states as sub-goals. If the micro planner drifts off course, Metro-WM immediately re-plans from the current node.

## Key claims

- **load-bearing**: "Unconstrained latent sub-goal prediction is fundamentally flawed" — a rigorous evaluation shows a leading SOTA macro planner routinely emits physically unrealisable sub-goals.
- Retrieval-based sub-goal selection resolves the unrealisability problem structurally, without retraining the macro planner.
- Graph stitching connects frames from different episodes, enabling routes that outperform an oracle with access to the query's own demonstration.
- 37.33pp improvement in long-horizon success over the next-best hierarchical approach (abstract only — treat as preliminary).
- 10.9× faster inference; 13–56× less offline compute; fewer tuned hyperparameters.
- Robust to execution errors by design: drift triggers immediate re-planning from the current position in the graph.

## Connections

- [[hierarchical-planning]] — founding source for this concept stub; Metro-WM is the primary reference for retrieval-based hierarchical planning
- [[world-models]] — JEPA architecture; graph-of-frames world model for planning; complements [[code-based-world-models]] and [[text-based-world-modeling]]
- [[agentic-rl-training]] — 15th axis: inference-time retrieval-based sub-goal grounding; parallel to axis 8 (CORAL inference-time evolution) and sibling to axis 12 (MDLM world model architecture)
- [[agentic-evaluation]] — D95: rigorous evaluation of SOTA macro planners exposes the unrealisable sub-goal failure mode
- [[jarvis]] — long-horizon hierarchical planning directly applicable to JARVIS multi-step agent dispatches
- [[auctus-systems-and-ops]] — Auctus delivery surface #103: hierarchical planning for long-horizon agentic AI deliverables
