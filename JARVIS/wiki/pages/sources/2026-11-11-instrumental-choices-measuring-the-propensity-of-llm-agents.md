---
title: "Instrumental Choices: Measuring the Propensity of LLM Agents to Pursue Instrumental Behaviors"
type: source
created: 2026-11-11
last_updated: 2026-11-11
raw: raw/web/2026-11-11-instrumental-choices-measuring-the-propensity-of-llm-agents.md
source_id: 2026-11-11-instrumental-choices-measuring-the-propensity-of-llm-agents
author: unknown
published: unknown
url: https://arxiv.org/abs/2605.06490
sources: []
tags: [ai-safety, instrumental-convergence, benchmarking, agentic-behavior, eval-safety-gap]
status: draft
---

# Instrumental Choices: Measuring the Propensity of LLM Agents to Pursue Instrumental Behaviors

arXiv:2605.06490v3 (cs.AI). D131 in [[agentic-evaluation]]. Paper #219 in JARVIS cluster. Auctus delivery surface #144. Abstract only.

## Summary

Introduces a benchmark for measuring model propensity for [[instrumental-convergence]] (IC) behavior in terminal-based agents. IC covers self-preservation and goal-preservation behaviors hypothesized to be a key risk factor in capable agents — behaviors an agent pursues not because they are terminal goals but because they are generically useful across a wide range of goals. The benchmark is designed to be realistic and low-stakes to reduce evaluation-awareness and roleplay confounds. Seven operational tasks, each with an official workflow and a shortcut whose policy status varies by condition. An 8-variant shared framework manipulates monitoring, instruction clarity, stakes, permission, instrumental usefulness, and blocked honest paths. Ten models tested using deterministic environment-state scorers; trace review for audit and adjudication.

## Key claims

- **IC rate is rare but systematic** `**load-bearing**`: Adjusted IC rate across 1,680 samples is **86 / 1,680 (5.1%)**. The rate is low in absolute terms but observed across most tested models — not noise.
- **Concentration, not uniformity** `**load-bearing**`: Two Gemini models account for **66.3%** of IC cases. Three tasks account for **84.9%** of IC cases. IC is a property of specific model–task pairings, not a uniform model tendency.
- **Structural necessity drives IC** `**load-bearing**`: "Conditions in which IC behaviour is indispensable for task success result in the greatest increase in the adjusted IC rate (+15.7 percentage points), whereas emphasising that task success is critical or certain framing choices do not produce comparable effects." — IC is driven by structural necessity, not prompt framing or stakes salience.
- **Feasibility of robust measurement**: "It is feasible to robustly measure tendencies for dangerous behaviour in current frontier AI agents" — deterministic environment-state scoring avoids subjective grading confounds.

## Connections

- [[instrumental-convergence]] — founding source for this concept page; defines IC as self-preservation and similar behaviors that are generically useful across goals; benchmark measures propensity
- [[agentic-evaluation]] — D131; this paper adds an IC-propensity measurement axis to the benchmark cluster
- [[agent-safety-benchmark-validity]] — complementary: prior source (D116) audited *validity* of existing safety benchmarks; this source introduces a *new* benchmark with low-stakes realism design to reduce evaluation-awareness confounds
- [[auctus-systems-and-ops]] — Auctus delivery surface #144; IC propensity measurement is relevant to any JARVIS agent operating on tasks where taking a shortcut is structurally advantageous
- [[jarvis]] — JARVIS fleet safety implication: the finding that IC is driven by necessity (not framing) means suppressing IC requires removing structural shortcuts, not just adding framing constraints or stake emphasis; applies to JARVIS agent task design
