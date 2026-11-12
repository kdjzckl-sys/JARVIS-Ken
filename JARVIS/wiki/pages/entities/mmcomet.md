---
title: MMCOMET
type: entity
created: 2026-11-11
last_updated: 2026-11-11
sources: [2026-11-11-mmcomet-a-large-scale-multimodal-commonsense-knowledge-graph]
tags: [dataset, knowledge-graph, multimodal, commonsense-reasoning, vision-language]
status: stub
---

# MMCOMET

Large-scale multimodal commonsense knowledge graph extending [[atomic2020]] (ATOMIC2020) with visual grounding. 900K+ multimodal tuples across 19 relation types (physical, social, eventive knowledge). Built via a hybrid alignment pipeline that associates each commonsense triple with representative images.

Introduces an adaptive knowledge router that dynamically selects whether to use external commonsense knowledge or bypass it, depending on task type (reasoning-intensive vs. perception-dominated).

Founding source: arXiv:2603.01055v3. Paper #220 in JARVIS cluster. Auctus delivery surface #145.

## Connections

- [[atomic2020]] — base text-only knowledge graph that MMCOMET extends
- [[adaptive-knowledge-routing]] — the per-task routing mechanism introduced alongside the dataset
- [[mllm-spatial-reasoning]] — commonsense grounding axis in multimodal reasoning
- [[auctus-systems-and-ops]] — Auctus delivery surface for multimodal knowledge augmentation architecture
- [[jarvis]] — JARVIS cluster paper #220
