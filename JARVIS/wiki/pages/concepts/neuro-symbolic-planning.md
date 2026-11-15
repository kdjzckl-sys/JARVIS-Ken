---
title: Neuro-Symbolic Planning
type: concept
created: 2026-07-15
last_updated: 2026-11-14
sources: [2026-11-14-synthesizing-human-trajectory-anomalies-an-llm-driven-framew, 2026-07-15-nesy-route-a-neuro-symbolic-benchmark-for-constrained-route, 2026-08-11-lego-puzzles-how-good-are-mllms-at-multi-step-spatial-reason]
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

## Complementary evidence: LEGO-Puzzles (arXiv:2503.19990)

[[2026-08-11-lego-puzzles-how-good-are-mllms-at-multi-step-spatial-reason]] (LEGO-Puzzles, arXiv:2503.19990). 29 MLLMs evaluated on tabletop LEGO assembly planning. Adds numeric quantification that NeSy-Route's abstract-only clipping lacks: ≥20% gap from human performance on elementary spatial tasks; planning accuracy drops to 0% as steps increase. The two benchmarks span different spatial domains (geospatial routing vs. tabletop assembly) — convergence strengthens the domain-generality of the MLLM spatial planning deficit. See [[mllm-spatial-reasoning]] for the combined capability ceiling concept.

## Third application: LLM-driven data synthesis with map-constrained routing (2026-11-14)

arXiv:2606.10314 ([[2026-11-14-synthesizing-human-trajectory-anomalies-an-llm-driven-framew]]) applies the neuro-symbolic decomposition to dataset generation, not evaluation:

- **LLM layer (semantic)** — LLM agents inject behavioral anomalies at the waypoint level (irregular check-ins, skipped routine visits). The LLM reasons about behavioral semantics without map constraints.
- **Symbolic routing layer (physical)** — a map-constrained routing module independently enforces spatial validity for each LLM-modified staypoint pair. The router handles constraint satisfaction; the LLM handles meaning.
- **Noise layer** — a context-aware GPS sensor noise model (parameterized by environment and location) closes the simulation-to-reality gap.

This demonstrates the decomposition pattern holds as a **design principle** beyond evaluation (NeSy-Route, LEGO-Puzzles): whenever a task jointly requires semantic plausibility and physical constraint satisfaction, assigning each to the right layer (LLM vs. symbolic solver) produces a tractable system. See [[human-trajectory-anomaly-synthesis]] for the concept page.

## Connections

- [[agentic-evaluation]] — NeSy-Route adds planning capability as a 14th evaluation dimension (D14); LEGO-Puzzles adds a 24th (D24)
- [[mllm-spatial-reasoning]] — concept hub synthesizing both benchmarks as a domain-general capability ceiling
- [[jarvis]] — capability scoping for JARVIS research and planning agents; the three-level decomposition is an audit lens for any agent dispatched on structured planning tasks
- [[auctus-systems-and-ops]] — planning capability ceiling for any Auctus client build involving multi-step workflow sequencing under constraints
- [[human-trajectory-anomaly-synthesis]] — third application source (data synthesis context)
