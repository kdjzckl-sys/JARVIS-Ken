---
title: Typed-Set Workspace RAG
type: concept
created: 2026-10-28
last_updated: 2026-10-28
sources: [2026-10-28-scalablerag-high-quality-rag-with-exact-corpus-operations-at]
tags: [rag, retrieval, corpus-operations, architecture]
status: stub
---

# Typed-Set Workspace RAG

Architectural pattern for RAG systems where an agent builds named document and value sets at query time and composes them through set algebra, typed extraction, aggregation, and diagnostics. Contrasts with: (1) standard retrieval pipelines (locate evidence but cannot perform exact corpus-level operations), and (2) knowledge ingestion systems (support exact operations but at prohibitive preprocessing cost).

Founding source: ScalableRAG, arXiv:2607.25135v2. See [[scalablerag]].

The workspace enables at query time: exact counts across filtered document sets, set intersections over typed entities, aggregations (sum, average, max) over extracted values, and diagnostics on retrieval quality. Zero-ingestion variant requires no preprocessing — not even a vector index.

**Why this matters for RAG evaluation:** standard QA benchmarks (4 tested) don't expose this capability gap — ScalableRAG matches baselines there. Hotels-50/Hotels-350 aggregative benchmarks are where the gap is visible: +36.23pp / +9.3pp over the leading alternative.

## Connections

- [[scalablerag]] — the system that instantiates this pattern with benchmark evidence.
- [[auctus-systems-and-ops]] — exact corpus operations are a structural gap in standard Auctus client RAG pipelines.
- [[jarvis]] — extends JARVIS recall architecture into corpus-level exact operations.
- [[bayesian-rag-evaluation]] — RAT (arXiv:2608.24753) is the evaluation complement: RAT measures what RAG actually does; typed-set workspace is a fix for what it structurally couldn't do.
