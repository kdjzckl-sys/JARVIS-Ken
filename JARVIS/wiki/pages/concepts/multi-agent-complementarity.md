---
title: Multi-Agent Complementarity
type: concept
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-tree-based-formalization-of-multi-agent-complementarity-in-h]
tags: [multi-agent, human-ai-interaction, aggregation, formal-methods, complementarity]
status: stub
---

# Multi-Agent Complementarity

Complementarity in a Human-AI Interaction (HAI) occurs when the combined system outperforms a benchmark defined by its constituent agents. Two benchmark definitions: best-average (the best single-agent average performance) and pointwise-min (the minimum performance on each instance across agents).

## Formal framework

Introduced by arXiv:2606.04779v3. Ordered agent-role configurations decorate the leaves of rooted planar binary trees; local aggregation rules generate protocol outputs. Arbitrary trees with the same ordered leaves admit output- and complementarity-preserving reparameterizations via path-independent Tamari rotations — except when real-world HAI constraints violate admissibility preservation.

## Established results

- **Linear pooling + regression:** complementarity characterized through residual correction; optimal linear-pooling weights derivable.
- **Selector-based protocols:** cannot achieve complementarity relative to the pointwise-min benchmark, independently of task and loss. This is a hard impossibility — no selector-based aggregation strategy achieves complementarity.
- **Binary classification:** HAIs cannot achieve complementarity under endpoint-monotone losses and the pointwise-min benchmark; analogous obstruction for multiclass cross-entropy.

## Design implication

For any predictive task where complementarity (beating the best single agent) is the goal, the aggregation architecture must pool predictions rather than select among them. Selector-based routing (pick the best agent per instance) is structurally insufficient.

## TODO: source needed

Empirical validation of the framework on real-world HAI deployments.

## Connections

- [[auctus-systems-and-ops]] — directly applicable to Auctus client builds deploying human-AI prediction teams
- [[multi-agent-engineering-design]] — engineering complement; design advice on coordination; this concept supplies the formal impossibility grounding
- [[agentic-evaluation]] — D143 in JARVIS cluster
