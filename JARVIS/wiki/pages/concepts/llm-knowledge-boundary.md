---
title: LLM Knowledge Boundary
type: concept
created: 2026-08-14
last_updated: 2026-08-19
sources: [2026-08-14-toward-a-gricean-retreat-probing-llms-for-knowledge-boundari, 2026-08-19-llm-enhancement-with-domain-expert-mental-model-to-reduce-ll, 2026-08-24-no-pun-intended-plausible-unknown-names-for-person-centred-l]
tags: [hallucination, knowledge-boundary, llm-safety]
status: stub
---

# LLM Knowledge Boundary

The internal representational signal encoding whether a given entity falls inside or outside an LLM's training-time knowledge boundary. Founding source arXiv:2608.13484 (Gricean Retreat probe).

Key finding: model activations reliably encode this signal; models also encode the referent specificity of what they are about to generate. Both signals are present and separable. The failure is that the generation policy does not use them in concert — the model prefers specific referents even for entities it doesn't know, even when correct generic alternatives are offered.

Distinct from [[benchmark-contamination]] (evaluation data leakage affecting benchmark scores) — this is per-entity familiarity detection as a latent representation available at inference time, not a training-split issue.

Related design implication: steering interventions at decoding time may be sufficient to elicit Gricean-compliant referent selection without retraining — see [[gricean-alignment]] for the proposed mitigation.

## Tacit-knowledge boundary (second source: arXiv:2509.10818)

The Gricean Retreat paper addresses the *latent* boundary: knowledge exists in training data but the model fails to recognize when it's at the edge. arXiv:2509.10818 (paper #86, EMM / CPE) addresses the *absolute* boundary: expert knowledge was never written down and therefore cannot be retrieved by any method. These are two orthogonal failure modes on the knowledge-boundary spectrum:

- **Latent boundary** (Gricean Retreat): knowledge exists; model hallucinates at the edge because boundary signal is not used by the generation policy. Fix: decoding-time steering.
- **Absolute boundary** (EMM/CPE): knowledge was never recorded. Fix: Expert Mental Model elicitation before any retrieval or LLM integration step.

Both produce plausible-but-wrong outputs. The absolute-boundary failure is structurally invisible to RAG evaluation — conditional error rates can approach 100%.

## Evidence-index boundary (third source: arXiv:2608.21206)

PUN (Plausible Unknown Names) operationalizes a third axis on the knowledge-boundary spectrum: **the evidence-index boundary**. A name has plausible First-Last form and could refer to a real person, but no indexed full-name evidence exists on the web. This is distinct from both prior axes:

- **Latent boundary** (Gricean Retreat): knowledge exists in training; model fails at the edge
- **Absolute boundary** (EMM/CPE): knowledge was never recorded anywhere
- **Evidence-index boundary** (PUN): the entity may exist; indexed record is absent for the specific full-name form

The evidence-index boundary is the operative regime for privacy-leakage and abstention evaluation: if a model generates private-seeming content about a PUN-validated name, the output cannot be attributed to memorization or retrieval — it must be confabulation, name-prior inference, or wrong-person attribution.

## Related

- [[gricean-alignment]] — the proposed mitigation: couple knowledge-boundary detection to referent-specificity selection at generation time
- [[expert-mental-model]] — the artifact that fills the absolute-boundary gap: formal encoding of tacit expert decision logic
- [[causal-prompt-engineering]] — the framework for EMM construction (absolute boundary case)
- [[person-name-evaluation-confounds]] — concept hub for the evidence-index boundary and the PUN protocol; D35 in [[agentic-evaluation]]
- [[jarvis]] — JARVIS dispatches Claude over entities with highly variable training familiarity; knowledge-boundary signal is present but unacted on by the generation policy
- [[auctus-systems-and-ops]] — client LLM builds exposed to out-of-boundary entity queries in domain-specific corpora; plausible-but-wrong specific claims are a quality risk
- [[llm-reasoning-quality]] — orthogonal failure axis (coherence vs correctness); knowledge-boundary hallucination is distinct from reasoning incoherence
