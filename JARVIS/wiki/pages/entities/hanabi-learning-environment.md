---
title: Hanabi Learning Environment (HLE)
type: entity
created: 2026-08-06
last_updated: 2026-08-06
sources: [2026-08-06-the-yokai-learning-environment-tracking-beliefs-over-space-a]
tags: [benchmark, cooperative-ai, zero-shot-coordination, multi-agent]
status: stub
---

# Hanabi Learning Environment (HLE)

The dominant benchmark for zero-shot coordination (ZSC) research as of 2025. A cooperative card game in which agents must reason about each other's hidden information to coordinate plays. Design properties: beliefs are tied to fixed hand slots; all hints are truthful by rule. These structural constraints make the ZSC challenge tractable and well-specified, which enabled significant algorithmic progress — but also enabled near-perfect inter-seed cross-play performance by leading methods (High-Entropy IPPO, Other-Play, Off-Belief Learning), saturating the benchmark's ability to track further algorithmic progress.

In the wiki primarily as the saturated predecessor to [[yokai-learning-environment]] (YLE), which introduces harder epistemic requirements (moving cards, ambiguous hints, termination inference) to continue tracking ZSC progress. See arXiv:2508.12480 for the saturation evidence and the YLE introduction.

## Connections

- [[yokai-learning-environment]] — the YLE paper introduces YLE as HLE's successor precisely because HLE is saturated
- [[agentic-evaluation]] — HLE saturation is the motivating finding for the ZSC benchmark generalizability dimension (D20)
- [[benchmark-contamination]] — HLE is the benchmark against which optimization pressure decoupled scores from general ZSC capability
- [[jarvis]] — multi-agent cluster; paper #64 context
- [[auctus-systems-and-ops]] — context for benchmark generalizability in Auctus evaluation design
