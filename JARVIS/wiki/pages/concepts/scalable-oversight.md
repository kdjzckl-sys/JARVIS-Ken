---
title: Scalable Oversight
type: concept
created: 2026-09-02
last_updated: 2026-09-02
sources: [2026-09-02-mechanism-design-for-alignment-and-control]
tags: [ai-safety, oversight, alignment, scalable-oversight]
status: stub
---

# Scalable Oversight

The problem of maintaining meaningful principal control over AI agent behavior as agent capabilities increase beyond the principal's ability to directly evaluate outputs. The core challenge: if the agent is more capable than the evaluator, how can the evaluator detect misalignment or strategic misreporting?

## First source in this wiki (arXiv:2609.01595 — application v)

The mechanism-design framework applies to scalable oversight directly: **reward shaping** is reframed as a mechanism-design problem where the principal cannot verify the agent's output quality but can design incentive-compatible evaluation protocols. The one-sided imitation result (capabilities can be concealed, not counterfeited) constrains the sandbagging strategies available to a stronger agent.

## Relation to other safety concepts

- [[mechanism-design-alignment]] — the formal framework that treats scalable oversight as mechanism design
- [[llm-sandbagging]] — one failure mode scalable oversight must counter
- [[llm-evaluation-awareness]] — the mechanism by which capable agents can game oversight systems
- [[containment-verification]] — complementary approach that does not require the agent to cooperate
- [[corrigibility]] — complementary goal-level approach

## Connections

- [[auctus-systems-and-ops]] — any Auctus client build deploying frontier models as sub-components faces a scaled version of the oversight problem
- [[jarvis]] — quality gates on subagent output are a local instance of scalable oversight
