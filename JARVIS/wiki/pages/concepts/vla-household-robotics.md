---
title: VLA for Household Robotics
type: concept
created: 2026-11-11
last_updated: 2026-11-11
sources: [2026-11-11-one-policy-for-100-household-tasks-our-solution-for-the-2026]
tags: [robotics, vla, embodied-ai, policy-learning]
status: stub
---

# VLA for Household Robotics

Vision-language-action (VLA) models applied to long-horizon household manipulation tasks. Central design challenge: single-policy generalization — one checkpoint handling dozens to hundreds of distinct task semantics in the same simulator environment.

The pi0.5 architecture (Physical Intelligence / Agilex lineage) is the dominant approach on the [[behavior-challenge]] as of 2025–2026.

**Key tension from BEHAVIOR 2026**: learned VLA policies underperform task-specialized code agents (GPT-6 Astra) on tasks where the action and state space are structured enough for symbolic code-level reasoning — Q 0.108 (learned) vs. 0.639 (Astra) on 14 routed tasks. The 5.9x gap suggests a durable hybrid frontier: use a single policy as the base and route to a code agent where the task graph is tractable.

## Sources

- [[2026-11-11-one-policy-for-100-household-tasks-our-solution-for-the-2026]] — single VLA checkpoint (pi0.5 based) for 100 tasks; Astra code-agent vs. learned-policy capability gap; variance-reduced multi-sample flow matching.

## Connections

[[behavior-challenge]], [[omnigibson]], [[agentic-evaluation]], [[auctus-systems-and-ops]]
