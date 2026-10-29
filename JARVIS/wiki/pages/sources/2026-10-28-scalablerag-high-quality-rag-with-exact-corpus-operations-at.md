---
title: "ScalableRAG: High-Quality RAG with Exact Corpus Operations at Minimal Ingestion Cost"
type: source
source_type: web
raw: raw/web/2026-10-28-scalablerag-high-quality-rag-with-exact-corpus-operations-at.md
source_id: 2026-10-28-scalablerag-high-quality-rag-with-exact-corpus-operations-at
url: https://arxiv.org/abs/2607.25135
author: unknown
published: unknown
created: 2026-10-28
ingest_date: 2026-10-28
tags: [rag, retrieval, corpus-operations, agentic-evaluation, arxiv, cs-ai]
status: stub
---

# ScalableRAG: High-Quality RAG with Exact Corpus Operations at Minimal Ingestion Cost

arXiv:2607.25135v2 (cs.AI). Abstract only.

## Summary

ScalableRAG addresses a structural gap in RAG architectures: standard retrievers locate evidence but cannot perform exact corpus-level operations (counts, intersections, aggregations), while knowledge-graph ingestion systems can but at steep preprocessing cost. The solution is a persistent typed-set workspace where an agent builds named document and value sets at query time and composes them through set algebra, typed extraction, aggregation, and diagnostics. Zero-Ingestion ScalableRAG requires no preprocessing — not even a vector index — yet matches the leading baseline on four conventional QA benchmarks. Code available at https://github.com/cohesity/ScalableRAG.

## Key Claims

- **load-bearing**: On aggregative Hotels-50, ScalableRAG scores 71.74 — 36.23pp above leading baseline (SRAG) and 40.22pp above A-RAG; removing the typed-set workspace drops Hotels-50 to 38.4, isolating the workspace as the mechanism responsible for aggregation performance gains.
- Zero-Ingestion mode (no vector index, no preprocessing) matches four conventional QA benchmark baselines (74.75 vs 74.64 for SRAG), showing that high preprocessing cost is not required for standard QA parity.
- Limited-Ingestion ScalableRAG is the only evaluated system above 80 judge score at 5M documents; 13–16 seconds per question; under 20 minutes ingestion total; at 1M documents scores 84.5 vs A-RAG's 80.0 with 16× lower latency and 0.5% of A-RAG's ingestion time.
- On Hotels-350 (the partition SRAG's own paper reports on), ScalableRAG leads SRAG by 9.3 points.
- Authors claim no evaluated alternative provides all four simultaneously: minimal ingestion, conventional-QA parity, exact corpus operations, million-document viability.

## Connections

- [[auctus-systems-and-ops]] — RAG pipeline design for Auctus client builds; exact corpus operations (counts, aggregations, intersections) are a structural capability gap in standard retrieval pipelines that this workspace pattern closes.
- [[jarvis]] — JARVIS's recall/intent layer uses hybrid retrieval (keyword + semantic RRF); the typed-set workspace pattern extends that into exact corpus-level operations that RRF retrieval structurally cannot support.
- [[scalablerag]] — entity page for this system.
- [[typed-set-workspace-rag]] — concept page for the persistent typed-set workspace architectural pattern.
- [[agentic-evaluation]] — D112 in the evaluation cluster; aggregative QA is an underexplored failure mode in standard RAG evaluation benchmarks.
- [[bayesian-rag-evaluation]] — RAT (arXiv:2608.24753) provides evaluation methodology complementary to this architecture; RAT decomposes RAG performance, ScalableRAG fixes the aggregation gap.
