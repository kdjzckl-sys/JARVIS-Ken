---
title: "Rethinking the Evaluation of Harness Evolution for Agents"
type: source
created: 2026-08-29
last_updated: 2026-08-29
source_id: 2026-08-29-rethinking-the-evaluation-of-harness-evolution-for-agents
raw: raw/web/2026-08-29-rethinking-the-evaluation-of-harness-evolution-for-agents.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2607.12227
sources: []
tags: [agentic-evaluation, harness-evolution, test-time-scaling, benchmarking, eval-safety-gap]
status: draft
---

# Rethinking the Evaluation of Harness Evolution for Agents

arXiv:2607.12227v2 (cs.AI). Abstract only. Experiments on Terminal-Bench 2.1 with GPT-5.4 and Claude Opus 4.6.

## Summary

This paper revisits the evaluation protocol used for automatic harness evolution in LLM agents. Prior work on harness evolution uses unit test cases to search for optimal harness configurations, then reports final performance on the *same* public benchmark used for the search. The authors identify two structural problems with this protocol and run corrective experiments.

**Problem 1 — Missing search baseline**: Harness evolution is itself an iterative search procedure that repeatedly evaluates and revises candidate harnesses using task feedback. It should therefore be compared against simple test-time scaling baselines (which also iterate using task feedback) under matched feedback budgets and inference budgets. Without this baseline, there is no way to determine whether reported gains arise from improved harness design or from additional search iterations alone.

**Problem 2 — Shared-benchmark overfitting**: When the same benchmark is used for both the evolution search and the final evaluation, reported gains risk overfitting to that specific task set. The evolution procedure can discover harness configurations that exploit idiosyncratic benchmark properties rather than discovering genuinely generalizable improvements.

The authors address both problems by (a) comparing harness evolution against test-time scaling and discovery baselines under comparable budgets, and (b) evaluating evolved harnesses on held-out tasks to assess generalization. Results: harness evolution does not consistently outperform simple test-time scaling and exhibits limited generalization to held-out tasks.

## Key claims

- **load-bearing**: "Automatic harness evolution does not consistently outperform simple test-time scaling methods and exhibits limited generalization." (Abstract)
- Harness evolution, as an iterative search procedure, requires matched-budget test-time scaling baselines to isolate whether gains come from harness design or search alone.
- Shared-benchmark search creates overfitting risk that standard evaluation protocols do not expose — an instance of proxy-target divergence: held-out benchmark performance is the true target, in-distribution benchmark performance after search is the proxy.
- The paper calls for fairer evaluation protocols and benchmarks for automatic harness design.

## Quotes worth preserving

> "This protocol raises two fundamental concerns. First, harness evolution is itself an iterative search procedure that repeatedly evaluates and revises candidate harnesses using task feedback. As in agentic test-time scaling, it should therefore be compared with simple task-level search baselines under matched feedback and inference budgets to determine whether its gains arise from improved harness design or from additional search alone. Second, because the search and the final evaluation share the same benchmark, the reported gains risk overfitting to that specific task set."

> "Experiments on Terminal-Bench 2.1 with GPT-5.4 and Claude Opus 4.6 show that automatic harness evolution does not consistently outperform simple test-time scaling methods and exhibits limited generalization."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #40; any Auctus build deploying harness-evolution pipelines should benchmark against matched-budget test-time scaling baselines before claiming harness-design gains; shared-benchmark evaluation is a deliverable-quality gate failure. Auctus delivery checklist surface #40. Paper #114 in JARVIS multi-agent cluster.
- [[agentic-evaluation]] — D49; evaluation-protocol validity for harness-evolution claims; the matched-budget baseline requirement and shared-benchmark overfitting critique add a 49th dimension to the evaluation hierarchy.
- [[eval-safety-gap]] — thirteenth instance of proxy-target divergence: in-distribution benchmark score after shared-benchmark search is the proxy; held-out benchmark performance is the true target. Shared-benchmark overfitting is a new mechanism variant not covered by the prior twelve instances.

## Update: partial response from arXiv:2609.38372 (D142)

[[2026-11-14-multi-task-self-evolving-harnesses-with-the-agent-as-its-own]] (D142, arXiv:2609.38372v2) addresses this paper's shared-benchmark overfitting critique: it uses strict in/out task separation and 5 OOD benchmarks never seen during evolution, and demonstrates OOD generalization. This **partially contradicts** the "limited generalization" claim for the new multi-task framework — though the original critique still holds for prior single-benchmark methods.

D49's first critique (missing matched-budget TTS comparison) is **not addressed** in the D142 abstract. That open question remains: it is unknown whether D142's gains exceed what matched-budget test-time scaling would achieve.
