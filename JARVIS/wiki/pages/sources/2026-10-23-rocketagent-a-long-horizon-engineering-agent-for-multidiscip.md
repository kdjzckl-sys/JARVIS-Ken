---
title: "RocketAgent: A Long-Horizon Engineering Agent for Multidisciplinary Design of Liquid-Rocket Thrust Chambers"
type: source
created: 2026-10-23
last_updated: 2026-10-23
sources: [2026-10-23-rocketagent-a-long-horizon-engineering-agent-for-multidiscip]
raw: raw/web/2026-10-23-rocketagent-a-long-horizon-engineering-agent-for-multidiscip.md
source_id: 2026-10-23-rocketagent-a-long-horizon-engineering-agent-for-multidiscip
author: unknown
published: 2026-10-23
url: https://arxiv.org/abs/2610.06044
tags: [ai-agents, long-horizon, knowledge-graph, engineering, multi-agent, hierarchical-planning]
status: draft
---

# RocketAgent: A Long-Horizon Engineering Agent for Multidisciplinary Design of Liquid-Rocket Thrust Chambers

arXiv:2610.06044. Auto-clipped 2026-10-23. Abstract only.

## Summary

RocketAgent is an AI agent for preliminary multidisciplinary design of liquid-rocket thrust chambers. A single plan-owning Coding Agent coordinates specialized engineering skills (performance sizing, subsystem optimization, geometry generation, multiphysics assessment). The system uses a provenance-aware knowledge graph for method selection and a typed Design Intermediate Representation (DIR) to maintain shared parameters, artifacts, and decisions across the workflow. Revision-aware checks invalidate stale results and block superseded inputs; consequential changes require engineering approval. Demonstrated in a representative simulation: agent continued from an infeasible cooling-search through an engineer-authorized revision to feasible configuration.

## Key claims

- **load-bearing**: A single plan-owning Coding Agent can coordinate heterogeneous engineering tools and skills across a long-horizon multidisciplinary workflow, sustaining state through infeasible→revision→feasible transitions.
- A provenance-aware knowledge graph supports method selection — tracks which analyses depended on which parameters so revision chains can be correctly invalidated.
- A typed Design Intermediate Representation (DIR) is the shared state substrate: parameters, artifacts, and decisions all typed; revision-aware checks derived from this type graph.
- Revision-aware checks block superseded inputs *before* solver execution — prevents stale computations silently propagating downstream.
- Module-level tests (surrogate predictions, nozzle adaptation) and controlled comparison (two configurations, three scenarios) verified dependency invalidation and superseded-input blocking. (abstract only — no held-out quantitative results cited)

## Quotes

> "A single plan-owning Coding Agent coordinates engineering skills for performance sizing, subsystem optimization, geometry generation, and multiphysics assessment."

> "A provenance-aware knowledge graph supports method selection, while a typed Design Intermediate Representation maintains shared parameters, artifacts, and decisions."

> "Revision-aware checks invalidate affected results and block superseded inputs, with consequential changes subject to engineering approval."

## Relevance to JARVIS

The coordinator + specialist pattern (one plan-owning agent routes to domain tools) maps directly onto JARVIS's chairman-dispatches-to-worker-seat architecture. The typed DIR maps onto the wiki's entity/source graph as shared persistent state. The revision-aware invalidation pattern is unexplored in JARVIS — a latent gap worth watching as JARVIS's agent outputs become interdependent inputs.

## Connections

[[jarvis]], [[rocketagent]], [[hierarchical-planning]], [[long-horizon-terminal-evaluation]], [[graph-engineering]]
