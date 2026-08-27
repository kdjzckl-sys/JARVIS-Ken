---
title: MATES-9 Evaluation Scale
type: concept
created: 2026-08-26
last_updated: 2026-08-26
sources: [2026-08-26-strokeguard-a-multi-agent-guided-system-for-prehospital-stro]
tags: [ux-evaluation, multi-agent, clinical-ai, multistep-tasks]
status: stub
---

# MATES-9 Evaluation Scale

An exploratory UX scale for measuring user experience in **multistep AI-guided tasks**. Introduced by the StrokeGuard paper (arXiv:2608.24555) to evaluate a multi-agent prehospital stroke assessment system.

**Result in founding study**: StrokeGuard scored 10.83 points higher than a paper FAST-style form on MATES-9 total score — a 23.8% relative improvement — in a simulated prehospital scenario with non-clinical users.

## What MATES-9 addresses

Standard UX scales (SUS, UMUX-LITE) measure general usability. MATES-9 is designed specifically for tasks where:
- An AI system guides a non-expert user through a structured, multi-step procedure.
- The user must both understand instructions and perform physical actions (e.g., moving a limb, speaking).
- The stakes of the assessment outcome are high (clinical screening).

The "9" likely refers to 9 items; exact item wording is not available from the abstract.

## Methodological note

Described as "exploratory" — validation beyond this single study has not been demonstrated in the abstract. The baseline is a paper form, not another AI system. Treat as a useful construct for framing multi-step AI task UX, not as a validated psychometric instrument at the level of SUS or NASA-TLX.

## Relevance

- **Auctus healthcare builds**: when deploying multi-agent systems that guide non-clinical users through structured clinical or administrative workflows (intake pre-fill, eligibility screening), MATES-9 or an analogous scale is the appropriate evaluation instrument — not general SaaS UX metrics.
- **JARVIS dispatch evaluation**: multistep agent-guided tasks in JARVIS (e.g., goal-runner flows, intake workflows) have the same structure as MATES-9's target domain.

## Related

- [[dual-channel-agent-mechanism]] — the architecture MATES-9 was used to evaluate
- [[agentic-evaluation]] — D38: domain-specific multi-agent UX evaluation
- [[healthcare-front-office]] — Auctus sub-vertical where MATES-9-style evaluation applies
- [[jarvis]] — dispatch / multistep workflow context
- [[auctus-systems-and-ops]] — healthcare delivery surface #25
- [[2026-08-26-strokeguard-a-multi-agent-guided-system-for-prehospital-stro]] — founding source
