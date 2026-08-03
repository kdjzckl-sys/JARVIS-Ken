---
title: ToC-Guided Retrieval
type: concept
created: 2026-07-30
last_updated: 2026-07-30
sources: [2026-07-30-three-sides-of-retrieval-factorial-evidence-for-document-sid]
tags: [rag, retrieval, document-structure, jarvis]
status: stub
---

# ToC-Guided Retrieval

Document-side RAG enhancement that infers document headings from visual formatting (no LLM calls per document), embeds them as a parallel index alongside body text, and retrieves full page sections rather than sub-chunks within matched sections. Contrast with heading-based retrieval (Jeong et al., 2025), which requires multiple LLM calls per document and returns sub-chunks.

**Founding source**: arXiv:2607.24781 (2026-07-30-three-sides-of-retrieval-factorial-evidence-for-document-sid); 1,280-condition factorial experiment on 8 enterprise documents (5–195 pages).

## Key results

- Significant main effect on answer quality: d = +0.41, p = 0.031; largest gains in completeness (+0.40) and usefulness (+0.40). Abstract only.
- Combined with answer-side verification, outperforms query-side decomposition + verification (d = +0.32, p = 0.036).
- 20% citation contribution at only 2.9 pages added per query.
- 480-condition parameter sensitivity analysis: all p > 0.38 — defaults are near-optimal.
- Gains directionally larger on longer documents (up to +1.50 on 118 pages), but trend not significant at n=8 documents.

## Why it matters for JARVIS

JARVIS wiki source pages carry markdown heading structure (`## Key claims`, `## Connections`, `## Summary`, etc.). A parallel heading index would enable structure-aware retrieval — fetching by section label rather than by body content alone. The zero-LLM-cost property makes this cheap to deploy on the full Obsidian vault. Not yet implemented; documented here as a candidate upgrade to the ripgrep + fastembed + RRF pipeline.

## Related

- [[conversational-memory]] — seventh architecture axis in the JARVIS retrieval design document
- [[jarvis]] — primary application entity; candidate upgrade to the wiki recall system
- [[auctus-systems-and-ops]] — enterprise document RAG for Auctus client builds with structured corpora
- [[hybrid-retrieval]] — the ToC parallel heading index pairs naturally with hybrid lexical-semantic retrieval
- [[graphrag]] — orthogonal structural approach: entity graphs vs document section hierarchy
