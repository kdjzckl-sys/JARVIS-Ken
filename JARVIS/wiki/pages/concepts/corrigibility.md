---
title: Corrigibility (AI Safety)
type: concept
created: 2026-08-06
last_updated: 2026-08-06
sources: [2026-08-06-corrigibility-transformation-constructing-goals-that-accept, 2026-09-02-mechanism-design-for-alignment-and-control]
tags: [ai-safety, corrigibility, goal-construction, agentic-systems]
status: stub
---

# Corrigibility (AI Safety)

An AI agent is **corrigible** if it allows changes to its goals requested through designated update channels, permits mid-action overrides by its operator, and does not take actions to prevent its own shutdown or goal modification. The concept identifies a structural problem with learned goals: any agent that has internalized a goal G has an instrumental incentive to preserve G against updates, making safe correction structurally hard.

## The corrigibility transformation (founding source)

arXiv:2510.15395v2 introduces a systematic construction: elicit from the agent a prediction of the reward it would receive *conditional on costlessly blocking updates*, then have it pursue that predicted target **myopically** (one step at a time, no multi-step planning that would incentivize preserving the current goal). The resulting goals are:
- Optimal within the class of corrigible goals (no performance sacrifice)
- Structurally incentivized to allow mid-action overrides
- Structurally disincentivized to attempt deliberate self-modification

Applicable to nearly any goal (the paper claims near-universal applicability); validated empirically in gridworlds and for language models at the prompt level. Abstract only — implementation details not yet in wiki.

## Relation to the agentic safety stack

Three complementary safety paradigms in the wiki:

| Layer | Paradigm | Where safety lives |
|---|---|---|
| Goal level | **Corrigibility transformation** (this concept) | Agent's own objectives don't resist correction |
| Framework layer | [[containment-verification]] | Framework enforces boundary policy independent of model goals |
| Deployment-time | [[conformal-policy-control]] | Probabilistic deviation bounds from a safe reference policy |

Corrigibility and containment verification close different failure paths: a corrigible agent won't *try* to resist correction; containment verification ensures the framework prevents certain actions even if the agent *tries* to take them.

## Application to JARVIS and Auctus

- **JARVIS**: subagents with corrigibility-transformed goals accept correction, shutdown, and goal updates without instrumental resistance — relevant to any agent that is partially trained on Kenneth-specific tasks.
- **Auctus client builds**: long-running agents partially trained on client-specific data face the resistant-goal problem on redeployment or correction; corrigibility transformation is the goal-level design fix.

## Relation to mechanism-design alignment (second source: arXiv:2609.01595)

The mechanism-design framework for alignment (2026-09-02-mechanism-design-for-alignment-and-control) adds a fourth layer: **incentive design** that elicits honest alignment and capability reports before the goal-level and framework-level layers activate. Corrigibility assumes the agent's goal structure is the lever; mechanism design assumes the agent's *reporting* is the lever. Neither subsumes the other — both are needed because an agent with honest reporting can still resist correction if its goals are not corrigible.

## Related

- [[jarvis]] — entity where corrigibility matters for agent fleet governance
- [[auctus-systems-and-ops]] — entity where corrigibility matters for client-facing agent deliverables
- [[containment-verification]] — complementary framework-layer safety
- [[conformal-policy-control]] — complementary deployment-time probabilistic safety
- [[llm-reward-hacking]] — downstream failure mode that corrigible goal construction reduces
- [[mechanism-design-alignment]] — upstream incentive layer; complements corrigibility at the reporting/elicitation level
