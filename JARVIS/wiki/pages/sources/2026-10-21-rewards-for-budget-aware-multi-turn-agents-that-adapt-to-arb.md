---
title: "Rewards for Budget-Aware Multi-Turn Agents That Adapt to Arbitrary Test-Time Constraints"
type: source
created: 2026-10-21
last_updated: 2026-10-21
raw: raw/web/2026-10-21-rewards-for-budget-aware-multi-turn-agents-that-adapt-to-arb.md
source_id: 2026-10-21-rewards-for-budget-aware-multi-turn-agents-that-adapt-to-arb
author: unknown
published: 2026-10-21
url: https://arxiv.org/abs/2610.28409
sources: []
tags: [reinforcement-learning, llm-agents, budget-allocation, reward-shaping, multi-turn]
status: stub
---

# Rewards for Budget-Aware Multi-Turn Agents That Adapt to Arbitrary Test-Time Constraints

arXiv:2610.28409v1 (cs.AI). Abstract only.

## Summary

This paper asks whether LLM agents can learn to allocate an inference budget across multi-turn environment interactions — and which reward formulations best teach that behavior. The baseline setting: an agent is given a stated budget (tokens, API calls, or environment steps) and must maximize task success within it. An external harness can enforce the budget, but the question is whether the agent itself can internalize budget-adaptive behavior through training.

Trained Qwen3.5 models at 4B and 9B on two benchmarks — AppWorld (real-world API-call agent tasks with budgets over tokens, API calls, and environment steps) and BabyAI (gridworld with turn budgets) — using 11 reward objective variants. A separate policy is trained for each environment-resource-type combination, with each policy trained across budget values (not a single fixed budget).

## Key claims

- **load-bearing**: "Training with rewards that penalise overspending substantially improves within-budget success and natural compliance over untrained models and over training on task success alone, with agents learning to adapt their resource use to stated budgets and task difficulty." Gains extend to unseen budgets and, zero-shot, to a shifted task distribution and a new benchmark.
- Reward objectives trade off two outcomes: *within-budget success* (maximizing task completion subject to the budget) vs. *natural compliance* (staying under budget without being forced).
- Sigmoid penalty for overspending most often achieves highest within-budget success at a given budget.
- Fixed negative reward for overspending generally yields the strongest natural compliance.
- Combining penalties for overspend frequency and overspend magnitude gives the smallest average gap to the best method at each budget — the most robust choice across settings.
- A single agent can learn to adapt across budget values without needing a separate policy per budget level.

## Quotes worth preserving

> "A multi-turn agent has to allocate this budget across many environment interactions. An external harness can enforce the budget, but it remains unclear whether the agent itself can learn when and how much to spend."

> "Combining penalties for overspend frequency and magnitude gives the smallest average gap to the best method at each budget."

## Connections

- [[agentic-rl-training]] — 17th axis (budget-reward-shaping training paradigm)
- [[agentic-evaluation]] — D98
- [[budget-aware-multi-turn-rl]] — new concept stub; founding source
- [[observation-budgeting]] — orthogonal; observation-budgeting governs when to check external state given a shared episode observation budget; this paper governs how to distribute a total resource budget across turns via RL training — different resource type, different mechanism
- [[auctus-systems-and-ops]] — Auctus delivery surface #106
- [[jarvis]] — JARVIS agent dispatch fleet; budget-adaptive behavior is directly relevant to token/API-call cost management in overnight loops and multi-step agent pipelines
