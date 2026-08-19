---
title: Intent-Guided Decoding
type: concept
created: 2026-08-18
last_updated: 2026-08-18
sources: [2026-08-18-when-context-misleads-intent-guided-decoding-for-robust-retr]
tags: [rag, decoding, factuality, faithfulness, llm]
status: stub
---

# Intent-Guided Decoding

A post-retrieval decoding framework that arbitrates between retrieved context and parametric memory according to **user intent**, rather than applying a fixed trust policy to all retrieved evidence.

## The problem it solves

Standard RAG systems apply a fixed trust policy: retrieved context is always injected into the prompt and the model is expected to follow it. This creates two symmetric failure modes:

1. **Over-trust**: the model follows retrieved context even when that context is incorrect or contradicts well-established facts in parametric memory (factual-conflict scenario).
2. **Under-use**: the model falls back to parametric memory even when the user explicitly asked for source-faithful generation (faithful QA scenario).

The insight in IGD: the correct trust policy is not fixed — it is conditioned on what the user *intends*. When the user wants fidelity to the retrieved source (citing a document, summarizing an article), follow the context. When the user wants a factually correct answer and the retrieved context is wrong, fall back to parametric memory.

## Mechanism

Two-stage intervention at generation time:

1. **Answer-level filtering** — screens retrieved context before it enters the generation path; determines whether the context is likely to be relevant and trustworthy for the given intent.
2. **Token-level correction** — steers the decoding trajectory dynamically at each generation step between retrieved context and parametric memory, based on real-time intent signals.

## Key result

**load-bearing** (2026-08-18-when-context-misleads-intent-guided-decoding-for-robust-retr): Up to 65.4 percentage-point improvement on factual-conflict benchmarks over Direct RAG. Preserves or improves strict context-following behavior simultaneously. Evaluated on three faithful QA + three factual-conflict benchmarks across five LLMs. Abstract only.

## Relationship to the RAG architecture stack

IGD is orthogonal to all twelve prior [[conversational-memory]] architecture axes. Those axes govern:
- What to store (verbatim vs extracted)
- How to preserve context fidelity across sessions (E-mem)
- How to calibrate embeddings (norm semantics)
- How to retrieve entity-linked evidence (GraphRAG)
- How to enrich source data quality (semantic enrichment)
- How to cover non-text content (multimodal ingestion)
- How to design sensitivity/specificity intent for safety-critical classification (safety-critical RAG)
- How to preserve document structure (ToC-guided retrieval)
- How to control adaptive retrieval policy (adaptive KG retrieval)
- The provable generalization ceiling on all lookup-based memory (CLS lookup ceiling)
- How to compress memory at write time (information-bottleneck compression)
- How to build emergent proactive structure (CogniFold)
- How to separate case from skill memory with RL-optimized retrieval (dual-track memory)

None of those address what to do at *decode time* when retrieved context arrives but may be wrong. IGD fills that gap.

## Application to JARVIS

JARVIS's hybrid recall (ripgrep + fastembed + RRF) retrieves wiki source pages and surfaces them as context for generation. If a source page contains an outdated or incorrect claim, the current pipeline has no mechanism to fall back to the model's parametric knowledge — it follows whatever the retrieved page says. IGD describes the decoding-time mechanism for this problem. Not yet implemented; documented as a candidate upgrade when retrieval begins returning stale or conflicting context at scale.

## Application to Auctus client RAG builds

Any Auctus deliverable where retrieved context (regulatory filings, industry reports, legacy documentation) might contradict well-established facts faces this tradeoff. IGD's intent-conditioned architecture is the correct design response: decide whether the user needs source fidelity or factual correctness, then steer the decoding trajectory accordingly. The fixed-trust-policy assumption should be flagged explicitly in any RAG system specification.

## Related

- [[conversational-memory]] — 13th axis (post-retrieval trust arbitration)
- [[jarvis]] — primary entity; hybrid recall pipeline
- [[auctus-systems-and-ops]] — entity; client RAG builds
- [[rag-safety-critical-design]] — orthogonal design-intent axis (sensitivity/specificity trade-off for classification tasks, not for factual-conflict QA)
- [[adaptive-kg-retrieval]] — orthogonal axis (controller policy over retrieval action selection, not over decoding trajectory)
