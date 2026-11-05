---
title: Designing Benchmarks for Knowledge Work
type: source
created: 2026-11-05
last_updated: 2026-11-05
sources: []
raw: raw/web/2026-11-05-designing-benchmarks-for-knowledge-work.md
source_id: 2026-11-05-designing-benchmarks-for-knowledge-work
author: unknown
published: unknown
url: https://arxiv.org/abs/2605.23262
tags: [benchmarking, knowledge-work, ai-evaluation, eval-safety-gap, onet, methodology]
status: draft
---

# Designing Benchmarks for Knowledge Work

arXiv:2605.23262v3, cs.AI. Auto-clipped 2026-11-05. Author(s) not identified in clipping.

## Summary

Agent benchmarks attract attention but most AI-agent benchmarks for knowledge work describe only three things: tasks, environments, and metrics. This paper argues four additional design choices are systematically left implicit. Drawing on three research traditions (studies of professions, situated action theory, boundary objects and coordination) plus validity theory, the authors derive a four-field benchmark representation centered on the work being performed rather than on task completion.

The four largely missing fields are:
1. **Represented activity** — which work activity from a known taxonomy the benchmark actually exercises
2. **Tested setting** — the conditions under which the work is performed (tool access, information availability, role context)
3. **Required work product** — the full deliverable the work scenario demands
4. **Evaluated result** — what the test suite actually checks

To support activity reporting, the authors cluster O*NET occupational task statements into 18 shared work activities via unsupervised learning paired with human review — providing a shared vocabulary for cross-benchmark comparison.

## Key claims

- **load-bearing**: "Across all three benchmarks [GDPval, OfficeQA Pro, APEX-SWE], the scope covered by the evaluated result is narrower than that of the required work product."
- **load-bearing**: In 13 of 25 public APEX-SWE Integration tasks (independently coded by two authors from test code), "a deliverable can alter established content from the source data and still pass all tests."
- Current benchmarks are described in disparate ways that prevent side-by-side comparison; the four-field record format enables direct comparison.
- O*NET-derived 18-activity taxonomy provides a tractable, empirically grounded vocabulary for the "represented activity" field.
- Validity theory (the fourth research thread) is the source for the "evaluated result" field — a benchmark is only valid if what it measures corresponds to what it claims to measure.

## Quotes worth preserving

> "a deliverable can alter established content from the source data and still pass all tests" (from APEX-SWE audit, 13 of 25 integration tasks)

> "benchmarks for AI agents performing knowledge work are still mostly described only by their tasks, environments, and metrics"

## Connections

- [[gdpval-benchmark]] — one of the three benchmarks analyzed; evaluated result narrower than required work product
- [[apex-swe]] — primary audit target; 13/25 integration tasks fail to detect work-product corruption
- [[officeqa-pro]] — third benchmark analyzed; same finding (evaluated result narrower)
- [[agentic-evaluation]] — 54th instance of eval-safety-gap (proxy: test-suite pass rate; target: full required work product)
- [[eval-safety-gap]] — structural instance: evaluated result < required work product across all three benchmarks
- [[knowledge-work-benchmark-design]] — founding source for this concept
- [[agents-last-exam]] — related: ALE also uses O*NET/SOC taxonomy for grounding benchmark tasks (D100); this paper uses O*NET for a different axis (work activities as a reporting vocabulary, not task grounding)
