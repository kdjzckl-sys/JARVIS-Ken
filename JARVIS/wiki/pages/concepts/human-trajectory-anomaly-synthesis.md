---
title: Human Trajectory Anomaly Synthesis
type: concept
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-synthesizing-human-trajectory-anomalies-an-llm-driven-framew]
tags: [spatial-data-mining, trajectory, llm-data-synthesis, anomaly-detection, geospatial]
status: stub
---

# Human Trajectory Anomaly Synthesis

Generating annotated ground-truth datasets of human mobility trajectory anomalies via generative simulation, to overcome the scarcity of real-world labeled anomaly data (rare events + privacy constraints).

## Founding source

arXiv:2606.10314v3 — [[2026-11-14-synthesizing-human-trajectory-anomalies-an-llm-driven-framew]].

## Design pattern: neuro-symbolic decomposition for spatial data synthesis

The founding paper demonstrates a decomposition that maps directly onto the [[neuro-symbolic-planning]] principle:

- **LLM layer (semantic)** — LLM agents inject behavioral anomalies at the staypoint/check-in level: irregular out-of-distribution visits, skipped routine stops. This is a natural-language semantic task; the LLM reasons about what behavioral patterns constitute anomalies without being constrained by map topology.
- **Symbolic routing layer (physical)** — a map-constrained routing module independently recalculates physical paths between LLM-modified staypoints. The router enforces spatial validity (road networks, geographic constraints) without requiring semantic reasoning.
- **Noise layer (simulation-to-reality)** — a context-aware GPS sensor noise model, parameterized by environmental and location-specific variables, closes the simulation-to-reality gap. Flat noise is insufficient.

The decomposition keeps the two hard problems independent: behavioral plausibility (LLM's domain) and spatial correctness (symbolic constraint satisfaction).

## Why ground-truth is scarce

1. Anomalous mobility events are rare in the real world.
2. Large-scale mobility data collection is blocked by privacy regulations and acquisition costs.
3. Most existing trajectory datasets include only normal mobility patterns with no anomaly annotations.

## Connections

- [[neuro-symbolic-planning]] — this paper is an application-domain instance of neuro-symbolic decomposition; the LLM-semantic + symbolic-spatial pattern is structurally identical to the NeSy-Route paradigm
- [[mllm-spatial-reasoning]] — extends the design-pattern axis of this concept page (LLMs used in a spatial context via constraint-separated decomposition)
- [[auctus-systems-and-ops]] — entity link (cs.AI cluster paper; Auctus delivery surface #156)
- [[jarvis]] — behavioral anomaly detection framing; JARVIS behavioral monitoring of subagent traces is structurally analogous

# TODO: source needed
Requires a primary evaluation source measuring anomaly detection accuracy on synthesized datasets to verify the benchmark utility claim.
