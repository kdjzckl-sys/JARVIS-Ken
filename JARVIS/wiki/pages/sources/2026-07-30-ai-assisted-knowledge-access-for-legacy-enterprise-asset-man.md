---
title: "AI-Assisted Knowledge Access for Legacy Enterprise Asset Management in Energy Operations"
type: source
created: 2026-07-30
last_updated: 2026-07-30
sources: []
raw: raw/web/2026-07-30-ai-assisted-knowledge-access-for-legacy-enterprise-asset-man.md
source_id: 2026-07-30-ai-assisted-knowledge-access-for-legacy-enterprise-asset-man
author: unknown
published: 2026-07-30
url: https://arxiv.org/abs/2607.24792
tags: [rag, retrieval, enterprise, energy, legacy-systems, auctus]
status: draft
---

# AI-Assisted Knowledge Access for Legacy Enterprise Asset Management in Energy Operations

arXiv:2607.24792 (cs.AI cross-post). Auto-clipped 2026-07-30. Author(s) not specified in clip. Full paper not clipped — abstract only.

## Summary

Pilot study of a retrieval assistant that improves day-to-day knowledge access in legacy enterprise asset management (EAM) platforms serving energy utilities. Three operational retrieval modes: (1) vendor documentation QA, (2) operational data store (ODS) schema QA, (3) UI how-to QA. The runtime combines intent understanding, query rewriting, hybrid semantic + vector retrieval, context engineering under token limits, grounded answer generation, and deterministic hyperlink conversion. The data preparation pipeline prioritizes semantic enrichment (table/field descriptions, acronym normalization, representative row-level context) as the primary quality lever.

Pilot results (small sample — authors explicitly self-caveat):
- Precision@5: 0.56 → 0.72
- Mean Reciprocal Rank (MRR): 0.43 → 0.58
- nDCG@5: 0.51 → 0.66
- Median task completion time: 14.2 → 8.3 min
- Usefulness and confidence both increased to 4.0/5.0

## Key claims

- **load-bearing**: Semantic enrichment of legacy enterprise data (adding table/field descriptions, normalizing acronyms across sources, indexing representative row-level context) is the primary retrieval quality lever — more impactful than algorithmic retrieval choice alone.
- Intent understanding + query rewriting are prerequisite components: without correctly classifying query intent, the hybrid retrieval system cannot route to the right knowledge sub-store.
- Three-mode architecture (vendor doc QA / ODS schema QA / UI how-to QA) captures the three structurally distinct knowledge layers in operations-heavy enterprise software. Each requires different enrichment and retrieval strategies — flat single-index retrieval conflates them.
- Pilot results are promising but small-sample: "Results are based on a small sample and are reported as pilot findings." Directional improvements are meaningful; absolute magnitudes not yet generalizable.
- The paper frames semantic enrichment as infrastructure for future analytics and automation, not a one-off fix — a reusable data-prep foundation, not a retrieval trick.

## Quotes

> "The data preparation pipeline emphasizes semantic enrichment as the primary quality lever by adding table and field descriptions, normalizing acronyms across sources, and indexing representative row-level context when useful." (abstract)

> "Results are based on a small sample and are reported as pilot findings, but they indicate that intent understanding and semantic enrichment can deliver meaningful operational value in legacy environments while also establishing reusable foundations for future analytics and automation tools." (abstract)

## Connections

- [[auctus-systems-and-ops]] — three-mode retrieval architecture applies directly to Auctus client builds in operations-heavy verticals (healthcare admin: EHR schema QA + vendor doc QA; RE transaction platforms: lease doc QA + database schema QA). Semantic enrichment of client-specific tables (field definitions, business-domain acronyms) is the data-prep investment that unlocks retrieval quality for legacy client systems.
- [[jarvis]] — JARVIS's recall system uses hybrid keyword + semantic retrieval. Semantic enrichment (normalizing agent-brief terminology, adding field-level context to ingested source pages) is an applicable quality lever for wiki index coverage and agent brief retrieval accuracy.
- [[conversational-memory]] — adds a fourth retrieval architecture note: semantic enrichment as data-prep quality lever. Orthogonal to the verbatim-chunk vs extracted-artifact debate — verbatim chunks of poorly-labeled legacy data retrieve poorly regardless of chunk strategy; enrichment addresses label quality before retrieval begins.
