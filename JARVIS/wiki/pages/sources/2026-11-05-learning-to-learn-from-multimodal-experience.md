---
title: "Learning to Learn from Multimodal Experience (AutoMMemo)"
type: source
created: 2026-11-05
last_updated: 2026-11-05
source_id: 2026-11-05-learning-to-learn-from-multimodal-experience
raw: raw/web/2026-11-05-learning-to-learn-from-multimodal-experience.md
author: unknown (GitHub: XingYuSSS)
published: 2026
url: https://arxiv.org/abs/2605.16857
sources: []
tags: [llm-agents, memory, multimodal, experience-driven, program-search]
status: stub
---

# Learning to Learn from Multimodal Experience (AutoMMemo)

arXiv:2605.16857v2. Framework for enabling multimodal agents to automatically design their own memory mechanisms for learning from experience. Code: https://github.com/XingYuSSS/AutoMMemo. Abstract only.

## Summary

Multimodal agents in real-world-like environments generate rich trajectories spanning perception, reasoning, and action. The challenge: how to transform these raw multimodal trajectories into reusable experience that improves future performance. Prior experience-driven learning methods are mostly textual and rely on manually designed memory schemas — a poor fit for multimodal data that spans heterogeneous signals across modalities, temporal scales, and abstraction levels.

AutoMMemo's answer: represent each memory mechanism as an **executable memo program** — code that defines how past episodes are stored, organized, and retrieved. Discover effective memo programs through three iterative steps: (1) update-then-retrieve evaluation, (2) reflection-guided mutation, (3) budget-aware tree search.

## Key claims

- **load-bearing**: "Existing experience-driven learning methods are mostly developed in textual settings and typically rely on manually designed memory schemas, making them less effective for multimodal experience that requires composing heterogeneous signals across modalities, temporal scales, and abstraction levels." — the manual-schema failure mode is the motivation for search-based design.
- AutoMMemo consistently improves agent performance over no-memory agents and fixed memory baselines (uncited in source — abstract-level claim; no numerical results in clip).
- Maintains reasonable token and interaction costs (uncited in source).
- Transfer analysis confirms learned memory designs capture reusable experience structures and progressively refine retrieval relevance (abstract only — mechanism claimed, not numerically detailed in clip).
- Benchmarks: GUI/Web navigation + multimodal visual reasoning.

## Quotes

> "These results highlight adaptive memory design as a key optimization target for multimodal experience-driven learning."

## Connections

- [[jarvis]] — primary architectural relevance: JARVIS fleet operates on fixed memory schemas; AutoMMemo's program-search approach is the design direction for per-domain memory optimization in multimodal subagents
- [[auctus-systems-and-ops]] — Auctus delivery surface #131: for client builds deploying multimodal agents over rich operational data (screenshots, tables, diagrams), adaptive memo-program search resolves the fixed-schema bottleneck
- [[autommemo]] — entity stub for the framework itself
- [[conversational-memory]] — 21st axis: adaptive memory design via executable memo-program search
- [[programmatic-memory-agents]] — multimodal extension of the programmatic memory paradigm (PRO-LONG, axis 18)
- [[multimodal-rag]] — multimodal context; retrieval from multimodal trajectories is the operational target
