---
title: "One Policy for 100 Household Tasks: Our Solution for the 2026 BEHAVIOR Challenge"
type: source
created: 2026-11-11
last_updated: 2026-11-11
sources: []
raw: raw/web/2026-11-11-one-policy-for-100-household-tasks-our-solution-for-the-2026.md
source_id: 2026-11-11-one-policy-for-100-household-tasks-our-solution-for-the-2026
author: unknown
published: 2026-11-11
url: https://arxiv.org/abs/2611.14432
tags: [robotics, vla, behavior-challenge, household-tasks, cs-ai]
status: stub
---

# One Policy for 100 Household Tasks: Our Solution for the 2026 BEHAVIOR Challenge

arXiv:2611.14432v1. D130 in [[agentic-evaluation]]. Auctus delivery surface #143. Paper #218 in JARVIS cluster.

## Summary

Anonymous team solution paper for the 2026 BEHAVIOR Challenge: 100 long-horizon household tasks in the [[omnigibson]] simulator. Placed 9th on the leaderboard; only independent team in the top 10. Core contribution: a single [[vla-household-robotics|VLA]] (vision-language-action) model — one checkpoint for all 100 tasks — built on their 1st-place 2025 solution (pi0.5 based). Abstract only.

2026 improvements over 2025: (1) extended training (200k steps, ~1 pass over 211M demonstration frames), optimized training parameters, reduced gradient noise via variance-reduced multi-sample flow matching with a noise-vs-compute model; (2) migration from 50 to 100 tasks via semantic stages built from demonstration skill annotations, task/stage embeddings warm-started from similar tasks, 21-dimensional action space matching teleoperation controls; (3) cloud evaluation infrastructure running six simulators on one GPU faster than real time, with provenance, episode diagnostics, and restorable simulator states.

Routing hybrid: 14 tasks were handed to a GPT-6 Astra coding agent controlling the robot through observation and motion tools, starting each episode from a frozen copy of its own practice session on training instances.

## Key claims

- Q rises from 0.260 to 0.371 on the 50 tasks shared with 2025; across all 100 tasks the VLA scores 0.392.
- **load-bearing**: GPT-6 Astra agent achieves mean Q=0.639 on 14 routed tasks vs. 0.108 for the learned VLA policy on those same tasks — 5.9x gap. Public submission included only partial Astra results, scoring 0.446 Q overall with 27.3% full-task success.
- Main 2025 conclusion: model was undertrained; most 2026 engineering went into longer training, not architecture changes.
- Astra is seeded with a frozen practice session from training instances — instance-specific warm-start for a code agent that controls embodied actuation. This is not retrieval-augmented generation; it is a persistent session copy of its own prior runs.

## Connections

[[auctus-systems-and-ops]], [[jarvis]], [[behavior-challenge]], [[omnigibson]], [[vla-household-robotics]], [[agentic-evaluation]]
