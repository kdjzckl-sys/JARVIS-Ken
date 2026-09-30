---
title: "FlyAOC: Evaluating Agentic Ontology Curation of Drosophila Scientific Knowledge Bases"
type: source
created: 2026-09-29
last_updated: 2026-09-29
source_id: 2026-09-29-flyaoc-evaluating-agentic-ontology-curation-of-drosophila-sc
raw: raw/web/2026-09-29-flyaoc-evaluating-agentic-ontology-curation-of-drosophila-sc.md
author: unknown
published: 2026-09-29
url: https://arxiv.org/abs/2602.09163
sources: []
tags: [agentic-evaluation, benchmarking, scientific-curation, ontology, multi-agent]
status: draft
---

# FlyAOC: Evaluating Agentic Ontology Curation of Drosophila Scientific Knowledge Bases

arXiv:2602.09163. FlyAOC is a benchmark for evaluating AI agents on end-to-end agentic ontology curation from scientific literature. Given a gene symbol, a FlyBase gene description, access to a 16,898-paper corpus, and ontology resources, agents must search for evidence and produce curator-relevant structured annotations spanning standardized function terms, expression patterns, and historical synonyms. The benchmark contains 7,397 expert-curated annotations across 100 genes from FlyBase (the Drosophila knowledge base), and evaluates four baseline harness configurations. Key finding: FlyAOC is sensitive to harness design, model family, and tool-use reliability — revealing system-level failure modes that model-only evaluations do not capture. Existing benchmarks in this space evaluate isolated subtasks (NER, relation extraction); FlyAOC is the first to evaluate the full end-to-end curator workflow. Abstract only.

## Key claims

- Existing benchmarks "usually evaluate isolated subtasks, such as named entity recognition or relation extraction, and therefore do not capture this end-to-end workflow."
- Four baseline harnesses evaluated: memorization, fixed pipeline, single-agent, multi-agent.
- **load-bearing**: "FlyAOC is sensitive to harness design, model family, and tool-use reliability. These results reveal system-level failure modes that model-only evaluations do not capture."
- Outputs span standardized function terms, expression patterns, and historical synonyms — a structured, ontology-grounded annotation task.
- FlyAOC "provides a reproducible testbed for retrieval-augmented scientific curation."

## Quotes

> "FlyAOC is sensitive to harness design, model family, and tool-use reliability. These results reveal system-level failure modes that model-only evaluations do not capture."

> "Existing benchmarks usually evaluate isolated subtasks, such as named entity recognition or relation extraction, and therefore do not capture this end-to-end workflow."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #75; any Auctus domain-knowledge curation agent build must treat harness configuration as a co-equal evaluation variable alongside model selection; subtask-only benchmarks are structurally insufficient for end-to-end system evaluation
- [[jarvis]] — JARVIS research agents (Mercedes, Ford, Berkshire) operate as scientific curation agents; FlyAOC's harness-sensitivity finding applies to fleet dispatch configuration; paper #149 in JARVIS multi-agent cluster
- [[agentic-evaluation]] — founding source for D71 (end-to-end scientific knowledge curation benchmark — harness design as evaluation variable)
- [[flyaoc]] — the benchmark entity; 7,397 expert-curated annotations, 100 genes, 16,898-paper corpus, 4 baseline harnesses
- [[agentic-scientific-curation]] — concept stub for the end-to-end scientific knowledge curation capability axis
