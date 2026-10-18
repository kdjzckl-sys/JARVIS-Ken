---
title: "Long-Horizon-Terminal-Bench: Testing the Limits of Agents on Long-Horizon Terminal Tasks with Dense Reward-Based Grading"
type: source
created: 2026-10-15
last_updated: 2026-10-15
raw: raw/web/2026-10-15-long-horizon-terminal-bench-testing-the-limits-of-agents-on.md
source_id: 2026-10-15-long-horizon-terminal-bench-testing-the-limits-of-agents-on
author: unknown
published: 2026-07-11
url: https://arxiv.org/abs/2607.08964
sources: []
tags: [ai-evaluation, benchmarking, long-horizon, terminal-agents, dense-rewards, agentic-evaluation]
status: draft
---

# Long-Horizon-Terminal-Bench: Testing the Limits of Agents on Long-Horizon Terminal Tasks with Dense Reward-Based Grading

arXiv:2607.08964v3 (cs.AI). Abstract only.

## Summary

Introduces Long-Horizon-Terminal-Bench (LH-TB): a terminal benchmark of 46 long-horizon tasks spanning nine categories (experiment reproduction, software engineering, multimodal analysis, interactive games, scientific computing, and others). Each task uses a Terminal-Bench-style setup — reference solution or simulation engine — but is further decomposed into fine-grained graded subtasks. This yields dense intermediate rewards and partial credit, allowing evaluation to capture not just whether an agent reaches the final goal but how far it progresses on open-ended workflows.

Tasks require hundreds of episodes and minutes to hours of execution time, stressing long-horizon planning, long-context management, and iterative debugging — not one-shot problem solving. 15 frontier models were evaluated.

## Key claims

- **load-bearing**: "Even the strongest tested model achieves 15.2% pass@1 at a partial-reward threshold of 0.95 and 10.9% at a perfect-reward threshold of 1.0, while the mean pass rate across models is 4.3% and 1.7% under the two thresholds, respectively."
- Agents consume on average 9.9M tokens per task, ~231 episodes, ~85.3 minutes of execution time per run.
- Dense intermediate rewards and partial credit are the evaluative differentiator — prior terminal benchmarks evaluate only final outcomes, giving sparse reward signals that cannot distinguish how far an agent progressed.
- LH-TB is "more demanding than prior terminal-based benchmarks."
- Failure modes and error patterns are analyzed; benchmark is publicly released.

## Connections

[[auctus-systems-and-ops]], [[jarvis]], [[agentic-evaluation]], [[eval-safety-gap]], [[long-horizon-terminal-evaluation]]
