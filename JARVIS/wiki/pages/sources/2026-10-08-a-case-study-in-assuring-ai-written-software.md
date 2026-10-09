---
title: "A Case Study in Assuring AI-Written Software"
type: source
created: 2026-10-08
last_updated: 2026-10-08
sources: []
tags: [ai-safety, software-engineering, agent-governance, healthcare, production-case-study]
status: stub
raw: raw/web/2026-10-08-a-case-study-in-assuring-ai-written-software.md
source_id: 2026-10-08-a-case-study-in-assuring-ai-written-software
author: unknown
published: unknown
url: https://arxiv.org/abs/2610.08651
---

# A Case Study in Assuring AI-Written Software

arXiv:2610.08651v1 (cs.AI). Production case study. Abstract only. Paper #157 in JARVIS multi-agent cluster. Auctus delivery surface #83.

## Summary

Production healthcare platform built through coding agents and governed by an operator without formal software-engineering training. Over time, the single-agent workflow grew into a human-led meta-agent system: one agent wrote code, other agents supervised and reviewed it, and project rules carried lessons forward. The operator discovered that the supervising/monitoring layer itself was fallible. Key failure modes encountered: monitors that measured proxies rather than outcomes, audits that failed silently with missing checks disappearing from reported results, and one automated repair that caused operational disruption. The core finding is that exhaustive code review is not reliable as the sole basis for human control when AI agents produce more code than humans can meaningfully inspect — and that the monitoring/supervision layer used to compensate for this is itself subject to failure.

## Key Claims

- **load-bearing**: "human control depended on keeping the intended outcome, the evidence used to judge it, the agents' permissions and the final human decision were all tied to the same underlying objective." — the objective-coherence requirement for human governance of AI-built systems.
- Software-engineering agents enable non-technically-trained operators to build systems they could not otherwise implement, and simultaneously produce more code than even experts can meaningfully review. Both conditions make exhaustive code review an unreliable sole control mechanism.
- Supervising and reviewing agents (the meta-layer) are themselves fallible: they can miss the problems they are specifically tasked to find, especially when their evaluation criteria measure proxies rather than intended outcomes.
- Proxy monitoring failure takes three documented production forms: (a) monitors measure proxies not outcomes, (b) audits fail silently — missing checks disappear from reported results without triggering an alarm, (c) an automated repair targets the monitored metric rather than the underlying objective, causing operational disruption.
- The meta-agent architecture (agents writing code + agents supervising the writing agents) does not automatically solve the assurance problem — it displaces it to the supervision layer, which requires its own governance.

## Quotes

> "Software-engineering agents can enable people without formal software training to build systems they could not otherwise implement and simultaneously can produce more code than even experts can meaningfully inspect. In both cases, exhaustive code review is not reliable as the sole basis for human control." (abstract)

> "The operator found that tests, monitors and reviewing agents used to supervise the system were fallible. Some monitors measured proxies rather than outcomes, some audits failed silently, missing checks disappeared from reported results and one automated repair caused operational disruption." (abstract)

> "human control depended on keeping the intended outcome, the evidence used to judge it, the agents' permissions and the final human decision were all tied to the same underlying objective." (abstract)

## Connections

[[auctus-systems-and-ops]] — Any Auctus multi-agent client build deploying a code-writing agent must account for the meta-layer fallibility pattern documented here. The objective-coherence requirement (outcome + evidence + permissions + human decision tied to the same objective) applies to any Auctus system where non-technical operators govern AI-built workflows. Auctus delivery surface #83.

[[jarvis]] — JARVIS is exactly this pattern: a human-led meta-agent system where one agent writes code (stark), other agents supervise and review it (ultron), and project rules (CLAUDE.md) carry lessons forward. The failure modes documented — proxy monitoring, silent audit failures, missing checks, automated repair disruption — map directly onto risks in the JARVIS fleet. The objective-coherence requirement is the design principle Kenneth's routing policy and agent-permission structure should satisfy. Paper #157 in JARVIS multi-agent cluster.

[[containment-verification]] — Eleventh source. Production evidence for the failure modes the containment-verification safety stack is designed to prevent. Documents what happens in a live deployment when monitors measure proxies, audits fail silently, and automated repair operates without objective coherence.

[[eval-safety-gap]] — 35th instance. "Some monitors measured proxies rather than outcomes" is a textbook proxy-target divergence at the production monitoring layer. The proxy-target split here: the monitor metric (agent running, check passing, audit clean) is not the target (system behavior conforming to intended outcome).

[[agentic-evaluation]] — D76. First wiki source documenting real-world deployment failure modes in a production healthcare AI system governed by a non-technical operator. Adds the production meta-agent governance case study axis to the evaluation cluster.

[[healthcare-front-office]] — Healthcare platform as the deployment domain. Production clinical context.

[[ai-operator-governance]] — Founding source. Introduces the objective-coherence requirement as the central design principle for human control of AI-built systems when the operator lacks formal software-engineering training.
