---
title: LLM Knowledge Boundary
type: concept
created: 2026-08-14
last_updated: 2026-08-14
sources: [2026-08-14-toward-a-gricean-retreat-probing-llms-for-knowledge-boundari]
tags: [hallucination, knowledge-boundary, llm-safety]
status: stub
---

# LLM Knowledge Boundary

The internal representational signal encoding whether a given entity falls inside or outside an LLM's training-time knowledge boundary. Founding source arXiv:2608.13484 (Gricean Retreat probe).

Key finding: model activations reliably encode this signal; models also encode the referent specificity of what they are about to generate. Both signals are present and separable. The failure is that the generation policy does not use them in concert — the model prefers specific referents even for entities it doesn't know, even when correct generic alternatives are offered.

Distinct from [[benchmark-contamination]] (evaluation data leakage affecting benchmark scores) — this is per-entity familiarity detection as a latent representation available at inference time, not a training-split issue.

Related design implication: steering interventions at decoding time may be sufficient to elicit Gricean-compliant referent selection without retraining — see [[gricean-alignment]] for the proposed mitigation.

## Related

- [[gricean-alignment]] — the proposed mitigation: couple knowledge-boundary detection to referent-specificity selection at generation time
- [[jarvis]] — JARVIS dispatches Claude over entities with highly variable training familiarity; knowledge-boundary signal is present but unacted on by the generation policy
- [[auctus-systems-and-ops]] — client LLM builds exposed to out-of-boundary entity queries in domain-specific corpora; plausible-but-wrong specific claims are a quality risk
- [[llm-reasoning-quality]] — orthogonal failure axis (coherence vs correctness); knowledge-boundary hallucination is distinct from reasoning incoherence
