---
title: BEHAVIOR Challenge
type: entity
created: 2026-11-11
last_updated: 2026-11-11
sources: [2026-11-11-one-policy-for-100-household-tasks-our-solution-for-the-2026]
tags: [robotics, benchmark, embodied-ai, household-tasks]
status: stub
---

# BEHAVIOR Challenge

Embodied AI benchmark challenge for long-horizon household task completion in the [[omnigibson]] simulator. Evaluation metric: Q (task-completion quality score, range 0–1). The 2025 edition covered 50 tasks; the 2026 edition expanded to 100 tasks.

Dominant approach as of 2026: single-policy VLA (vision-language-action) models trained on large demonstration datasets (see [[vla-household-robotics]]). Hybrid routing — where structured tasks are delegated to a code agent rather than the learned policy — is an emerging tactic; the 2026 9th-place team routed 14 tasks to GPT-6 Astra (Q 0.639 vs. 0.108 for the learned policy on those tasks).

## Sources

- [[2026-11-11-one-policy-for-100-household-tasks-our-solution-for-the-2026]] — 9th-place solution (top independent team); single VLA checkpoint for all 100 tasks; GPT-6 Astra agent routes 14 specialized tasks (Q 0.639 vs. 0.108 for learned policy); overall public submission 0.446 Q, 27.3% full-task success.

## Connections

[[omnigibson]], [[vla-household-robotics]], [[agentic-evaluation]], [[auctus-systems-and-ops]]
