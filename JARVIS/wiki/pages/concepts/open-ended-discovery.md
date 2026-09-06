---
title: Open-Ended Discovery
type: concept
created: 2026-09-04
last_updated: 2026-09-04
sources: [2026-09-04-coral-towards-autonomous-multi-agent-evolution-for-open-ende]
tags: [ai-research, discovery, evolutionary-search, open-ended]
status: stub
---

# Open-Ended Discovery

A problem class where progress requires sustained search and knowledge accumulation rather than convergence to a fixed optimal answer. The solution space is open — better solutions exist beyond any fixed horizon, and progress compounds as prior discoveries are reused.

## Characteristics (from CORAL, arXiv:2604.01658)

- No fixed termination criterion — the evaluation target is "best known," not "solved"
- Knowledge accumulation is structural to progress: agents that reuse prior discoveries outperform agents that restart from scratch
- Human-framing bottleneck: query-driven and prompt-driven systems are limited by the questions their operators think to ask (see [[exploration-map-architecture]] for the Nomad finding)
- Evaluation must be independent of the search process — evaluator-agent separation is a design requirement, not an option

## Example tasks

- Kernel engineering optimization (Anthropic task: CORAL improved best known from 1363 to 1103 cycles)
- Mathematical optimization benchmarks
- Algorithmic discovery tasks
- Systems optimization (e.g., compiler/hardware performance)

## Related concepts

- [[autonomous-multi-agent-evolution]] — the CORAL paradigm for solving open-ended discovery problems
- [[exploration-map-architecture]] — Nomad's approach to autonomous exploration as a structured alternative to query-driven research
- [[adversarial-curriculum-design]] — ACEvo's co-evolution of problem distributions as a related open-ended search approach
- [[agentic-evaluation]] — D55 (CORAL results); D46 (Nomad exploration-map architecture)

## Connections

- [[auctus-systems-and-ops]] — open-ended discovery framing applies to any Auctus research deliverable without a fixed answer space (market gap scans, lead enrichment loops)
- [[jarvis]] — JARVIS dispatch loops (chairman's daily pass, weekly fleet rollup) are instances of open-ended discovery over the venture state space
