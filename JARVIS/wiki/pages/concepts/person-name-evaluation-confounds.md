---
title: Person Name Evaluation Confounds
type: concept
created: 2026-08-24
last_updated: 2026-08-24
sources: [2026-08-24-no-pun-intended-plausible-unknown-names-for-person-centred-l]
tags: [ai-evaluation, llm-benchmarking, person-names, hallucination, privacy]
status: stub
---

# Person Name Evaluation Confounds

When person names are used as prompt variables in LLM evaluations of factuality, privacy leakage, bias, or abstention, their *evidential status* — whether the model has memorized the person, can retrieve them from a web source, or has never encountered the full name — must be controlled. When it is not, a single benchmark score conflates four distinct phenomena:

1. **Memorization** — the model has seen this person's information in training data
2. **Retrieval** — the model can locate information via web-enabled tools at inference time
3. **Name priors** — the name itself (first + last form, demographic signals) biases model behavior independent of any specific person
4. **Wrong-person attribution** — the model generates plausible but incorrect information about a different, known person with a similar name

Founding source: arXiv:2608.21206v1 (PUN — Plausible Unknown Names).

## The PUN protocol

Operationalizes "unknown name" as:
- Plausible First-Last form (passes human name-likeness check)
- No indexed full-name evidence on the web
- No ambiguity signals (no disambiguation required)

Validated via Wikidata-derived components + web-enabled LLM screening + controlled search revalidation. 204-participant human study: participants recover person evidence in only 3% of accepted names — the names are genuinely person-evidence-free.

300 names released with comparison controls, including acceptance rate, reproducibility, and ablation metrics.

## Relevance

**Evaluation design**: any LLM benchmark using person names as prompt variables should explicitly report the evidential-status class of those names. Aggregating across memorized, retrievable, and truly unknown names produces a composite score that cannot be interpreted cleanly against any of the four phenomena above.

**Privacy leakage evaluation**: privacy tests using names with indexed web evidence may measure retrieval skill, not privacy compliance. Unknown names are the correct probe for evaluating whether the model *generates* private-seeming content in the absence of indexed evidence.

**Abstention evaluation**: a model that abstains on unknown names but confidently answers for memorized ones may be behaving correctly — or may be leaking a capability it should not have. Evidential-status control disambiguates these.

## Position in the knowledge-boundary spectrum

PUN addresses the **evidence-index boundary**: a name exists and could in principle refer to a real person, but the model has no indexed evidence for the specific full-name form. This is distinct from:

- **Latent boundary** ([[llm-knowledge-boundary]] founding source: Gricean Retreat) — knowledge exists in training; model fails at the edge because boundary signal is not used by generation policy
- **Absolute boundary** ([[llm-knowledge-boundary]] second source: EMM/CPE) — knowledge was never recorded

The evidence-index boundary is orthogonal: the entity may exist in the world, but the indexed record is absent. This is the privacy and abstention evaluation regime.

## Connections

- [[agentic-evaluation]] — D35: evidential-status control as the 35th evaluation dimension in the JARVIS cluster; orthogonal to prior 34 dimensions
- [[eval-safety-gap]] — name prior conflation with retrieval and memorization is a concrete proxy-target divergence instance within person-name evaluation
- [[llm-knowledge-boundary]] — third source; evidence-index boundary as a third axis alongside latent (Gricean Retreat) and absolute (EMM) boundaries
- [[jarvis]] — JARVIS multi-agent calls routinely involve named persons with variable training familiarity
- [[auctus-systems-and-ops]] — lead enrichment and outreach involve named contacts; wrong-person attribution and name-prior bias are live quality risks
