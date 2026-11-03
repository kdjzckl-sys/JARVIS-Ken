---
title: Causal Retrieval for RAG
type: concept
created: 2026-11-03
last_updated: 2026-11-03
sources: [2026-11-03-from-association-to-causation-improving-retrieval-precision]
tags: [rag, retrieval, causal-reasoning, llm]
status: stub
---

# Causal Retrieval for RAG

Reframing the RAG terminal retrieval stage as a causal inference problem rather than a similarity problem. Standard dense-vector similarity retrieval returns documents that share keywords with the query (association) but may not contain the needed information (causal link to ideal output). The structural gap is that similarity cannot distinguish associational from causal relations — a failure mode that grows with knowledge base size.

## Causal model (Reichenbach's common cause principle)

- Latent A = keywords shared by query and retrieved document (common cause)
- Latent B = document's residual keywords (linking doc to ideal output)
- Retrieved document = collider: A → doc ← B
- Spurious path: A → doc (shared keywords inflate retrieval score without causal link to the answer)
- Fix: condition on A to block the spurious path (do-calculus deconfounding); implemented via an attention mechanism

Founding source: arXiv:2608.21702 (2026-11-03-from-association-to-causation-improving-retrieval-precision). Abstract only; local testbed; >95% reliability claimed.

## Position in the RAG retrieval stack

This is a layer above sparse+dense fusion ([[hybrid-retrieval]]): hybrid retrieval addresses the sparse-vs-dense tradeoff (combining BM25/GIN + HNSW via RRF); causal deconfounding addresses the residual precision failure where docs pass the similarity gate but lack the causal link to the ideal output. These are orthogonal fixes — both can be applied together.

## # TODO: source needed

- Full paper results on public RAG benchmarks (abstract only; local testbed only so far)
- Comparison against Cross Encoder reranking baseline on same benchmarks
- Full author list, conference/journal venue

## Related

- [[hybrid-retrieval]] — existing pipeline pattern; causal deconfounding is above it in the stack
- [[bayesian-rag-evaluation]] — sibling on RAG evaluation decomposition
- [[jarvis]] — JARVIS recall pipeline is the application target
- [[auctus-systems-and-ops]] — Auctus client RAG builds face the same structural precision ceiling
