---
title: "Tree-Based Formalization of Multi-Agent Complementarity in Human-AI Interactions"
type: source
created: 2026-11-14
last_updated: 2026-11-14
sources: []
raw: raw/web/2026-11-14-tree-based-formalization-of-multi-agent-complementarity-in-h.md
source_id: 2026-11-14-tree-based-formalization-of-multi-agent-complementarity-in-h
author: unknown
published: unknown
url: https://arxiv.org/abs/2606.04779
tags: [multi-agent, human-ai-interaction, complementarity, aggregation, formal-methods, cs-ai]
status: stub
---

# Tree-Based Formalization of Multi-Agent Complementarity in Human-AI Interactions

arXiv:2606.04779v3, cs.AI. Abstract only.

## Summary

Introduces a tree-based mathematical framework for multi-agent complementarity in Human-AI Interactions (HAIs). Complementarity is defined as an HAI outperforming a benchmark defined by its constituent agents. Prior formalization limited to single-human + single-AI; this paper generalizes to multi-agent configurations. Ordered agent-role configurations decorate the leaves of rooted planar binary trees; local aggregation rules generate protocol outputs evaluated against either a best-average or pointwise-min benchmark. Four main results established: (1) coordinate-system bijection under linear pooling; (2) characterization of complementarity for regression under squared loss via residual correction; (3) impossibility of selector-based complementarity relative to pointwise-min; (4) impossibility of complementarity under endpoint-monotone losses in binary classification.

## Key Claims

- **load-bearing**: "Selector-based protocols cannot achieve complementarity relative to the pointwise-min benchmark, independently of task and loss." A mathematical impossibility result — single-winner selection as the aggregation strategy structurally cannot achieve complementarity regardless of how good the selector is.
- Under linear pooling, every protocol tree provides a bijective coordinate system for the interior of the simplex of global leaf weights; arbitrary trees with the same ordered leaves admit output- and complementarity-preserving reparameterizations via path-independent Tamari rotations (but HAI constraints can violate admissibility preservation between equivalent protocols).
- For regression under squared loss, complementarity is characterized through residual correction and optimal linear-pooling weights are derived.
- In binary classification, HAIs cannot achieve complementarity under endpoint-monotone losses and the pointwise-min benchmark; analogous obstruction for multiclass cross-entropy.
- Framework establishes mathematical foundation for analyzing multi-agent predictive subprocedures within HAIs; first step toward understanding how interaction, aggregation, and real-world constraints affect HAI performance.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #158. For Auctus client builds deploying human-AI teams on predictive tasks (lead scoring, anomaly detection, compliance review, document classification): the impossibility result means that routing decisions to a single best agent structurally cannot achieve complementarity — the aggregation architecture must pool predictions, not select among them; the residual-correction characterization gives the derivation path for optimal linear-pooling weights for regression tasks; the HAI-constraint admissibility finding means real-world deployment constraints can break the mathematical equivalence between protocol formulations that are identical in theory.
- [[multi-agent-complementarity]] — founding source; defines the tree-based formal framework and establishes the four main results.
- [[agentic-evaluation]] — D143 in the JARVIS agentic-evaluation cluster. Paper #233 in JARVIS cluster.
- [[jarvis]]
