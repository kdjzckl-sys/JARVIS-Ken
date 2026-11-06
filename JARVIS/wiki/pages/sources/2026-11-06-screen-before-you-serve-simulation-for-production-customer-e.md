---
title: "Screen Before You Serve: Simulation for Production Customer Experience AI Agents at 140M Scale"
type: source
created: 2026-11-06
last_updated: 2026-11-06
sources: []
raw: raw/web/2026-11-06-screen-before-you-serve-simulation-for-production-customer-e.md
source_id: 2026-11-06-screen-before-you-serve-simulation-for-production-customer-e
author: Nubank team
published: 2026-11-06
url: https://arxiv.org/abs/2609.30137
tags: [cx-agents, simulation, agentic-evaluation, ab-testing, fintech, production-deployment]
status: draft
---

# Screen Before You Serve: Simulation for Production Customer Experience AI Agents at 140M Scale

arXiv:2609.30137 (cs.AI). Nubank team. Hypothesis-driven simulation workflow for pre-deployment screening of CX AI agents; tested against Nubank's Card Delivery agent and Card Management (Brazil's highest-volume chat-support agent) across 4 deployed versions. Abstract only.

## Summary

Presents the Snowglobe simulator: synthetic customers react to agent responses and simulated tool outputs substitute for production backends, enabling multi-step agentic workflows to run without exposing real customers to agent failures. The core claim is that simulated and production version-level binary evaluator scores show high correlation across deployed versions, making simulation a reliable pre-deployment screening layer. Two live A/B results validate the approach at 140M-user scale: (1) simulation-guided iteration lifted tNPS by 36.69 points; (2) screening >16,000 simulated conversations identified an open-weight model configuration that raised SSR by 8.82 percentage points to the highest level observed at Nubank, with no statistically significant tNPS change.

## Key Claims

- **load-bearing**: "Simulation-guided iteration increased transactional net promoter score (tNPS) by 36.69 points in a live A/B test." Production-confirmed at 140M-user scale.
- **load-bearing**: "The selected model increased self-service rate (SSR) by 8.82 percentage points to the highest level observed at Nubank, with no statistically significant change in tNPS." Simulation correctly identified the superior open-weight configuration from >16,000 simulated conversations.
- Simulated and production version-level binary evaluator scores show high correlation across 4 deployed versions — simulation rank-orders agent versions predictively.
- Regulated-industry framing: CX agents "must detect intent, follow complex operational policies and use tools reliably" — the constraint set that standard academic eval suites do not replicate.
- Synthetic customers + simulated tool outputs enable multi-step workflows without invoking production backends, eliminating customer exposure during development.

## Connections

- [[nubank]] — the organization that developed and deployed the system; study subject.
- [[snowglobe-simulator]] — the specific simulation framework described.
- [[auctus-systems-and-ops]] — Auctus delivery surface #136. D123 in [[agentic-evaluation]]. Paper #210 in JARVIS cluster.
- [[ab-test-simulation]] — production proof point complementing D83's directional-accuracy framing; adds concrete NPS/SSR outcomes at scale.
- [[agentic-evaluation]] — D123: first production CX/regulated-industry deployment study with real business metrics (tNPS, SSR).
- [[jarvis]] — Snowglobe pattern (synthetic personas + tool stubs for pre-deployment agent screening) is the design template for any Auctus client deployment gate.
