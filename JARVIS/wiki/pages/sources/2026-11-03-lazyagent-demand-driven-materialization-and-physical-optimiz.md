---
title: "LazyAgent: Demand-Driven Materialization and Physical Optimization of Agentic Programs"
type: source
created: 2026-11-03
last_updated: 2026-11-03
source_id: 2026-11-03-lazyagent-demand-driven-materialization-and-physical-optimiz
raw: raw/web/2026-11-03-lazyagent-demand-driven-materialization-and-physical-optimiz.md
author: unknown
published: 2026-11-03
url: https://arxiv.org/abs/2609.23058
sources: []
tags: [agent-runtime, demand-driven-execution, workflow-optimization, agentic-systems]
status: stub
---

# LazyAgent: Demand-Driven Materialization and Physical Optimization of Agentic Programs

arXiv:2609.23058v2 (cs.AI). Abstract only.

## Summary

LazyAgent is the first complete formulation of demand-driven execution for agent runtimes. Existing agent runtimes (including LangGraph and standard eager schedulers) execute every ready step as soon as it is available, without asking whether the current request actually needs that step. LazyAgent's rule: run a ready step only if the current request demands it, and keep the demanded set exact as the plan changes. Because demand is derived in one traversal with no model calls, the overhead is minimal (at most 0.43%). The demanded set also serves as a query optimizer — because the full cost is known before execution, LazyAgent can choose among candidate workflows.

## Key claims

- **load-bearing**: Across 303 requests on 154 production workflows, an eager runtime that stops once the goal is met still spends 62.2% of its CPU on work the request never needed.
- LazyAgent saves 51.7% and 52.1% of container time on release gates where a frontier LLM writes patches.
- 12.8% token savings on DataSciBench plans at matched quality; 24.0% dollar savings inside a live LangGraph application, with no losses.
- On production workflows: 42.0% CPU savings; ties exactly where a request needs the whole graph; adds at most 0.43% overhead.
- Projection (a physical operation in the demanded-set framework) saves 80–89% of a shared CI step; the identical eager control saves 0.0%.
- **load-bearing**: "Public agent benchmarks are designed the same way as eager runtimes, so they cannot show this difference." — the entire benchmark ecosystem is blind to runtime efficiency as an evaluation axis.
- When the LLM re-plans after real code failures, LazyAgent solves every solvable goal with 11.7% fewer tokens per goal.

## Quotes worth preserving

> "Neither these runtimes nor their benchmarks distinguish a step that is ready from a step the request needs, and the difference is large."

> "A demanded set derived from the program decides, in one traversal with no model calls, so LazyAgent spends nothing outside the request."

## Connections

- [[jarvis]] — JARVIS's overnight loops and subagent dispatch chain are eager; this runtime formulation directly applies to the scheduling layer. Paper #196 in JARVIS cluster.
- [[auctus-systems-and-ops]] — Auctus builds multi-step agentic workflows for clients; demand-driven execution is a cost-reduction design pattern applicable to every workflow delivery. Auctus delivery surface #123.
- [[demand-driven-agent-execution]] — concept page founded by this source
- [[agentic-evaluation]] — D113: introduces runtime efficiency as an evaluation axis that all current public benchmarks structurally cannot measure
- [[runtime-agent-adaptation]] — adjacent concept; ToolSelf covers what an agent *does during execution*, LazyAgent covers *what gets executed*
