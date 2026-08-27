---
title: Borg Simulator (agent-driven LLM serving simulator)
type: entity
created: 2026-08-26
last_updated: 2026-08-26
sources: [2026-08-26-simthesizer-an-agent-driven-simulation-framework-for-llm-ser]
tags: [llm-serving, simulation, infrastructure, agent-driven-development]
status: stub
---

# Borg Simulator

Research framework introduced in arXiv:2608.24650 (Simthesizer). Borg is the implementation of *agent-driven simulator development* for LLM serving systems.

Two components:
1. **Composable simulator infrastructure** — expresses the complete LLM serving workflow (including control decisions) as a unified dynamic graph.
2. **Synthesizer agent** — a harnessed coding agent that lowers natural-language feature requests onto the composable infrastructure under simulator-specific guardrails and fidelity validation.

Key result: 2.51% average throughput error tracking vLLM (vs. 6.03% for prior simulators); up to 284.96× faster than LLMServingSim2.0 and 23.19× faster than Vidur.

# TODO: source needed for post-abstract details (architecture, evaluation methodology)

## Connections

- [[jarvis]] — infrastructure context for LLM-dependent systems
- [[auctus-systems-and-ops]] — AI infrastructure consulting; agent-driven simulator development as a methodology pattern
- [[llm-serving-simulation]] — the domain this entity lives in

## Sources

- [[2026-08-26-simthesizer-an-agent-driven-simulation-framework-for-llm-ser]] — founding source (abstract only)
