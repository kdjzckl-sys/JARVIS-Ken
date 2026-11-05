---
title: "TraceCAD: Trace-Guided Repair for Agentic CAD Generation"
type: source
created: 2026-11-05
last_updated: 2026-11-05
sources: []
raw: raw/web/2026-11-05-tracecad-trace-guided-repair-for-agentic-cad-generation.md
source_id: 2026-11-05-tracecad-trace-guided-repair-for-agentic-cad-generation
author: unknown
published: unknown
url: https://arxiv.org/abs/2608.03062
tags: [cad-agents, agentic-repair, skill-memory, persistent-state, llm-agents]
status: stub
---

# TraceCAD: Trace-Guided Repair for Agentic CAD Generation

arXiv:2608.03062v2 (cs.AI). Abstract only. Paper #202 in JARVIS cluster. Auctus delivery surface #128. D117 in [[agentic-evaluation]].

## Summary

TraceCAD is a recovery layer for LLM-based CAD agents that generate executable parametric programs. Core problem: existing correction loops lose evidence about satisfied requirements, faulty operations, and prior repairs — so each retry starts nearly blind.

TraceCAD addresses this by maintaining persistent state across all correction turns, linking requested features, modeling steps, failure evidence, and candidate outcomes into a single recoverable trace.

Four mechanisms:

1. **Persistent trace state** — links feature requirements, modeling steps, failure evidence, and candidate repair outcomes across correction attempts
2. **Faulty operation diagnosis** — identifies the likely faulty operations from the trace rather than re-examining the full program
3. **Localized search** — bounded edits within the dependency regions of diagnosed faulty operations (not global regeneration)
4. **Skill memory** — retains successful and failed repair outcomes as reusable experience; initializing on disjoint training models further reduces retries, token cost, and latency

Benchmarks: DeepCAD-derived (200-model ablations, 1K-model comparison). Metrics: IoU, Chamfer distance, Hausdorff distance.

## Key claims

- **load-bearing**: "Removing persistent state nearly halves recovery score; removing localized search more than doubles geometric regression and doubles code-agent invocations." Both are individually necessary — the degradation is not shared between them.
- Initializing the skill store on disjoint training models reduces retries, token cost, and latency — experience transfers across model instances. (One source only — not independently verified.)
- TraceCAD achieves competitive geometric quality on DeepCAD benchmarks (IoU, Chamfer distance, Hausdorff distance).

## Connections

- [[auctus-systems-and-ops]] — agentic repair pattern applicable to Auctus multi-step delivery and correction workflows
- [[jarvis]] — persistent trace state directly relevant to JARVIS correction-loop architecture: keeping feature-satisfaction evidence and failure records across agent retry steps
- [[tracecad]] — the system described in this paper
- [[deepcad]] — the benchmark dataset used for evaluation
- [[persistent-repair-state]] — the core architectural concept TraceCAD instantiates
- [[agentic-evaluation]] — D117 in the agentic evaluation cluster
