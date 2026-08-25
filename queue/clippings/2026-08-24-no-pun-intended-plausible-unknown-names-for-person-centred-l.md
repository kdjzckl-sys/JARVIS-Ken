---
source_id: 2026-08-24-no-pun-intended-plausible-unknown-names-for-person-centred-l
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-08-24-no-pun-intended-plausible-unknown-names-for-person-centred-l.md
queued: 2026-08-24 20:12:11
status: ingested
---

# Brief: PUN (Plausible Unknown Names) — Evaluation protocol for LLM memorization vs. reasoning

- **Source.** arXiv:2608.21206v1 (cs.AI), created 2026-08-24. Introduces PUN: a protocol for constructing and validating person names with controlled evidential status (Wikidata components + web-enabled LLM screening + revalidation) to disentangle memorization, retrieval, name priors, and hallucination in LLM evaluation studies.

- **Strongest claim.** "When a name's evidential status is uncontrolled, measurements may conflate memorisation, retrieval, name priors and wrong-person attribution." PUN operationalizes unknown as: plausible First-Last form, zero indexed full-name evidence, zero ambiguity signals; validation shows humans recover person evidence in only 3% of cases.

- **Touches.** [[agentic-evaluation]], [[eval-safety-gap]], [[auctus-systems-and-ops]], [[alt-ego]]; new territory — would create stubs for [[pun-protocol]], [[name-evidential-status]].

- **If right, what changes.** Strengthens [[agentic-evaluation]] with a concrete, validated methodology for privacy-leakage and bias-detection legs; resolves a specific methodological gap in [[eval-safety-gap]] (how to isolate what the model actually knows).

- **Recommendation.** INGEST. Load-bearing for LLM evaluation rigor across all Kenneth's ventures; released dataset (300 validated names + controls) is immediately applicable.

---

INGESTED — 2026-08-24-pun-protocol-evaluation (would touch 6 pages: 1 new source + 2 new concepts + 4 entity updates)
