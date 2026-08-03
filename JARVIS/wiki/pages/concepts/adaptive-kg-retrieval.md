---
title: Adaptive Knowledge-Graph Retrieval
type: concept
created: 2026-07-30
last_updated: 2026-07-30
sources: [2026-07-30-when-thinking-before-retrieval-hurts-tracebound-diagnostics]
tags: [retrieval, knowledge-graph, adaptive-retrieval, llm-agents, control-problem]
status: stub
---

# Adaptive Knowledge-Graph Retrieval

Retrieval from text-rich knowledge graphs using an adaptive controller loop: the agent searches, inspects entity neighborhoods, revises its action, and stops when evidence is sufficient (ARK-style retrieval). Distinct from single-pass flat-index retrieval (hybrid HNSW + GIN + RRF) and from static graph traversal (community detection in GraphRAG).

## Core design problem

**Founding source (arXiv:2607.24800 — TraceBound)**: adaptive conditioning — adding a compact query profile before retrieval and trace hints after failure symptoms — improves inspectability but **consistently reduces retrieval quality** under open-weight controllers. The failure is not a prompt-formatting problem; it is a control problem: the conditioning changes the controller's action selection policy in ways that hurt retrieval quality overall.

Three failure modes localized by TraceBound trajectory analysis:
1. **Repeated calls** — agent cycles on the same graph query without progress
2. **Zero-result calls** — agent queries regions of the knowledge graph with no matching entities
3. **Misallocated exploration budget** — depth vs breadth tradeoff miscalibrated for the query type

Stricter interaction budgets shorten trajectories without repairing the policy — budget constraints are not a design fix for a broken action selection policy.

## Design implication

"Thinking before retrieval" must be treated as a control problem over action selection, not a prompt-format change. Pre-retrieval conditioning changes the controller's policy in ways that can reduce retrieval quality even when they improve step-level interpretability. Inspectability and retrieval quality are not automatically co-optimized by adding trace hints.

## Related

- [[graphrag]] — KG construction layer; adaptive KG retrieval operates on top of a constructed graph
- [[conversational-memory]] — eighth architecture axis: this failure mode added 2026-07-30
- [[jarvis]] — primary entity; adaptive loop is a candidate upgrade to JARVIS wiki recall
- [[auctus-systems-and-ops]] — deployment context for knowledge-intensive client builds
