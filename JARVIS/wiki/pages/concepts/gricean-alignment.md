---
title: Gricean Alignment
type: concept
created: 2026-08-14
last_updated: 2026-08-14
sources: [2026-08-14-toward-a-gricean-retreat-probing-llms-for-knowledge-boundari]
tags: [hallucination, pragmatics, alignment, llm-safety]
status: stub
---

# Gricean Alignment

Proposed training or steering objective that would couple knowledge-boundary awareness to referent-specificity selection during LLM generation. Grounded in Grice's cooperative principle: a speaker uncertain about a referent should retreat up the specificity hierarchy (trading informativeness for truthfulness), not generate specific but unreliable claims.

Founding source arXiv:2608.13484 (Gricean Retreat probe). The paper establishes that the internal substrate for this retreat is already present in current LLMs — activations encode both knowledge-boundary membership and referent specificity as separable signals. Gricean alignment is the missing policy layer that would act on that substrate: a training or steering objective that forces the model to select referent specificity commensurate with knowledge-boundary confidence.

## Related

- [[llm-knowledge-boundary]] — the signal Gricean alignment would act on; foundational substrate is present, policy is not
- [[jarvis]] — JARVIS dispatches Claude over a wide domain; a steerable Gricean retreat policy would reduce plausible-but-wrong entity details in agent output without retraining
- [[auctus-systems-and-ops]] — client deliverable quality; out-of-boundary hallucination is a failure mode in domain-specific LLM pipelines
- [[llm-reasoning-quality]] — complementary failure-mode axis (coherence vs correctness); knowledge-boundary failure is distinct
- [[value-alignment-multi-agent]] — complementary alignment target at the MAS behavioral layer; Gricean alignment targets the single-model generation policy layer
