---
title: "Verbatim Chunks Beat Extracted Artifacts: A Controlled Ablation of Memory Representations for Long LLM Conversations"
type: source
created: 2026-06-15
last_updated: 2026-06-15
sources: []
raw: raw/web/2026-06-15-verbatim-chunks-beat-extracted-artifacts-a-controlled-ablati.md
source_id: 2026-06-15-verbatim-chunks-beat-extracted-artifacts
author: unknown (arXiv cs.AI)
published: 2026-01-01
url: https://arxiv.org/abs/2601.00821
tags: [conversational-memory, retrieval, llm, jarvis]
status: mature
---

# Verbatim Chunks Beat Extracted Artifacts

arXiv preprint (cs.AI), arXiv:2601.00821v3. Controlled ablation study comparing two conversational memory representations — LLM-extracted typed artifacts (structured facts, decisions, events) vs verbatim conversation chunks — holding the model, retriever, reranker, and judge constant and swapping only the stored representation.

## Summary

Systems that compress dialogue history into extracted facts, decisions, or events assume structured artifacts retrieve better than raw text. This paper tests that assumption in a single controlled ablation and finds it false. Verbatim chunks win by wide margins on both benchmarks tested (LoCoMo and LongMemEval-S). A 1-hop semantic graph does not close the gap. The extracted-artifact pipeline never beats naive RAG in overall accuracy. The mechanism: lossy distillation — extraction discards verbatim detail that chunks retain for free. Practical upshot: structured memory should augment verbatim text, not replace it; a union store (`chunks ∪ artifacts`) matches chunks on both benchmarks.

## Key claims

- **load-bearing**: Verbatim chunks beat LLM-extracted artifacts by **15.9 points** on LoCoMo (43.9% vs. 28.0%) and **22.0 points** on LongMemEval-S (67.4% vs. 45.4%) in a controlled ablation where only the stored representation changes.
- Mechanism is lossy distillation: extraction discards verbatim detail the downstream model needs; chunks retain it for free.
- A 1-hop semantic graph does not recover the gap — structural enrichment does not compensate for lossy compression.
- Extracted-artifact pipelines never beat naive RAG in overall accuracy.
- Five confound controls reproduce the effect — result is robust, not an artifact of pipeline choice.
- A `chunks ∪ artifacts` union store matches verbatim chunks on both benchmarks; artifacts alone forfeit the gap. Structured memory should augment verbatim text, not replace it.

## Quotes

> "Verbatim chunks win by 15.9 points on LoCoMo (43.9% vs. 28.0%) and 22.0 points on LongMemEval-S (67.4% vs. 45.4%)"

> "The mechanism is lossy distillation: extraction discards verbatim detail that chunks retain for free, and the extracted-artifact pipeline never beats naive RAG in overall accuracy."

> "Structured memory should augment verbatim text rather than replace it: a chunks ∪ artifacts union store matches chunks on both benchmarks while artifacts alone forfeit the gap."

## Connections

- [[jarvis]] — JARVIS's recall system is a live hybrid (keyword ripgrep + fastembed semantic embeddings fused by RRF over raw markdown files). That architecture stores verbatim text, not extracted artifacts — which is exactly what this paper validates. If JARVIS ever moves toward storing extracted memory summaries in place of raw source text, this result says retrieval accuracy would drop 15–22 points. Extraction should augment, not replace.
- [[conversational-memory]] — the core concept this paper anchors; see stub for broader framing
