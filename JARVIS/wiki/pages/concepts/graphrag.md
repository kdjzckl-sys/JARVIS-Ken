---
title: GraphRAG
type: concept
created: 2026-07-14
last_updated: 2026-07-14
sources: [2026-07-14-ragu-a-multi-step-graphrag-engine-with-a-compact-domain-adap]
tags: [retrieval, knowledge-graph, llm, rag, jarvis, auctus]
status: stub
---

# GraphRAG

Graph Retrieval-Augmented Generation. Enhances LLM generation by retrieving from a structured knowledge graph rather than (or in addition to) a flat vector index. The graph structure captures entity relationships and community structure, enabling retrieval that finds connected evidence across documents — not just nearest-neighbor chunks.

## Core architecture (RAGU variant)

Founding source: [[2026-07-14-ragu-a-multi-step-graphrag-engine-with-a-compact-domain-adap]] (arXiv:2607.11683).

RAGU's pipeline:
1. **Two-stage typed extraction** — entities and relations extracted in separate passes to reduce conflation
2. **DBSCAN deduplication** — density-based clustering merges co-referent entity mentions
3. **LLM summarization** — consolidates cluster members into canonical entity representations
4. **Leiden community detection** — partitions the graph into coherent communities for retrieval

## Key insight: compact extractor is sufficient

The skills required for in-pipeline KG construction (comprehension, extraction, reasoning over context) are **language skills** that grow weakly with model size — unlike factual world knowledge, which scales with parameters. Meno-Lite-0.1 (7B) outperforms Qwen2.5-32B on KG construction (+12.5% relative HM). This has a direct cost implication for any Auctus client build using a GraphRAG pipeline: the in-pipeline extractor does not need to be a frontier model.

## Relationship to other retrieval architectures (see [[conversational-memory]])

| Architecture | Store | Retrieval mechanism | Best for |
|---|---|---|---|
| Verbatim chunks | Raw text segments | Embedding similarity (cosine / BM25) | Factual recall, quote-level fidelity |
| E-mem episodic | Uncompressed agent-held contexts | Local agent reasoning + global orchestration | Multi-agent long-horizon tasks |
| GraphRAG | Entity-relationship knowledge graph | Graph traversal + community retrieval | Multi-hop reasoning, cross-document entity synthesis |

GraphRAG is additive to verbatim-chunk retrieval — graph traversal finds connected evidence (multi-hop), while chunk retrieval finds verbatim-adjacent text. Best deployed together, not as a replacement.

## Applications

- **[[jarvis]]**: RAGU's pip-installable, single-GPU package makes it a viable addition to the JARVIS knowledge graph for structured entity retrieval (agents, entities, decisions as graph nodes)
- **[[auctus-systems-and-ops]]**: knowledge-intensive client deliverables (healthcare admin, RE transaction processing) where documents reference shared entities (patients, properties, regulations) — GraphRAG retrieval surfaces entity-linked evidence a flat index misses; compact-extractor insight reduces pipeline cost

## TODO sources

- Full RAGU paper (arXiv:2607.11683 — abstract only ingested)
- Microsoft GraphRAG (2024) — the prior-art system RAGU improves upon; stub this entity when ingested
- HippoRAG2 — the competing retrieval system compared in the RAGU paper; stub when ingested

## Related

- [[jarvis]] — primary entity this applies to (knowledge retrieval layer)
- [[auctus-systems-and-ops]] — venture for client deliverable applications
- [[conversational-memory]] — parent concept covering all LLM memory architectures
- [[privacy-preserving-rag]] — retrieval-time PII sanitization applies to GraphRAG pipelines as well as chunk-based RAG
- [[dual-helix-governance]] — 3-track Knowledge/Behavior/Skills architecture externalizes knowledge to a persistent graph — structural overlap with GraphRAG knowledge layer
