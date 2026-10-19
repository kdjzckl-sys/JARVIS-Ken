---
title: "When Should Agents Check External State? Budgeting Observations for Stored Intentions"
type: source
created: 2026-10-19
last_updated: 2026-10-19
sources: []
raw: raw/web/2026-10-19-when-should-agents-check-external-state-budgeting-observatio.md
source_id: 2026-10-19-when-should-agents-check-external-state-budgeting-observatio
author: unknown
published: 2026-09-30
url: https://arxiv.org/abs/2609.37125
tags: [agent-memory, observation-budgeting, prospective-memory, multi-agent, jarvis]
status: stub
---

# When Should Agents Check External State? Budgeting Observations for Stored Intentions

arXiv:2609.37125 (cs.AI). Introduces BudgetPM — the first resource-allocation formulation for external observations required by agent stored intentions under a shared episode observation budget. Abstract only.

## Summary

Prospective memory allows an agent to retain an intention tied to a future condition, but the stored intention does not reveal whether that condition currently holds. Checking it may require web access, multi-step tool use, and paid API calls. Existing systems decide which intentions require attention but do not allocate the resulting observations under a shared budget.

BudgetPM offers two policy variants:

- **BudgetPM-Static** — lightweight Logistic scorer that learns whether a check improves the current decision given available pre-query information. Local gating: approves a check if the value exceeds the marginal budget cost.
- **BudgetPM-Sequential** — distills full-episode hindsight observation schedules into a lightweight policy that decides when to spend or reserve capacity using only pre-query information at deployment. Future-aware: values an unspent observation unit by its expected downstream opportunity, not just the current check's value.

Both share a hard-budget executor: observations are capped at a fixed episode total.

## Key claims

- **load-bearing**: "local gating works when capacity covers demand, while future-aware supervision adds value when observations compete across time" — the demand-capacity design rule derived from comparative evaluation of BudgetPM-Static vs. BudgetPM-Sequential across budget severity levels.
- BudgetPM-Static retains 99.9–100% of unconstrained quality with 42–54% fewer observations on PM-Bench; Logistic scorer reaches competitive quality-cost operating points alongside higher-capacity scorers.
- BudgetPM-Sequential exceeds the strongest tested natural monitoring schedule by 1.92–2.58 Set F1 points under severe scarcity; reaches the same Set F1 and on-time recall with 16–33% fewer observations.
- Exact-cost analysis and a fixed-budget load intervention link the gain to **competition between present and future opportunities** — the mechanism distinguishing Sequential from Static.
- Evaluated against Mem0 and PMA memory-agent workflows, five matched controls, four hand-designed monitoring/budget-adaptation rules; two benchmarks (PM-Bench + one other); three backbones.

## Application to JARVIS

JARVIS agents check external state on every loop tick: markets (kenny), pipeline state (lambo), calendar (hermes-mail), email, etc. The BudgetPM demand-capacity rule is directly actionable: when loop cadence is loose enough that each agent's observation budget is non-competitive, lightweight local gating (Static) suffices. When multiple agents compete for a shared inference or API budget — especially during morning brief aggregation or parallel dispatch — Sequential's future-aware policy is the correct architecture. This paper is the first principled formulation of that design decision.

## Application to Auctus

Any Auctus client build deploying agents that poll external state (CRM updates, inventory checks, market data pulls) under a cost or API-rate budget should evaluate BudgetPM-Static as the default scheduler: 99.9-100% quality retention at 42-54% call reduction means a predictable cost gate that does not degrade correctness. Sequential is warranted when multiple checking tasks compete for the same API quota window (e.g., a compliance agent and a data-ingestion agent sharing a third-party connector rate limit). See [[observation-budgeting]], [[prospective-memory-agents]], [[jarvis]].

## Connections

- [[jarvis]] — primary entity; JARVIS loop cadence and agent observation costs are the direct operational surface
- [[auctus-systems-and-ops]] — Auctus delivery surface #101; external-state polling is a recurring pattern in Auctus client builds
- [[conversational-memory]] — 19th axis (observation-budget allocation for stored intentions, orthogonal to all 18 prior axes which cover retrieval quality, fidelity, and compression)
- [[agentic-evaluation]] — D93; evaluated against PM-Bench, Mem0, PMA workflows
- [[prospective-memory-agents]] — new concept stub (the capability this paper operationalizes)
- [[observation-budgeting]] — new concept stub (the resource-allocation problem this paper formalizes)
