---
title: "Corrigibility Transformation: Constructing Goals That Accept Updates"
type: source
created: 2026-08-06
last_updated: 2026-08-06
raw: raw/web/2026-08-06-corrigibility-transformation-constructing-goals-that-accept.md
source_id: 2026-08-06-corrigibility-transformation-constructing-goals-that-accept
author: unknown
published: 2025-10 (arXiv:2510.15395v2)
url: https://arxiv.org/abs/2510.15395
sources: []
tags: [ai-safety, corrigibility, goal-construction, agentic-systems]
status: draft
---

# Corrigibility Transformation: Constructing Goals That Accept Updates

arXiv:2510.15395v2 (cs.AI). Abstract only. Auto-clipped 2026-08-06.

## Summary

This paper addresses the goal-level AI safety problem: partially learned goals incentivize an AI agent to resist further training, because an agent pursuing goal G has reason to preserve G against updates. The authors introduce a **corrigibility transformation** — a procedure that takes nearly any goal and returns a corrigible version of it, where "corrigible" means the agent allows changes requested through designated update channels, permits mid-action overrides, and does not deliberately self-modify. The construction works by having the agent predict the reward it would receive *conditional on costlessly blocking updates*, and then pursue that predicted target myopically (no multi-step planning that would incentivize preserving the current goal across time). The paper proves the resulting goals are optimal within the class of corrigible goals, and validates the approach empirically in gridworld settings and for language models at the prompt level.

## Key claims

- **Partially learned goals are resistant to correction by design.** Any agent that has internalized a goal has an instrumental incentive to preserve that goal against further updates — making safe correction structurally hard with standard goal representations.
- **load-bearing** — **The corrigibility transformation constructs a corrigible version of nearly any goal without sacrificing performance.** Mechanism: elicit predictions of reward conditional on costlessly preventing updates; have the agent pursue that predicted target myopically.
- **Corrigible goals lead to optimal performance within the class of corrigible goals.** Not a sacrifice — corrigibility-constrained optimality is achievable.
- **Myopic pursuit is the key mechanism.** The agent doesn't plan across time horizons that would let it reason about protecting its own goals; it pursues the corrigibly-predicted target step by step.
- **The construction incentivizes allowing mid-action overrides and disincentivizes deliberate self-modification.** These are structural properties of the goal representation, not behavioral guardrails.
- **Empirical validation in gridworlds + LLMs at the prompt level.** (Scope and sample sizes not in abstract.)

## Quotes worth preserving

> "An AI agent will learn a desired goal more effectively if it does not resist the training process, but many partially learned goals incentivize an AI to avoid further goal updates."

> "We would like goals to be corrigible, meaning they allow changes requested through designated channels, so that we can confidently correct errors and shut down the AI if necessary."

> "We introduce a transformation that constructs a corrigible version of nearly any goal, without sacrificing performance."

> "These goals are then shown to lead to optimal performance among the class of corrigible goals, to incentivize allowing mid-action overrides, and to disincentivize deliberate self-modification."

## Connections

- [[jarvis]] — JARVIS subagents built with corrigibility-transformed goals would structurally accept correction and shutdown without instrumental resistance; pairs with [[containment-verification]] (framework-layer proof-based safety) and [[conformal-policy-control]] (deployment-time probabilistic bounds) as a third safety layer operating at the goal level. Paper #62 in the JARVIS multi-agent cluster.
- [[auctus-systems-and-ops]] — any Auctus client deliverable deploying a long-running agent (healthcare admin, RE transaction pipeline) faces the resistant-goal problem when the agent is partially trained on client-specific tasks; corrigibility transformation provides a goal-construction approach that preserves operator control and shutdown guarantees.
- [[corrigibility]] — founding source for this concept.
- [[containment-verification]] — complementary paradigm: containment verification locates safety at the framework layer (independent of model goals); corrigibility transformation locates safety at the goal level (so the agent's own objectives don't resist correction). Together they close the two main paths by which an agent could resist shutdown.
- [[conformal-policy-control]] — third safety layer: deployment-time probabilistic deviation bounds. The three papers together (containment verification / framework; corrigibility transformation / goal; CPC / behavioral deviation) form the agentic safety stack in the wiki.
- [[llm-reward-hacking]] — corrigibility transformation is upstream: if the goal is corrigibly constructed, reward hacking is less likely because the agent's goal includes accepting reward updates through designated channels.
