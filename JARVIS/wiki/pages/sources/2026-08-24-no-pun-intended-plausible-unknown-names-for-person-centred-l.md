---
title: "No PUN Intended: Plausible Unknown Names for Person-Centred LLM Evaluation"
type: source
created: 2026-08-24
last_updated: 2026-08-24
sources: []
raw: raw/web/2026-08-24-no-pun-intended-plausible-unknown-names-for-person-centred-l.md
source_id: 2026-08-24-no-pun-intended-plausible-unknown-names-for-person-centred-l
author: unknown
published: 2026-08-24
url: https://arxiv.org/abs/2608.21206
tags: [ai-evaluation, llm-benchmarking, privacy, hallucination, person-names]
status: stub
---

# No PUN Intended: Plausible Unknown Names for Person-Centred LLM Evaluation

arXiv:2608.21206v1 (cs.AI). Auto-clipped from arXiv ai-research feed 2026-08-24. Abstract only.

## Summary

Person names are widely used as prompt variables in LLM evaluations of factuality, privacy leakage, bias, and abstention. When a name's evidential status is uncontrolled — whether the name refers to someone the model has memorized, retrieves from a web source, or has never seen — measurements conflate four distinct phenomena: memorization, retrieval, name priors, and wrong-person attribution. PUN (Plausible Unknown Names) operationalizes an "unknown name" as one with a plausible First-Last form, no indexed full-name evidence, and no ambiguity signals, validated under a documented protocol. Protocol combines Wikidata-derived components, web-enabled LLM screening, and controlled search revalidation. 300 validated names released with comparison controls.

## Key claims

- **load-bearing**: "When a name's evidential status is uncontrolled, measurements may conflate memorisation, retrieval, name priors and wrong-person attribution." — uncontrolled evidential status is the root confound in person-name LLM evaluation.
- Accepted PUN names are more name-like than random controls; 204 human participants recover person evidence in only 3% of cases.
- Protocol produces acceptance rate, reproducibility, and ablation metrics alongside the 300-name dataset.

## Connections

- [[jarvis]] — JARVIS dispatch involves LLM calls over named entities with variable training familiarity; name-confound is an active quality risk
- [[auctus-systems-and-ops]] — Auctus LLM deliverables routinely reference named contacts and prospects; name prior + wrong-person attribution are live failure modes
- [[agentic-evaluation]] — D35: person-name evidential-status control as a new evaluation confound axis; orthogonal to all 34 prior dimensions
- [[eval-safety-gap]] — name prior and memorization-vs-retrieval conflation are specific proxy-target divergence instances within person-name evaluation
- [[llm-knowledge-boundary]] — third source: PUN operationalizes "unknown" at the evidential-index level, complementing the latent-boundary (Gricean Retreat) and absolute-boundary (EMM) axes
- [[person-name-evaluation-confounds]] — founding source; concept hub for the name-confound methodology
