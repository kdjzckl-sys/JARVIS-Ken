---
title: "RAGU: A Multi-Step GraphRAG Engine with a Compact Domain-Adapted LLM"
type: source
created: 2026-07-14
last_updated: 2026-07-14
raw: raw/web/2026-07-14-ragu-a-multi-step-graphrag-engine-with-a-compact-domain-adap.md
source_id: 2026-07-14-ragu-a-multi-step-graphrag-engine-with-a-compact-domain-adap
author: RaguTeam
published: 2026-07-14
url: https://arxiv.org/abs/2607.11683
sources: []
tags: [graphrag, knowledge-graph, retrieval, llm, open-source, jarvis, auctus]
status: draft
---

# RAGU: A Multi-Step GraphRAG Engine with a Compact Domain-Adapted LLM

arXiv:2607.11683 (cs.AI). Open-source, MIT license, `pip install graph_ragu`, runs on a single GPU. Source at https://github.com/RaguTeam/RAGU; Meno-Lite-0.1 model at https://huggingface.co/bond005/meno-lite-0.1. Abstract only — full paper not clipped.

## Summary

RAGU addresses a structural weakness in existing GraphRAG systems: they build knowledge graphs in a single extraction pass, producing noisy entities and brittle retrieval. RAGU separates extraction from consolidation via a multi-stage pipeline: two-stage typed entity and relation extraction → DBSCAN-backed deduplication → LLM-summarized entity consolidation → Leiden community detection. The resulting graph is cleaner and retrieval is more complete.

The second contribution is the compact extractor model. RAGU trains Meno-Lite-0.1 (7B parameters) optimized for language skills rather than factual world knowledge breadth. On GraphRAG-Bench (Medical), RAGU retrieves the most complete context at every factoid level (evidence recall up to 0.84 vs. ≤0.76 for competitors) and overtakes HippoRAG2 on synthesis tasks. On multi-hop factoid QA, HippoRAG2's apparent advantage is traced to an answer-format artifact, not a capability difference.

## Key claims

- **load-bearing**: "The skills an in-pipeline LLM needs — comprehension, extraction, reasoning over context — are language skills that grow only weakly with model size, unlike factual world knowledge." Consequence: a small specialist model (7B) can match or exceed a 32B general-purpose model for in-pipeline KG construction tasks.
- Meno-Lite-0.1 (7B) outperforms Qwen2.5-32B on knowledge-graph construction (+12.5% relative harmonic mean) and matches it on English GraphRAG tasks.
- RAGU achieves evidence recall up to 0.84 on GraphRAG-Bench (Medical) vs. ≤0.76 for competitors at every factoid level. (uncited in source — abstract claim, not a primary-paper read)
- Two-stage typed extraction + DBSCAN deduplication + Leiden community detection reduces entity noise vs. single-pass extraction. (structural claim, no ablation numbers in abstract)
- HippoRAG2's multi-hop factoid QA advantage over RAGU is attributed to an answer-format artifact, not a retrieval capability difference. (one source only — treat as preliminary)

## Connections

- [[jarvis]] — RAGU's two-stage extraction + deduplication + graph retrieval is a structured complement to JARVIS's verbatim-chunk recall system; the small-specialist-extractor insight is relevant to any in-pipeline LLM model selection decision in JARVIS dispatch
- [[auctus-systems-and-ops]] — GraphRAG pipeline directly applicable to knowledge-intensive Auctus client deliverables (healthcare admin knowledge graphs, RE document retrieval); compact-extractor insight reduces inference cost for in-pipeline extraction agents
- [[graphrag]] — this paper is the founding source for the concept page
- [[conversational-memory]] — GraphRAG structured graph retrieval is a third memory architecture alongside verbatim chunks and E-mem episodic reconstruction; operates on knowledge graphs rather than raw conversation history
