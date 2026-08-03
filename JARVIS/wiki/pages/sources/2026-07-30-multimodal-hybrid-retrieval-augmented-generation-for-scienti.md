---
title: "Multimodal Hybrid Retrieval-Augmented Generation for Scientific Document Understanding using Open-Source SLMs"
type: source
created: 2026-07-30
last_updated: 2026-07-30
raw: raw/web/2026-07-30-multimodal-hybrid-retrieval-augmented-generation-for-scienti.md
source_id: 2026-07-30-multimodal-hybrid-retrieval-augmented-generation-for-scienti
author: unknown
published: 2026-07
url: https://arxiv.org/abs/2607.24799
sources: []
tags: [rag, retrieval, multimodal, llm, jarvis, auctus]
status: draft
---

# Multimodal Hybrid Retrieval-Augmented Generation for Scientific Document Understanding using Open-Source SLMs

arXiv:2607.24799 (cs.AI, 2026-07-30). Auto-clipped from arXiv cs.AI feed. Abstract only — full paper not clipped. Author(s) not listed in clip.

## Summary

Proposes an Advanced Multimodal RAG system for scientific document understanding using open-source SLMs (Small Language Models). Addresses three documented RAG failure modes: limited context knowledge, the sparse-vs-dense retrieval gap, and retrieval noise.

Architecture:

1. **Multimodal ingestion pipeline** — Qwen2-VL-2B-Instruct (open-source VLM) generates textual summaries of tables and figures at ingestion time, converting non-text elements into searchable indexed text.
2. **Hybrid retrieval** — HNSW-based semantic (dense) search combined with GIN-based lexical (sparse) search, unified via Reciprocal Rank Fusion (RRF), refined with Cross Encoder reranking to minimize retrieval noise.
3. **Query Condenser module** — maintains conversational coherence across multi-turn interactions by condensing prior query context.

Evaluation methodology: ingestion, retrieval, and generation assessed independently (MMLongBench benchmark + BeIR-format synthetic dataset + DeepEval framework).

## Key claims

- **load-bearing**: 157% improvement in retrieval quality over a Naive-RAG baseline, with only 50 ms additional latency — from HNSW + GIN + RRF + Cross Encoder reranking.
- Qwen2-VL-2B-Instruct (2B-parameter open-source VLM) achieves BERTScore results comparable to cloud-based models for scientific document understanding — open-source SLMs are cost-competitive.
- Multimodal ingestion (VLM table/figure summarization) + hybrid retrieval together address three documented RAG failure modes in one architecture.

Note: abstract only. Full per-benchmark scores and ablation details not available from the clip.

## Quotes worth preserving

> "157% improvement in retrieval quality over a Naive-RAG baseline, with only 50 ms additional latency" (abstract)

> "Qwen2-VL-2B-Instruct achieved results comparable to cloud-based models in BERTScore" (abstract)

## Connections

- [[auctus-systems-and-ops]] — Auctus RAG-based client deliverables on knowledge-intensive verticals (healthcare, RE) benefit directly from the multimodal ingestion + hybrid retrieval pattern; 157% retrieval quality gain over Naive-RAG is the strongest retrieval benchmark in the wiki; SLM-competitive-with-cloud finding is actionable for cost-conscious builds
- [[jarvis]] — JARVIS's hybrid recall system (ripgrep + fastembed + RRF) is structurally identical to the retrieval phase documented here; this paper provides the benchmark anchor (157% vs Naive-RAG at 50 ms) and the multimodal ingestion extension (VLM summaries of non-text elements) not yet in the JARVIS stack
- [[conversational-memory]] — adds multimodal ingestion + hybrid lexical-semantic fusion as a 5th distinct architecture dimension alongside verbatim chunks / E-mem / GraphRAG / semantic enrichment
- [[multimodal-rag]] — founding source for this concept stub
- [[hybrid-retrieval]] — founding source for this concept stub; most concrete benchmark for HNSW + GIN + RRF + Cross Encoder fusion (157% over Naive-RAG)
- [[graphrag]] — complementary: GraphRAG handles multi-hop entity-linked retrieval; hybrid retrieval handles lexical-semantic fusion within a flat or lightly structured index; they address different retrieval failure modes
- [[privacy-preserving-rag]] — adjacent: privacy-preserving RAG addresses retrieval-time PII sanitization; this paper addresses retrieval quality and multimodal coverage; both are independent RAG architecture dimensions for Auctus deliverables
