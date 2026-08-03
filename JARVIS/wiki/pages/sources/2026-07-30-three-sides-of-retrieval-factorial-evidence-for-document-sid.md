---
title: "Three Sides of Retrieval: Factorial Evidence for Document-Side, Query-Side, and Answer-Side Complementarity in RAG"
type: source
created: 2026-07-30
last_updated: 2026-07-30
source_id: 2026-07-30-three-sides-of-retrieval-factorial-evidence-for-document-sid
raw: raw/web/2026-07-30-three-sides-of-retrieval-factorial-evidence-for-document-sid.md
author: unknown
published: 2026
url: https://arxiv.org/abs/2607.24781
sources: []
tags: [rag, retrieval, document-structure, jarvis, auctus]
status: draft
---

# Three Sides of Retrieval: Factorial Evidence for Document-Side, Query-Side, and Answer-Side Complementarity in RAG

arXiv:2607.24781 (cs.AI). Auto-clipped 2026-07-30. Abstract only — full paper not clipped. Author(s) not in clip.

## Summary

A factorial experiment across 1,280 conditions on 8 enterprise documents (5 to 195 pages) studies whether document-side, query-side, and answer-side RAG enhancements interact or cancel. The paper introduces **ToC-guided page retrieval**: headings are inferred from visual formatting without any LLM calls, embedded as a parallel index alongside body text, and used to retrieve full page sections (not sub-chunks within matched sections). This contrasts with prior heading-based retrieval (Jeong et al., 2025) which requires multiple LLM calls per document and returns sub-chunks. The main contribution is both methodological (a zero-LLM-cost structural retrieval algorithm) and empirical (first factorial evidence that all three RAG enhancement dimensions are complementary).

## Key claims

- **load-bearing** ToC-guided page retrieval is a significant main effect on answer quality across 1,280 experimental conditions (d = +0.41, p = 0.031), with the largest gains in completeness (+0.40) and usefulness (+0.40). Abstract only — experimental setup involves 8 enterprise documents (5–195 pages).
- Combined with answer-side verification, ToC outperforms query-side decomposition + verification (d = +0.32, p = 0.036) — framed as evidence that the document-side structural intervention is complementary to (and here stronger than) the query-side one.
- ToC contributes 20% of citations despite adding only 2.9 pages per query — high citation density relative to the volume of pages added.
- Gains are directionally larger on longer documents (up to +1.50 on 118-page documents), though this trend does not reach significance with 8 documents. Longer-document generalization unverified at this sample size.
- 480-condition sensitivity analysis finds no significant parameter effects (all p > 0.38) — defaults are near-optimal, no hyperparameter tuning required.
- Factorial evidence that document-side, query-side, and answer-side enhancements are **complementary** — a three-way interaction not previously studied in the RAG literature.

The zero-LLM-cost claim is load-bearing: ToC inference from visual formatting is a deterministic structural parsing step (no LLM calls per document), making this substantially cheaper to deploy than prior heading-based approaches.

## Connections

- [[conversational-memory]] — seventh architecture axis: structural document-side retrieval via zero-LLM-cost ToC inference; complements verbatim chunks, E-mem, embedding norms, GraphRAG, semantic enrichment, multimodal ingestion, and safety-critical design axes already documented there
- [[toc-guided-retrieval]] — concept page for this technique
- [[jarvis]] — JARVIS recall system is the primary application context; ToC-guided parallel heading indexing is a candidate upgrade to the verbatim-chunk + ripgrep + fastembed pipeline for any document corpus with structured headers (wiki source pages, agent briefs)
- [[auctus-systems-and-ops]] — applies to knowledge-intensive Auctus client deliverables on enterprise document corpora (healthcare EHR protocols, RE lease/regulatory documents, energy utility manuals) where document structure encodes meaningful organization
- [[hybrid-retrieval]] — ToC parallel heading index pairs naturally with hybrid lexical-semantic retrieval; heading embeddings are a structural parallel index alongside the body content index
- [[graphrag]] — orthogonal structural approach: entity-relationship graphs for multi-hop traversal vs section hierarchy for structural completeness
