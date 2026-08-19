---
title: "When Context Misleads: Intent-Guided Decoding for Robust Retrieval-Augmented Generation"
type: source
created: 2026-08-18
last_updated: 2026-08-18
source_id: 2026-08-18-when-context-misleads-intent-guided-decoding-for-robust-retr
raw: raw/web/2026-08-18-when-context-misleads-intent-guided-decoding-for-robust-retr.md
author: unknown
published: 2026-08-18
url: https://arxiv.org/abs/2608.16515
sources: []
tags: [rag, retrieval, decoding, factuality, faithfulness, llm]
status: stub
---

# When Context Misleads: Intent-Guided Decoding for Robust RAG

arXiv:2608.16515v1 (cs.AI). Abstract only.

## Summary

Existing RAG systems apply a fixed trust policy toward retrieved evidence — either over-trusting incorrect context or under-using context when the user explicitly asks for context-following behavior. This paper proposes **Intent-Guided Decoding (IGD)**, a framework that arbitrates between retrieved context and parametric memory according to *user intent* at decode time. IGD uses two mechanisms: (1) **answer-level filtering** — screens retrieved context before it enters the generation path, and (2) **token-level correction** — steers the decoding trajectory dynamically between retrieved context and parametric memory. Evaluated on three faithful QA benchmarks (context-following tasks) and three factual-conflict benchmarks (where retrieved context contradicts the model's parametric memory) across five LLMs.

## Key claims

- **load-bearing**: IGD achieves gains of up to 65.4 percentage points on factual-conflict benchmarks over Direct RAG — the largest documented single-mechanism improvement on the faithfulness-vs-factuality tradeoff in the clip.
- IGD simultaneously preserves or improves strict context-following behavior — the dual objective (factuality *and* faithfulness) is satisfied together, not traded off.
- The core diagnosis: existing RAG systems apply a fixed trust policy. IGD's claim is that the right policy is *intent-conditioned*, not fixed — the model should follow retrieved context when the user wants fidelity to the source and fall back to parametric memory when the source is wrong.
- "This findings highlight the importance of balancing factuality and faithfulness in RAG." (verbatim; typo in original)
- Benchmark scope: three faithful QA + three factual-conflict benchmarks, five LLMs. Abstract only — numerical breakdown per benchmark not available in the clip.

## Quotes

> "retrieved context may be useful, irrelevant, or even misleading. Existing RAG systems often apply a fixed trust policy toward retrieved evidence, which can either over-trust incorrect context or underuse context when the user explicitly asks for context-following behavior."

> "IGD uses answer-level filtering and token-level correction to steer the final decoding trajectory between retrieved context and parametric memory."

## Connections

- [[jarvis]] — JARVIS's hybrid recall (ripgrep + fastembed + RRF) surfaces retrieved context to the generation step; the fixed-trust-policy failure mode documented here applies when retrieved wiki pages contain incorrect or outdated claims.
- [[auctus-systems-and-ops]] — any Auctus client RAG build that ingests external domain documents (healthcare records, RE filings, compliance regulations) faces the same faithfulness-vs-factuality tradeoff at deploy time.
- [[conversational-memory]] — IGD is a post-retrieval decoding axis, the 13th axis in the conversational memory concept page; orthogonal to all twelve prior axes (which address storage, compression, graph structure, enrichment, safety-critical design intent, and retrieval architecture).
- [[intent-guided-decoding]] — new concept stub created from this source.
