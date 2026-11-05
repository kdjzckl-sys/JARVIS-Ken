---
title: Trajectory Graph Evaluation
type: concept
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-otap-structure-aware-optimal-transport-for-evaluating-planni]
tags: [agentic-evaluation, trajectory-evaluation, graph-distance, planning]
status: stub
---

# Trajectory Graph Evaluation

Evaluation paradigm that represents agent execution as a dependency graph and computes structural distances between execution graphs and valid-solution graph sets, rather than relying on binary success flags, exact matching, or LLM judges. Addresses the core failure of step-level and outcome-only metrics: valid plans reordered or decomposed differently score as failures under exact matching, and binary success cannot distinguish sound solutions from lucky ones.

Founding source: OTAP (arXiv:2607.17082v3), which instantiates this paradigm via unbalanced fused Gromov-Wasserstein transport.

## TODO: source needed

- Dependency extraction methods (how execution logs become attributed graphs).
- Alternative graph-distance metrics beyond Gromov-Wasserstein.

## Connections

- [[auctus-systems-and-ops]] — evaluation design pattern for open-ended multi-step Auctus client deliverables lacking formal verifiers.
- [[jarvis]] — applicable to multi-agent dispatch chain quality gates.
- [[agentic-evaluation]] — structural graph-distance evaluation axis within [[agentic-evaluation]] cluster.
- [[otap]] — OTAP is the first and founding instantiation of this concept in the wiki.
