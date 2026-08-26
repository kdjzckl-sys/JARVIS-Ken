---
title: "ATP-Bench: Towards Agentic Tool Planning for MLLM Interleaved Generation"
type: source
created: 2026-08-25
last_updated: 2026-08-25
sources: []
tags: [agentic-evaluation, mllm, tool-planning, benchmarking, multimodal]
status: stub
raw: raw/web/2026-08-25-atp-bench-towards-agentic-tool-planning-for-mllm-interleaved.md
source_id: 2026-08-25-atp-bench-towards-agentic-tool-planning-for-mllm-interleaved
author: unknown
published: unknown
url: https://arxiv.org/abs/2603.29902
---

# ATP-Bench: Towards Agentic Tool Planning for MLLM Interleaved Generation

arXiv:2603.29902v2 (cs.AI). Abstract only. Paper #96 in JARVIS multi-agent cluster.

Benchmark for Agentic Tool Planning (ATP) — the capacity of a Multimodal LLM to act as a central controller autonomously deciding when, where, and which tools to invoke to produce interleaved text-and-image responses for visual-critical queries. The paper argues that current paradigms treat image generation and retrieval augmentation as mutually exclusive paths, failing to unify factuality with creativity. ATP is framed as the next milestone.

## Key claims

- **load-bearing**: "models struggle with coherent interleaved planning and exhibit significant variations in tool-use behavior" — 10 SOTA MLLMs evaluated, all with substantial room for improvement.
- ATP-Bench: 7,702 QA pairs (including 1,592 VQA) across 8 categories and 25 visual-critical intents; human-verified queries and ground truths.
- MAM (Multi-Agent MLLM-as-a-Judge): multi-agent evaluation system that evaluates tool-call precision, identifies missed tool-use opportunities, and assesses overall response quality without requiring ground-truth references. Designed to be independent of end-to-end execution and changing tool backends — the methodological contribution that decouples planning quality from execution quality.
- Code and data: https://github.com/Qwen-Applications/ATP-Bench

## Connections

- [[atp-bench]] — the benchmark entity introduced by this paper
- [[mllm-agentic-tool-planning]] — concept hub for the ATP paradigm
- [[agentic-evaluation]] — D37 in the JARVIS multi-agent cluster evaluation hierarchy
- [[mllm-spatial-reasoning]] — adjacent MLLM capability failure cluster (D14 NeSy-Route + D24 LEGO-Puzzles + D33 HA-VLN); tool-planning failure is an orthogonal MLLM capability ceiling in the generation domain
- [[jarvis]] — JARVIS dispatcher; dispatch chains requiring interleaved tool selection over generation and retrieval modes
- [[auctus-systems-and-ops]] — Auctus multi-agent pipelines mixing generation and retrieval tools are in scope for ATP-class planning failures
