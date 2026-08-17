---
title: "Toward a Gricean Retreat: Probing LLMs for Knowledge Boundaries and Referent Specificity"
type: source
created: 2026-08-14
last_updated: 2026-08-14
sources: []
raw: raw/web/2026-08-14-toward-a-gricean-retreat-probing-llms-for-knowledge-boundari.md
source_id: 2026-08-14-toward-a-gricean-retreat-probing-llms-for-knowledge-boundari
author: unknown
published: 2026-08-14
url: https://arxiv.org/abs/2608.13484
tags: [hallucination, knowledge-boundary, pragmatics, llm-safety]
status: stub
---

# Toward a Gricean Retreat: Probing LLMs for Knowledge Boundaries and Referent Specificity

arXiv:2608.13484v1 (cs.AI). Abstract only. URL: https://arxiv.org/abs/2608.13484. Auto-clipped 2026-08-14.

## Summary

Asks whether LLMs have the ingredients to perform a "Gricean retreat" — the pragmatic behavior where a cooperative speaker uncertain about a referent backs off to safer, more general claims rather than fabricating specific details. Uses a T-REx-based benchmark varying entity familiarity and referent specificity to probe two questions: (i) do model activations encode whether a referent falls inside the knowledge boundary? (ii) do they anticipate the specificity of the referent about to be generated?

Both answers are yes. The activation signal is there. The problem is the generation policy: it does not use it. Models overwhelmingly prefer specific referents even when the entity is outside their knowledge boundary, even when offered correct generic alternatives.

The paper proposes **Gricean alignment** as a training or steering objective that would couple knowledge-boundary awareness to referent-specificity selection during generation.

## Key claims

- **load-bearing**: "The substrate for a Gricean retreat is present, but the policy that would act on it is not." — activations encode knowledge-boundary membership and referent specificity as distinct signals, but these are not reconciled at generation time.
- Models prefer specific referents for unknown entities even when correct generic alternatives are available — the failure is not ignorance of uncertainty but a policy that ignores the uncertainty signal.
- Proposes Gricean alignment as a direction: training or steering objectives that couple knowledge-boundary detection to referent-specificity selection during decoding.

## Quotes worth preserving

> "We find that the answer to both is yes, but the two signals are not reconciled in generation. Models overwhelmingly prefer specific referents even when the entity is unknown to them, and do so even when offered correct generic alternatives."

> "The substrate for a Gricean retreat is present, but the policy that would act on it is not."

## Connections

- [[jarvis]] — JARVIS dispatches Claude across a large and growing knowledge domain; many entity queries will fall outside the training knowledge boundary (newly funded startups, niche real estate firms, novel regulatory changes). The finding that activations already encode the knowledge-boundary signal — but the policy ignores it — is a design insight: steering rather than retraining may be sufficient to elicit more calibrated referent selection. Paper #77 in the JARVIS multi-agent cluster.
- [[auctus-systems-and-ops]] — Auctus client builds frequently deploy LLMs on domain-specific corpora where entity familiarity is heterogeneous (new market entrants, regional operators, regulatory specifics). Out-of-knowledge-boundary queries that silently generate plausible-but-wrong entity details are a client-deliverable quality risk that existing quality-gate surfaces (output correctness, behavioral robustness) do not directly catch.
- [[llm-knowledge-boundary]] — founding source.
- [[gricean-alignment]] — founding source.
