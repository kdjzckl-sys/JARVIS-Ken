---
title: ATP-Bench
type: entity
created: 2026-08-25
last_updated: 2026-08-25
sources: [2026-08-25-atp-bench-towards-agentic-tool-planning-for-mllm-interleaved]
tags: [benchmark, mllm, tool-planning, multimodal, evaluation]
status: stub
---

# ATP-Bench

Benchmark for evaluating Agentic Tool Planning (ATP) in Multimodal Large Language Models (MLLMs) for interleaved text-and-image generation. Introduced in arXiv:2603.29902v2 (cs.AI). D37 in the JARVIS multi-agent cluster [[agentic-evaluation]] hierarchy. Paper #96 in the JARVIS multi-agent cluster.

- 7,702 QA pairs (including 1,592 VQA) across 8 categories and 25 visual-critical intents
- Human-verified queries and ground truths
- MAM (Multi-Agent MLLM-as-a-Judge) decouples planning quality from execution quality and tool-backend specifics — can evaluate tool-call precision and missed tool-use opportunities without ground-truth references
- Code and data: https://github.com/Qwen-Applications/ATP-Bench

# TODO: source needed
Full paper for quantitative per-model and per-category breakdowns.

## Sources

- (2026-08-25-atp-bench-towards-agentic-tool-planning-for-mllm-interleaved) — founding source

## Connections

- [[mllm-agentic-tool-planning]] — the paradigm this benchmark evaluates
- [[agentic-evaluation]] — D37 in the evaluation hierarchy
- [[mllm-spatial-reasoning]] — adjacent MLLM capability failure thread (D14/D24/D33)
- [[auctus-systems-and-ops]] — Auctus multi-agent pipelines mixing generation and retrieval
- [[jarvis]] — JARVIS dispatch; multi-agent cluster paper #96
