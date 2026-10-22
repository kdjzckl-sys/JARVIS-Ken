---
title: Observation Budgeting
type: concept
created: 2026-10-19
last_updated: 2026-10-19
sources: [2026-10-19-when-should-agents-check-external-state-budgeting-observatio]
tags: [agent-memory, resource-allocation, observation-cost, prospective-memory]
status: stub
---

# Observation Budgeting

The resource-allocation problem of deciding when and how often an agent should check external state (web, APIs, tool calls) given a fixed episode observation budget.

Formally introduced for LLM agents by arXiv:2609.37125 (BudgetPM). The paper defines it as: given K stored intentions each requiring external state checks, and a shared episode budget of N observations, produce a checking policy that maximizes task quality subject to N.

## The demand-capacity design rule

The central result from BudgetPM:

> "local gating works when capacity covers demand, while future-aware supervision adds value when observations compete across time"

- When N >> expected number of checks triggered by demand: a local gate (approve each check independently based on value-of-information) achieves near-optimal allocation.
- When N < expected demand (scarcity): future-aware scheduling that anticipates competition across time steps outperforms local gating by 1.92–2.58 Set F1 points.

## Application

In JARVIS: the morning brief aggregation loop, which can fire dozens of agent checks in a short window, is the natural scarcity scenario — Sequential-class scheduling is warranted. Single-agent loops with loose cadence (e.g., kenny /markets once daily) are non-competitive — Static-class local gating suffices.

In Auctus client builds: any agent pipeline with a shared third-party API rate limit or per-minute cost cap should model its checking policy explicitly against this formulation before deploying.

## Related

- [[prospective-memory-agents]] — the memory capability this budgeting problem governs
- [[budget-aware-multi-turn-rl]] — orthogonal but complementary: that concept governs total resource spend across turns via RL training; this concept governs which specific observations to take within a fixed observation budget; different resource type, different mechanism
- [[jarvis]] — primary entity
- [[auctus-systems-and-ops]] — Auctus delivery surface #101
- [[conversational-memory]] — 19th axis; the broader memory taxonomy this fits into

# TODO: source needed

Prior work on active sensing, observation scheduling, and sensor management in robotics/control theory predates the LLM formulation — those sources would ground the demand-capacity rule in a richer theoretical context.
