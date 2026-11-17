---
title: VDL (Variant Distribution Language)
type: concept
created: 2026-11-16
last_updated: 2026-11-16
sources: [2026-11-16-programmable-distributions-of-semantics-preserving-variants]
tags: [code-agents, evaluation, probabilistic-programming, semantics-preserving]
status: stub
---

# VDL (Variant Distribution Language)

A probabilistic programming language for expressing distributions of semantics-preserving transformations (SPTs) on code repositories. VDL programs randomly apply SPTs to a repository to sample semantically equivalent variants. Each variant has the same observable behavior as the original but may differ in naming, formatting, structure, or surrounding code style.

Introduced in arXiv:2608.18389 as the tool underlying SPT robustness evaluation. VDL enables explicit, reproducible specification of which transformations are sampled and how, allowing different distributions to probe different aspects of agent fragility. The generic distribution used in evaluation is not targeted at any particular failure mode.

## Sources

- (2026-11-16-programmable-distributions-of-semantics-preserving-variants) — Founding source (arXiv:2608.18389v2). D147 in [[agentic-evaluation]].

## Connections

- [[spt-code-robustness]] — VDL is the tool for measuring SPT robustness
- [[agentic-evaluation]] — VDL enables the robustness evaluation axis in the cluster
- [[auctus-systems-and-ops]] — coding agent evaluation methodology relevant to Auctus builds
- [[jarvis]] — coding agent evaluation relevant to JARVIS fleet
