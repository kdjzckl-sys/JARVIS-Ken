---
title: Demand-Driven Agent Execution
type: concept
created: 2026-11-03
last_updated: 2026-11-03
sources: [2026-11-03-lazyagent-demand-driven-materialization-and-physical-optimiz]
tags: [agent-runtime, scheduling, workflow-optimization, agentic-systems]
status: stub
---

# Demand-Driven Agent Execution

Execution discipline for agent runtimes in which a ready step runs only if the current request *demands* it — contrasted with eager execution, where every ready step runs as soon as it becomes schedulable regardless of whether the request needs its output.

First formalized by LazyAgent (arXiv:2609.23058, 2026-11-03-lazyagent-demand-driven-materialization-and-physical-optimiz). One source; treat as preliminary until a second confirms.

## The waste problem in eager runtimes

Existing agent runtimes (LangGraph and standard schedulers) are eager: a step fires when its inputs are ready. The implicit assumption is that readiness implies necessity — if a step can run, the request probably needs it. LazyAgent measured this assumption on 154 production workflows across 303 requests: **62.2% of CPU went to work the request never needed**. The gap exists because workflows are authored for the worst case (all steps needed) and served to requests that only need a subset.

## LazyAgent's rule

Compute a *demanded set* — the set of steps the current request actually needs — in one traversal of the program, with no model calls. Run only demanded steps. Update the demanded set exactly as the plan changes mid-execution. This makes the rule:

1. **Exact**: the demanded set is provably correct as the plan evolves; it does not approximate.
2. **Cheap**: one traversal, zero model calls per re-plan.
3. **Optimizer-compatible**: because the full bill is known before execution, demand serves as the basis for choosing among candidate workflows (physical optimization).

## Measured impact (live LangGraph deployment, production CI)

| Surface | Metric | Savings |
|---|---|---|
| Release gate (LLM patches) | Container time | 51.7%–52.1% |
| DataSciBench plans | Tokens | 12.8% |
| Live LangGraph application | Cost ($) | 24.0% |
| Production workflows (154) | CPU | 42.0% |
| Shared CI step (projection) | CI step cost | 80–89% |
| Re-plan after code failures | Tokens per goal | 11.7% |

Overhead: at most 0.43% on production workflows.

## Benchmark blindness

All current public agent benchmarks are designed assuming eager runtimes — they evaluate *correctness* of output but never *efficiency* of execution. They structurally cannot distinguish an eager runtime from a demand-driven one on the same task. LazyAgent's call: "We compose our test programs from their tasks and call on industry to build benchmarks that measure how efficiently agent workflows run."

This is a meta-claim about the eval-safety-gap — the entire current evaluation stack is blind to a 42–62% cost axis. See [[agentic-evaluation]] D113.

## JARVIS relevance

JARVIS's overnight loops, the `bin/loops/*.loop.json` dispatcher, and the subagent fleet all use eager scheduling: every tool call and subagent dispatch fires when ready and JARVIS's orchestrator logic reaches it. The 62.2% waste figure likely applies — JARVIS workflows are authored conservatively (assume all steps may be needed) and served to requests that typically need a subset. A demand-driven runtime layer above the scheduler would reduce per-run token cost without changing outputs.

Not a near-term JARVIS roadmap item (abstract only; no JARVIS-specific implementation tested), but the design direction is direct.

## Related

- [[jarvis]] — entity running eager scheduling across its fleet
- [[auctus-systems-and-ops]] — client workflow builds; demand-driven execution is a delivery-cost design pattern
- [[runtime-agent-adaptation]] — adjacent concept: ToolSelf covers mid-run agent *reconfiguration*; LazyAgent covers *what gets executed at all*
- [[agentic-evaluation]] — D113; benchmark blindness to this axis
- [[automatic-prompt-optimization]] — orthogonal cost lever (prompt efficiency vs execution efficiency)
