---
title: MLLM Spatial Reasoning
type: concept
created: 2026-08-11
last_updated: 2026-08-11
sources: [2026-08-11-lego-puzzles-how-good-are-mllms-at-multi-step-spatial-reason]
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

## Connections

- [[agentic-evaluation]] — D14 (NeSy-Route) and D24 (LEGO-Puzzles) are the primary evaluation anchors
- [[neuro-symbolic-planning]] — NeSy-Route's neuro-symbolic methodology for provably-correct spatial benchmark generation
- [[jarvis]] — capability ceiling for any JARVIS agent dispatched on spatial or multi-step sequential planning tasks
- [[auctus-systems-and-ops]] — multi-step workflow sequencing under physical or spatial constraints faces this ceiling
