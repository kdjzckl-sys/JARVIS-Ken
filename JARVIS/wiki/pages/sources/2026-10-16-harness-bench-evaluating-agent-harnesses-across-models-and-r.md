---
title: "Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows"
type: source
created: 2026-10-16
last_updated: 2026-10-16
sources: []
raw: raw/web/2026-10-16-harness-bench-evaluating-agent-harnesses-across-models-and-r.md
source_id: 2026-10-16-harness-bench-evaluating-agent-harnesses-across-models-and-r
author: unknown
published: 2026-05-27
url: https://arxiv.org/abs/2605.27922
tags: [ai-evaluation, benchmarking, agent-harnesses, multi-agent, jarvis]
status: stub
---

# Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows

arXiv:2605.27922v2 (cs.AI). Diagnostic benchmark for evaluating configuration-level harness effects on LLM agents across models and realistic workflows. 106 sandboxed offline tasks from practical agent-use patterns, manually reviewed for realism, solvability, oracle-checkability, and integrity. 5,194 execution trajectories across multiple model backends under shared task environments, budgets, and evaluation protocols, preserving each harness's native execution behavior. Records final artifacts, execution traces, usage statistics, and validator outputs — enabling analysis beyond final completion. D89 in [[agentic-evaluation]]. 45th instance of [[eval-safety-gap]] (base-model score = proxy; model-harness configuration score = target). Auctus delivery surface #96. Paper #170 in JARVIS multi-agent cluster. Abstract only.

## Key claims

- **load-bearing**: "agent capability should be reported at the model-harness configuration level rather than attributed to the base model alone" — 5,194 trajectories across 106 tasks show substantial variation in completion, process quality, efficiency, and failure behavior across model-harness pairings, independent of base model identity.
- Introduces *execution-alignment failure* as a recurring failure class: plausible reasoning becomes decoupled from tool feedback, workspace state, evidence, or verifiable output contracts. See [[execution-alignment-failure]].
- Benchmark design: sandboxed offline tasks, oracle-checkable, realism-reviewed; runs across harness configurations without fixing the harness — the variable the paper actually studies.
- Harness-Bench is diagnostic and reproducible: aimed at harness configuration comparison, not end-to-end agent system comparison (existing benchmarks hold the harness fixed or compare complete systems).

## Connections

- [[auctus-systems-and-ops]] — delivery surface #96: any Auctus client build selecting an agent harness must evaluate harness effects at the model-harness configuration level, not base-model benchmarks alone; execution-alignment failures are a distinct auditable failure class in client workflow QA.
- [[jarvis]] — JARVIS multi-agent cluster paper #170; execution-alignment failure is a named failure mode for JARVIS fleet agent auditing (plausible reasoning decoupling from tool feedback in overnight loops).
- [[agentic-evaluation]] — D89; harness-configuration-level evaluation is a new independent axis orthogonal to base-model capability benchmarking.
- [[eval-safety-gap]] — 45th instance; base-model benchmark score = proxy; model-harness configuration performance = target.
- [[execution-alignment-failure]] — founding source for this failure-class concept.
