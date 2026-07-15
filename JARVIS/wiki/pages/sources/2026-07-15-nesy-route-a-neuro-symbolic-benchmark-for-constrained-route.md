---
title: "NeSy-Route: A Neuro-Symbolic Benchmark for Constrained Route Planning in Remote Sensing"
type: source
created: 2026-07-15
last_updated: 2026-07-15
raw: raw/web/2026-07-15-nesy-route-a-neuro-symbolic-benchmark-for-constrained-route.md
source_id: 2026-07-15-nesy-route-a-neuro-symbolic-benchmark-for-constrained-route
author: unknown
published: unknown
url: https://arxiv.org/abs/2603.16307
sources: []
tags: [ai-evaluation, benchmarking, planning, neuro-symbolic, remote-sensing, mllm]
status: draft
---

# NeSy-Route: A Neuro-Symbolic Benchmark for Constrained Route Planning in Remote Sensing

arXiv preprint, cs.AI (arXiv:2603.16307v2, "Announce Type: replace"). Auto-clipped from arXiv cs.AI feed 2026-07-15. Abstract only — full paper not clipped.

## Summary

NeSy-Route is a large-scale (10,821 tasks) neuro-symbolic benchmark for evaluating MLLM planning capability in remote-sensing satellite imagery. The benchmark addresses a gap in current evaluation: existing benchmarks test perception and reasoning but not planning. NeSy-Route introduces constrained route planning as a task that requires all three capabilities simultaneously.

Automated data generation fuses neural perception (high-fidelity semantic masks of satellite imagery) with symbolic constraint search (heuristic search to find routes with provably optimal solutions). This combination enables scale — 10,821 tasks is nearly 10× the prior largest benchmark — while maintaining correctness guarantees via provably optimal reference solutions.

A three-level hierarchical neuro-symbolic evaluation protocol decomposes agent performance into perception, reasoning, and planning simultaneously, enabling fine-grained failure analysis. An agent can fail on perception while succeeding at constraint reasoning, or fail at planning while perceiving correctly — current conflated benchmarks cannot locate the failure.

## Key claims

- **load-bearing**: "Existing MLLMs show significant deficiencies in perception and planning capabilities" — demonstrated across 10,821 route-planning samples.
- Automated generation with provably optimal solutions eliminates the scale barrier that prevented prior planning benchmarks from covering a broad sample space.
- Three-level hierarchical evaluation (perception → reasoning → planning) treats these as separable failure modes; current benchmarks conflate them.
- Planning capability is a measurable, separable dimension of MLLM competence distinct from reasoning quality or retrieval capability.

Abstract only — no numeric breakdowns in clipping; treat all quantitative claims as preliminary until full paper reviewed.

## Connections

- [[jarvis]] — paper #41 in the JARVIS multi-agent cluster; capability scoping for JARVIS planning agents
- [[auctus-systems-and-ops]] — capability-scoping insight for MLLM planning in client builds
- [[agentic-evaluation]] — NeSy-Route adds MLLM planning capability as a 14th evaluation dimension
- [[neuro-symbolic-planning]] — the methodology underlying benchmark task generation and evaluation
