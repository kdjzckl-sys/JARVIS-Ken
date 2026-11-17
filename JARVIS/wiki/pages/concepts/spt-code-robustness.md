---
title: SPT Code Robustness
type: concept
created: 2026-11-16
last_updated: 2026-11-16
sources: [2026-11-16-programmable-distributions-of-semantics-preserving-variants]
tags: [code-agents, evaluation, robustness, semantics-preserving]
status: stub
---

# SPT Code Robustness

Robustness of code agents under semantics-preserving transformations (SPTs) of a repository. An SPT rewrites a codebase into a semantically equivalent form without changing its observable behavior. The agent's task (e.g. resolving a GitHub issue) is identical, but the surrounding code looks different.

The primary finding from arXiv:2608.18389 is a **jagged robustness frontier**: no ranking of models by robustness holds across scaffolds, so robustness is scaffold-dependent rather than model-intrinsic. Resolve rates drop up to 6.7pp across 16 tested model-scaffold configurations; 6 of 16 show statistically significant drops.

Different SPT distributions reveal different fragility axes: sensitivity to routine refactoring vs. sensitivity to misleading code near the fix location.

## Sources

- (2026-11-16-programmable-distributions-of-semantics-preserving-variants) — Founding source (arXiv:2608.18389v2). Introduces VDL and evaluates robustness across 16 model-scaffold configurations on SWE-bench. D147 in [[agentic-evaluation]].

## Connections

- [[vdl-variant-distribution-language]] — VDL is the tool for expressing SPT distributions
- [[agentic-evaluation]] — SPT robustness is a distinct evaluation axis in the cluster
- [[swe-bench]] — primary evaluation surface for SPT robustness measurement
- [[auctus-systems-and-ops]] — coding agent robustness is a design criterion for Auctus builds
- [[jarvis]] — coding agent robustness relevant to JARVIS fleet
