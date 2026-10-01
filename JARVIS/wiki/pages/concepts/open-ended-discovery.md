---
title: Open-Ended Discovery
type: concept
created: 2026-09-04
last_updated: 2026-09-04
sources: [2026-09-04-coral-towards-autonomous-multi-agent-evolution-for-open-ende, 2026-10-01-survival-is-the-only-reward-sustainable-self-training-throug]
tags: [ai-research, discovery, evolutionary-search, open-ended, reward-free]
status: stub
last_updated: 2026-10-01
---

# Open-Ended Discovery

A problem class where progress requires sustained search and knowledge accumulation rather than convergence to a fixed optimal answer. The solution space is open — better solutions exist beyond any fixed horizon, and progress compounds as prior discoveries are reused.

## Characteristics (from CORAL, arXiv:2604.01658)

- No fixed termination criterion — the evaluation target is "best known," not "solved"
- Knowledge accumulation is structural to progress: agents that reuse prior discoveries outperform agents that restart from scratch
- Human-framing bottleneck: query-driven and prompt-driven systems are limited by the questions their operators think to ask (see [[exploration-map-architecture]] for the Nomad finding)
- Evaluation must be independent of the search process — evaluator-agent separation is a design requirement, not an option
- NSL (negative-space learning) is a second realization: environment-mediated selection without any proxy objective achieves sustainable open-ended self-improvement — a different mechanism than CORAL's shared persistent memory, same problem class (arXiv:2601.12310)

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
- [[negative-space-learning]] — second path to open-ended self-improvement: no proxy → no Goodhart gap; founding source arXiv:2601.12310
- [[environment-mediated-selection]] — selection mechanism driving NSL; differential survival as world-altering events; no reward function required

## Connections

- [[auctus-systems-and-ops]] — open-ended discovery framing applies to any Auctus research deliverable without a fixed answer space (market gap scans, lead enrichment loops)
- [[jarvis]] — JARVIS dispatch loops (chairman's daily pass, weekly fleet rollup) are instances of open-ended discovery over the venture state space
- [[agentic-rl-training]] — 11th axis (NSL + environment-mediated selection) is a second existence proof for open-ended self-improvement without a fixed objective alongside CORAL's inference-time evolution
