---
title: "Programmable Distributions of Semantics-Preserving Variants for Evaluating Code Agents"
type: source
created: 2026-11-16
last_updated: 2026-11-16
sources: []
tags: [code-agents, evaluation, swe-bench, robustness, semantics-preserving]
status: stub
raw: raw/web/2026-11-16-programmable-distributions-of-semantics-preserving-variants.md
source_id: 2026-11-16-programmable-distributions-of-semantics-preserving-variants
author: unknown
published: 2026
url: https://arxiv.org/abs/2608.18389
---

# Programmable Distributions of Semantics-Preserving Variants for Evaluating Code Agents

arXiv:2608.18389v2 (cs.AI). Introduces VDL (Variant Distribution Language), a probabilistic programming language for expressing distributions of semantics-preserving transformations (SPTs) on code repositories. D147 in [[agentic-evaluation]]. Auctus delivery surface #162. Paper #237 in JARVIS cluster.

## Summary

Code agents are deployed to fix real software issues, but their reliability under superficial code variations is poorly understood. This paper evaluates two agentic scaffolds (mini-SWE agent and OpenCode), each backed by four frontier models (Claude Opus 4.5, Kimi K2.5, MiniMax M2.5, Qwen 3.6-27B), on SWE-bench Verified and SWE-bench Pro with semantics-preserving variants of the repositories.

VDL defines a distribution over semantically equivalent repository states by specifying which SPTs to apply and how. The generic distribution used in evaluation is not targeted at any particular failure mode; it samples routine refactoring-style changes. Different distributions reveal different aspects of agent fragility (sensitivity to routine refactoring vs. misleading code near a bug fix).

## Key claims

- Resolve rates drop by up to 6.7 percentage points under SPT-rewritten repositories.
- 6 of 16 model-scaffold configurations show statistically significant drops.
- **load-bearing**: "No ranking of models by robustness holds across scaffolds, revealing a jagged robustness frontier." Robustness is scaffold-dependent, not model-intrinsic; a model that is most robust under one scaffold may be least robust under another.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #162; coding agent evaluation surface relevant to Auctus agent builds
- [[jarvis]] — Paper #237 in JARVIS cluster; coding agent robustness relevant to JARVIS fleet
- [[agentic-evaluation]] — D147; extends the cluster with a robustness-under-semantic-variants axis
- [[swe-bench]] — evaluated on SWE-bench Verified and SWE-bench Pro; new robustness data point
- [[spt-code-robustness]] — founding source
- [[vdl-variant-distribution-language]] — founding source
