---
title: OTAP
type: entity
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-otap-structure-aware-optimal-transport-for-evaluating-planni]
tags: [agentic-evaluation, trajectory-evaluation, optimal-transport]
status: stub
---

# OTAP (Optimal Transport for Agentic Planning)

Trajectory evaluation metric. Reframes agent trajectory assessment as an optimal transport distance between the agent's execution graph and a set of valid solution graphs, instantiated via unbalanced fused Gromov-Wasserstein transport over attributed dependency graphs. Unbalanced marginals handle missing/hallucinated steps without forcing a full match. Founding source: arXiv:2607.17082v3.

## Sources

- 2026-11-05-otap-structure-aware-optimal-transport-for-evaluating-planni: founding source (arXiv:2607.17082v3). Abstract only.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #126; design pattern for client QA on open-ended multi-step workflows without a formal verifier.
- [[jarvis]] — applicable to overnight loop and dispatch chain evaluation where valid step orderings vary.
- [[agentic-evaluation]] — D115.
- [[trajectory-graph-evaluation]] — OTAP is the founding instantiation of this concept.
