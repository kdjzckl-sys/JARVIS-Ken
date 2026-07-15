---
title: Neuro-Symbolic Planning
type: concept
created: 2026-07-15
last_updated: 2026-07-15
sources: [2026-07-15-nesy-route-a-neuro-symbolic-benchmark-for-constrained-route]
tags: [planning, neuro-symbolic, ai-evaluation, benchmarking]
status: stub
---

# Neuro-Symbolic Planning

Hybrid planning paradigm combining neural perception with symbolic constraint reasoning. The neural component handles semantic scene understanding (e.g., satellite imagery → semantic masks); the symbolic component handles constrained search (heuristic search over the semantic space to find routes satisfying declared constraints). The combination enables provably correct task generation at scale — a requirement for principled benchmarking.

## Three-level failure decomposition

The NeSy-Route evaluation protocol surfaces planning as comprising three separable failure modes:

1. **Perception** — does the agent correctly understand the scene's semantic structure? Failure here means the agent's downstream reasoning operates on a wrong world model.
2. **Reasoning** — does the agent apply constraints correctly? Failure here means the agent understands the scene but cannot translate constraints into valid search criteria.
3. **Planning** — does the agent produce an optimal or near-optimal route? Failure here means the agent understands the scene and constraints but cannot find a good solution.

Current MLLM benchmarks conflate these three dimensions into a single accuracy score, masking which capability is actually failing. The hierarchical protocol allows attribution.

## Founding source

[[2026-07-15-nesy-route-a-neuro-symbolic-benchmark-for-constrained-route]] (NeSy-Route, arXiv:2603.16307). 10,821 tasks in remote-sensing satellite imagery. Abstract only; treat findings as preliminary.

## Connections

- [[agentic-evaluation]] — NeSy-Route adds planning capability as a 14th evaluation dimension
- [[jarvis]] — capability scoping for JARVIS research and planning agents; the three-level decomposition is an audit lens for any agent dispatched on structured planning tasks
- [[auctus-systems-and-ops]] — planning capability ceiling for any Auctus client build involving multi-step workflow sequencing under constraints
