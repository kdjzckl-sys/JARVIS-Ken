---
title: ScalableRAG
type: entity
created: 2026-10-28
last_updated: 2026-10-28
sources: [2026-10-28-scalablerag-high-quality-rag-with-exact-corpus-operations-at]
tags: [rag, retrieval, corpus-operations, arxiv, cs-ai]
status: stub
---

# ScalableRAG

RAG system from Cohesity (code: https://github.com/cohesity/ScalableRAG) that introduces a persistent typed-set workspace for exact corpus-level operations (counts, intersections, aggregations) at query time. Two variants: Zero-Ingestion (no vector index, no preprocessing) and Limited-Ingestion (lightweight index, million-document scale).

Founding source: arXiv:2607.25135v2. Paper #194 in JARVIS multi-agent cluster. D112 in [[agentic-evaluation]]. Auctus delivery surface #121.

## Sources

- [[2026-10-28-scalablerag-high-quality-rag-with-exact-corpus-operations-at]] — founding source; arXiv:2607.25135v2; abstract only.

## Connections

- [[typed-set-workspace-rag]] — the core architectural pattern this system instantiates.
- [[agentic-evaluation]] — D112; aggregative QA axis.
- [[auctus-systems-and-ops]] — delivery surface #121; exact corpus operations gap in client RAG builds.
- [[jarvis]] — extends JARVIS recall/intent architecture into exact corpus-level operations.
