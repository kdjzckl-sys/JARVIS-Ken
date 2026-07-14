---
title: Conversational Memory
type: concept
created: 2026-06-15
last_updated: 2026-06-15
sources: [2026-06-15-verbatim-chunks-beat-extracted-artifacts, 2026-06-16-e-mem-multi-agent-based-episodic-context-reconstruction-for, 2026-06-30-optimization-dynamics-imprint-semantic-specificity-in-contra, 2026-07-14-ragu-a-multi-step-graphrag-engine-with-a-compact-domain-adap]
tags: [llm, retrieval, memory, jarvis]
status: stub
last_updated: 2026-06-16
---

# Conversational Memory

How LLM-based systems store and retrieve dialogue history for use in future reasoning turns. Two main representation approaches:

1. **Verbatim chunks** — raw conversation segments stored as text and chunked for retrieval. Preserves all verbatim detail. Retrieves better empirically.
2. **Extracted artifacts** — an LLM distills history into typed facts, decisions, or events. Structured and space-efficient. But lossy — extraction discards detail the downstream model needs.

## Key result

**load-bearing** (2026-06-15-verbatim-chunks-beat-extracted-artifacts): Verbatim chunks beat LLM-extracted artifacts by 15.9pp on LoCoMo and 22.0pp on LongMemEval-S in a controlled ablation. A 1-hop semantic graph does not close the gap. Mechanism: lossy distillation. Practical rule: extracted artifacts should *augment* a verbatim store, not replace it. A `chunks ∪ artifacts` union matches verbatim-only on both benchmarks.

## Application to JARVIS

JARVIS's recall system stores wiki source pages and agent briefs as raw markdown (verbatim text), indexed by ripgrep + fastembed semantic embeddings fused by RRF. That architecture is verbatim-chunk retrieval — validated by the controlled ablation. If JARVIS ever moves toward structured extracted memory (e.g., distilled fact sheets replacing raw source pages), this result is the constraint: extraction should supplement raw storage, never replace it.

## E-mem: multi-agent episodic architecture

A second architecture pattern for preserving context integrity (2026-06-16-e-mem-multi-agent-based-episodic-context-reconstruction-for): instead of a single retriever over a flat verbatim store, E-mem assigns multiple **assistant agents** to maintain uncompressed memory segments and reason locally within them; a **master agent** aggregates globally. This is episodic context reconstruction rather than passive retrieval.

LoCoMo result: 54%+ F1, +7.75% over SOTA, –70% token cost. Abstract only — local-reasoning mechanism is stated but not fully described.

**Relationship to verbatim-chunk rule:** E-mem's "uncompressed memory contexts" converge with the verbatim-chunk finding — both reject lossy distillation as a preprocessing step. E-mem extends one step further: not just preserve verbatim text, but have agents reason locally within activated segments rather than retrieve everything at once. If JARVIS ever scales to multi-agent dispatch with dedicated memory agents, E-mem is the reference architecture.

## Embedding norm semantics (2026-06-30-optimization-dynamics-imprint-semantic-specificity-in-contra)

Contrastive embedding models (like fastembed, which JARVIS uses for semantic retrieval) are paired with cosine similarity, which discards norms. A 2026-06-30 arXiv preprint (arXiv:2606.30625) formally derives that those discarded norms encode semantic specificity, token frequency, and human uncertainty as a training byproduct — not noise. Norms can serve as a "free" retrieval calibration signal without retraining.

**Relationship to verbatim-chunk rule:** additive and orthogonal. The verbatim-chunk finding governs what to store (raw text, not distilled facts). This paper governs an unused signal in the existing embeddings (norms, currently discarded by cosine similarity). Both improvements can be applied simultaneously.

## GraphRAG: structured graph retrieval (2026-07-14-ragu-a-multi-step-graphrag-engine-with-a-compact-domain-adap)

A third architecture alongside verbatim chunks and E-mem: Knowledge Graph Retrieval-Augmented Generation. Rather than retrieving raw text segments or holding uncompressed episodic contexts, GraphRAG constructs a typed entity-relationship graph from source documents and retrieves via graph traversal + community detection. See [[graphrag]].

**Relationship to verbatim-chunk rule:** additive, not competing. Graph traversal finds multi-hop entity-linked evidence that flat vector-index retrieval misses (e.g., "patient X appears in doc A and regulation B — surface both"). Verbatim chunks find exact-match and near-match text. Neither replaces the other; they cover different retrieval failure modes.

**Relationship to E-mem:** E-mem preserves context fidelity within episodic segments; GraphRAG extracts and de-noises entities across documents. They are orthogonal layers — a production system could use all three.

RAGU (arXiv:2607.11683) is pip-installable, MIT-licensed, single-GPU — the lowest deployment barrier of any architecture documented here.

## TODO sources

- Primary benchmarks: LoCoMo and LongMemEval-S papers (for benchmark methodology).
- Concurrent work on "near-verbatim, provenance-preserving units" mentioned in abstract.
- Full text of arXiv:2606.30625 — abstract only ingested; analytic formula derivation needed.

## Related

- [[jarvis]] — primary entity; the recall system this concept directly informs
- [[2026-06-15-verbatim-chunks-beat-extracted-artifacts]] — primary source anchoring this stub
