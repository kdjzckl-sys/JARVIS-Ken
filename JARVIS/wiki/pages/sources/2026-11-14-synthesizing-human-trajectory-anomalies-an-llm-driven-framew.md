---
title: "Synthesizing Human Trajectory Anomalies: An LLM-Driven Framework with Map-Constrained Routing and Sensor Noise Simulation"
type: source
created: 2026-11-14
last_updated: 2026-11-14
raw: raw/web/2026-11-14-synthesizing-human-trajectory-anomalies-an-llm-driven-framew.md
source_id: 2026-11-14-synthesizing-human-trajectory-anomalies-an-llm-driven-framew
author: unknown
published: 2026-06 (arXiv:2606.10314v3)
url: https://arxiv.org/abs/2606.10314
tags: [spatial-data-mining, trajectory-generation, llm-data-synthesis, geospatial, anomaly-detection]
status: stub
---

# Synthesizing Human Trajectory Anomalies: An LLM-Driven Framework with Map-Constrained Routing and Sensor Noise Simulation

arXiv:2606.10314v3 (cs.AI, auto-clipped 2026-11-14). Abstract only. Paper #231 in JARVIS cluster. Auctus delivery surface #156.

## Summary

End-to-end generative framework for producing annotated human trajectory anomaly datasets at scale. Ground-truth labeled datasets for trajectory anomaly detection are scarce because anomalous mobility events are rare and privacy regulations restrict large-scale data collection. The framework addresses this by composing three independently designed modules: (1) LLM agents inject semantically meaningful behavioral anomalies (irregular out-of-distribution check-ins, skipped routine visits) at the waypoint level; (2) a map-constrained routing module recalculates the physical paths between LLM-modified staypoints to enforce spatial validity; (3) a context-aware spatial noise model parameterized by environmental and location-specific variables emulates GPS sensor degradation. Output is in CTI & EBI format with annotated anomaly ground truth.

## Key claims

- **load-bearing**: The separation of semantic anomaly injection (LLM agents) from spatial validity enforcement (map-constrained routing) lets each layer be designed independently — LLMs are not asked to satisfy map constraints and the routing module is not asked to invent behavioral semantics. This decomposition is the core design principle.
- LLM agents can generate "semantically meaningful behavioral anomalies" at scale in human mobility trajectories (the specific modeled anomalies: irregular check-ins deviating from baseline distribution, skipped routine visits to expected locations).
- GPS sensor degradation is not uniform — it is parameterized by environmental and location-specific variables. A flat noise model is insufficient to narrow the simulation-to-reality gap; a context-aware model is required.
- Existing human trajectory datasets lack annotated anomaly ground truth; this framework produces one (CTI & EBI format) for downstream benchmarking.

## Connections

- [[auctus-systems-and-ops]] — paper #231 in JARVIS AI cluster; Auctus delivery surface #156
- [[jarvis]] — JARVIS behavioral anomaly detection / subagent monitoring framing (see neuro-symbolic decomposition note below)
- [[mllm-spatial-reasoning]] — LLM agents operate on spatial waypoints; routing module enforces map constraints; extends the design-pattern axis (LLM-semantic + symbolic-physical decomposition)
- [[neuro-symbolic-planning]] — third application source: demonstrates a neuro-symbolic decomposition in a data synthesis context (LLM = semantic behavioral layer; map-constrained router = symbolic spatial constraint layer)
- [[human-trajectory-anomaly-synthesis]] — founding source for this concept stub
