---
title: MLLM Spatial Reasoning
type: concept
created: 2026-08-11
last_updated: 2026-08-19
sources: [2026-08-11-lego-puzzles-how-good-are-mllms-at-multi-step-spatial-reason, 2026-08-19-ha-vln-2-0-an-open-benchmark-and-leaderboard-for-human-aware]
tags: [mllm, spatial-reasoning, benchmarking, planning]
status: stub
---

# MLLM Spatial Reasoning

The capability of Multimodal Large Language Models (MLLMs) to understand and reason about spatial relationships — both in elementary (single-step) and multi-step planning contexts.

## Capability ceiling (as of 2026-08-11)

Two independent benchmarks in the wiki document MLLM spatial reasoning failures:

1. **NeSy-Route** (D14 in [[agentic-evaluation]], arXiv:2603.16307): MLLMs show "significant deficiencies in perception and planning capabilities" in constrained geospatial route planning (satellite imagery, 10,821 tasks). No numeric human-gap in the clipping; treat as preliminary.

2. **LEGO-Puzzles** (D24 in [[agentic-evaluation]], arXiv:2503.19990): 29 MLLMs evaluated on tabletop object assembly. **load-bearing**: ≥20% gap from human performance on elementary spatial tasks; planning accuracy drops to 0% as the number of planning steps increases. Human participants solve all planning tasks perfectly. Image generation output format → zero accuracy even for 3-step planning.

The convergence of two independent benchmarks across different spatial domains (geospatial routing and tabletop assembly) indicates the MLLM spatial reasoning deficit is domain-general, not benchmark-specific.

3. **HA-VLN 2.0** (D33 in [[agentic-evaluation]], arXiv:2503.14229): human-aware Vision-and-Language Navigation benchmark with 16,844 socially grounded instructions. **load-bearing**: "sharp performance drops of leading agents under human dynamics and partial observability." Sim-to-real transfer validated via real robot experiments. Extends the spatial deficit finding to dynamic environments: VLN agents fail not only under multi-step constraint (NeSy-Route, LEGO-Puzzles) but also under dynamic human presence, even when goal-reaching is the metric.

Three independent benchmarks across geospatial routing, tabletop assembly, and crowded social navigation now converge on the same finding: MLLM and VLN agent spatial competence degrades under real-world complexity, across different complexity axes (constraint count, dynamic environment, partial observability).

## Connections

- [[agentic-evaluation]] — D14 (NeSy-Route) and D24 (LEGO-Puzzles) are the primary evaluation anchors
- [[neuro-symbolic-planning]] — NeSy-Route's neuro-symbolic methodology for provably-correct spatial benchmark generation
- [[jarvis]] — capability ceiling for any JARVIS agent dispatched on spatial or multi-step sequential planning tasks
- [[auctus-systems-and-ops]] — multi-step workflow sequencing under physical or spatial constraints faces this ceiling
- [[ha-vln]] — founding entity for D33 (HA-VLN 2.0); VLN benchmark adding social-awareness constraints
- [[vision-language-navigation]] — concept hub for the VLN domain; social-awareness gap as the third axis of spatial failure
