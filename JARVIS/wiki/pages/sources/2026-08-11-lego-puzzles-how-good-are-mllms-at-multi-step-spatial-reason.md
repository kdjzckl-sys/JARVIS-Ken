---
title: "LEGO-Puzzles: How Good Are MLLMs at Multi-Step Spatial Reasoning?"
type: source
created: 2026-08-11
last_updated: 2026-08-11
sources: []
raw: raw/web/2026-08-11-lego-puzzles-how-good-are-mllms-at-multi-step-spatial-reason.md
source_id: 2026-08-11-lego-puzzles-how-good-are-mllms-at-multi-step-spatial-reason
author: unknown
published: 2025-03
url: https://arxiv.org/abs/2503.19990
tags: [mllm, spatial-reasoning, benchmarking, planning, ai-evaluation]
status: draft
---

# LEGO-Puzzles: How Good Are MLLMs at Multi-Step Spatial Reasoning?

arXiv:2503.19990v4 (cs.AI), ingested 2026-08-11. Abstract only — full paper not clipped.

Introduces LEGO-Puzzles: a benchmark for evaluating Multimodal Large Language Model (MLLM) spatial reasoning capabilities from basic spatial understanding to multi-step planning. Motivated by the observation that real-world spatial intelligence applications (robotic control, autonomous driving, automated assembly) require sequential multi-step spatial reasoning — a capability largely unexplored in current MLLM evaluation.

## Key claims

- **Two-task benchmark structure**: Elementary set (11 VQA tasks, 1,100 samples covering spatial reasoning skills crucial for LEGO assembly) + Planning set (step-by-step plan generation for assembling a target LEGO structure, with planning horizons up to 8 steps).
- **29 state-of-the-art MLLMs evaluated**, spanning frontier models.
- **Elementary spatial reasoning**: Even the strongest models fall **at least 20% below human performance** on elementary tasks.
- **load-bearing**: Planning accuracy **drops to 0% as the number of planning steps increases** — no current MLLM maintains non-zero planning accuracy at full planning horizon. Human participants solve all planning tasks perfectly.
- **Image generation output format degrades performance further**: switching from multiple-choice to image generation format → zero accuracy even for 3-step planning.
- Conclusion: LEGO-Puzzles "reveals critical limitations in current MLLMs' spatial reasoning capabilities and highlights the need for substantial advances."

## Quotes

> "Even the strongest models struggle with elementary reasoning tasks in LEGO construction, falling at least 20% behind human performance. The planning accuracy also quickly drops to 0% as the number of planning steps increases, whereas our human participants solve all the tasks perfectly."

## Connections

- [[jarvis]] — JARVIS dispatches MLLM-backed agents on structured planning tasks; this benchmark quantifies where the capability floor is
- [[auctus-systems-and-ops]] — any Auctus client build requiring multi-step sequential action planning faces the 0%-at-scale ceiling documented here
- [[agentic-evaluation]] — D24: multi-step spatial planning benchmark; adds the clearest human-gap quantification in the cluster (≥20% elementary, 0% multi-step)
- [[mllm-spatial-reasoning]] — founding source for the concept stub
- [[neuro-symbolic-planning]] — complementary evidence; NeSy-Route (D14) documented MLLM planning deficiency in geospatial constrained routing; LEGO-Puzzles extends this to tabletop object assembly with step-count ablation
