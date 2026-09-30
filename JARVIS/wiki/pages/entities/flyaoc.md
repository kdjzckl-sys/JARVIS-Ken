---
title: FlyAOC
type: entity
created: 2026-09-29
last_updated: 2026-09-29
sources: [2026-09-29-flyaoc-evaluating-agentic-ontology-curation-of-drosophila-sc]
tags: [benchmark, agentic-evaluation, scientific-curation, ontology]
status: stub
---

# FlyAOC

Benchmark for evaluating AI agents on end-to-end agentic ontology curation from scientific literature. Introduced in arXiv:2602.09163. Domain: Drosophila biology, grounded in FlyBase (the Drosophila knowledge base).

## Benchmark construction

- **Corpus**: 16,898 papers
- **Annotations**: 7,397 expert-curated annotations across 100 genes
- **Output types**: standardized function terms, expression patterns, historical synonyms linking decades of nomenclature
- **Input per task**: gene symbol + concise FlyBase gene description + corpus access + ontology resources

## Baseline harnesses evaluated

1. **Memorization** — agent answers from parametric knowledge, no retrieval
2. **Fixed pipeline** — predefined retrieval and extraction workflow
3. **Single-agent** — single-agent loop with full toolkit access
4. **Multi-agent** — distributed subtask configuration

## Key finding

Benchmark is sensitive to harness design, model family, and tool-use reliability. System-level failure modes surface that model-only evaluations cannot detect. Founding source for D71 in [[agentic-evaluation]].

## Sources

- [[2026-09-29-flyaoc-evaluating-agentic-ontology-curation-of-drosophila-sc]] — founding source; arXiv:2602.09163; abstract only; paper #149 in JARVIS multi-agent cluster

## Connections

- [[agentic-evaluation]] — D71 founding entity
- [[agentic-scientific-curation]] — concept hub for the capability axis this benchmark measures
- [[auctus-systems-and-ops]] — delivery surface #75
- [[jarvis]] — JARVIS multi-agent cluster paper #149
