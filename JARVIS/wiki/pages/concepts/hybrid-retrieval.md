---
title: Hybrid Retrieval
type: concept
created: 2026-07-30
last_updated: 2026-11-14
sources: [2026-11-14-umer-unifying-embedding-and-ranking-via-pair-aware-discrimin, 2026-07-30-multimodal-hybrid-retrieval-augmented-generation-for-scienti, 2026-11-03-from-association-to-causation-improving-retrieval-precision]
tags: [rag, retrieval, llm, jarvis]
status: stub
---

# Hybrid Retrieval

Combining sparse (lexical/keyword) and dense (semantic/embedding) retrieval into a single ranked list, then optionally refining with a cross-encoder reranker. Addresses the core sparse-vs-dense tradeoff: dense retrieval captures semantic similarity but misses exact keyword matches and technical terms; sparse retrieval captures exact matches but misses paraphrases and synonyms.

## Standard architecture

1. **Dense retrieval**: HNSW-based approximate nearest neighbor over document embeddings (semantic similarity).
2. **Sparse retrieval**: BM25 or GIN-based inverted index over document tokens (lexical match).
3. **Fusion**: Reciprocal Rank Fusion (RRF) — merges the two ranked lists without requiring score normalization.
4. **Reranking** (optional): Cross Encoder — a more expensive but higher-precision bi-directional model re-scores the top-K fused candidates to remove retrieval noise.

## Benchmark

Founding source arXiv:2607.24799 (2026-07-30-multimodal-hybrid-retrieval-augmented-generation-for-scienti): HNSW + GIN + RRF + Cross Encoder reranking achieves **157% improvement in retrieval quality over a Naive-RAG baseline** with only 50 ms additional latency, on scientific document QA. This is the strongest retrieval quality benchmark in the wiki.

## Relationship to JARVIS

JARVIS's recall system already uses a hybrid architecture (ripgrep lexical search + fastembed dense embeddings + RRF fusion). This paper provides the concrete benchmark anchor validating the approach — 157% over Naive-RAG at 50 ms latency cost — and adds the Cross Encoder reranking step (not yet in JARVIS's pipeline) as a documented refinement option for higher-precision recall.

## Related

- [[multimodal-rag]] — the ingestion layer that produces text representations of non-text elements for this retrieval pipeline to consume
- [[conversational-memory]] — concept hub; hybrid retrieval is the retrieval-phase implementation pattern complementing verbatim chunks / E-mem / GraphRAG
- [[graphrag]] — orthogonal: GraphRAG builds a knowledge graph and retrieves via graph traversal; hybrid retrieval operates over a flat or lightly structured document index; they address different retrieval failure modes
- [[privacy-preserving-rag]] — adjacent: privacy-preserving RAG sanitizes retrieved content before it enters the LLM context; hybrid retrieval determines what gets retrieved in the first place
- [[causal-retrieval-rag]] — the precision layer above hybrid retrieval; addresses the residual failure mode where docs pass the similarity gate but lack the causal link to the ideal answer (arXiv:2608.21702)
- [[jarvis]] — current hybrid recall architecture; this paper benchmarks the same HNSW + RRF pattern
- [[auctus-systems-and-ops]] — applies to knowledge-intensive Auctus client RAG builds

## Unified MLLM variant (UMER, 2026-11-14)

UMER (arXiv:2608.18504, [[umer]]) extends the separate-system cascade to a single MLLM jointly trained for both embedding and reranking. Rather than a cross-encoder reranker trained independently, UMER's discriminative branch uses Pair-Aware Discriminative Reasoning ([[pair-aware-discriminative-reasoning]]) — both query and candidate are fed together so the model can surface contrastive matching/discrepancy evidence. Mutual distillation transfers pairwise preferences between the embedding and ranking branches during training. Budget-adjustable at inference: embedding retrieval alone (fast) or optional pair-aware reranking (higher precision). Evaluated on MMEB-V2: 65.5/70.6 with Qwen2-VL-2B/7B, +1.4/2.0pp over matched-backbone baselines.
