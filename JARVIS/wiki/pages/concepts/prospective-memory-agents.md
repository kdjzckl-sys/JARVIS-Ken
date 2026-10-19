---
title: Prospective Memory in Agents
type: concept
created: 2026-10-19
last_updated: 2026-10-19
sources: [2026-10-19-when-should-agents-check-external-state-budgeting-observatio]
tags: [agent-memory, prospective-memory, intention-retention]
status: stub
---

# Prospective Memory in Agents

The capacity of an agent to retain an intention tied to a future condition — e.g., "when the pipeline has 10+ verified leads, summarize and notify Kenneth" — without continuously checking whether that condition holds.

The core problem: **the stored intention does not reveal whether the triggering condition currently holds**. Checking requires external state access (web, API, tool call), which costs time, tokens, and money. Without a budget, naive agents either over-check (polling on every tick) or under-check (only when reminded), both wasteful.

## Observation-budget formulation

arXiv:2609.37125 (BudgetPM) introduces the first resource-allocation formulation for this problem: given a shared episode budget of N observations, how should an agent allocate checks across its stored intentions across time?

Two policy classes:
- **Local gating** (BudgetPM-Static): approve a check if local value-of-information estimate justifies the budget cost. Works when capacity covers demand.
- **Future-aware scheduling** (BudgetPM-Sequential): reserve capacity based on expected downstream competition. Works when observations compete across intentions and time steps.

See [[observation-budgeting]] for the resource-allocation formulation and [[conversational-memory]] §19 for how this fits the broader agent memory taxonomy.

## Related

- [[observation-budgeting]] — the resource-allocation problem
- [[jarvis]] — primary entity; JARVIS agent loops instantiate this pattern
- [[auctus-systems-and-ops]] — Auctus delivery surface; client agents that poll external state
- [[conversational-memory]] — 19th axis

# TODO: source needed

Primary papers on prospective memory in cognitive psychology (McDaniel & Einstein, Brandimonte et al.) would ground this in the non-LLM literature. BudgetPM (2026-10-19-when-should-agents-check-external-state-budgeting-observatio) is the only LLM-agent source currently.
