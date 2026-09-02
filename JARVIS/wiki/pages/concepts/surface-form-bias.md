---
title: Surface-Form Bias
type: concept
created: 2026-09-02
last_updated: 2026-09-02
sources: [2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret]
tags: [retrieval, embedding, failure-mode, rag, ranking]
status: stub
---

# Surface-Form Bias

A failure mode in embedding-based retrieval: retrieved rankings anchor on **lexical token similarity** rather than **underlying structural or semantic equivalence**. Named and empirically closed by arXiv:2609.01556 across two unrelated domains (competition mathematics + embodied-agent trajectories) under a single unified protocol.

## Mechanism

Standard embedding models map surface text into a shared latent space that encodes token co-occurrence patterns from pretraining. Two documents with similar wording score high cosine similarity even when their structural meaning differs; two documents with identical structure but different wording score low similarity even when one is the correct answer. At the heaviest disguise tier in competition mathematics, strict Hit@1 = 0.0% (95% CI [0.0, 0.0]) for two production embedders, while the correct item sits in the top 10 nearly always. The embedder *retrieves* the structurally correct item — it just cannot *rank* it first because a lexically similar but structurally wrong item outranks it.

In 95.2–99.8% of misses, the winning retrieved item is **more lexically similar to the query than the correct answer**. Systematic bias direction, not noise.

## Below-chance regime

In agent trajectory retrieval where gold items must differ from the query in both object and receptacle, all three tested production embedders fall **below hypergeometric chance** — the bias actively suppresses correct retrieval, not just failing to improve on random. This marks surface-form bias as an active saboteur in structurally adversarial retrieval conditions.

## Fixes and diagnostics

**LLM reranker**: 5–63% gap recovery in math, 43–76% in trajectories. Direction replicates across all 21 judge-domain cells; effect sizes and tier profiles vary with domain. The generalizable fix. Caveat: gains in well-known math competitions (+19.8 pp) partially reflect memorization rather than structural understanding.

**Lexical reranker sign as diagnostic**: hurts in mathematics (surface variation is adversarial — same structure, different words) and helps in trajectories (surface variation is incidental). Use the sign to classify whether a target domain's surface variation is adversarial or incidental *before* choosing a reranking strategy.

## Downstream null result

In a paired downstream experiment (210 queries, grader agreement 96–99%), oracle retrieval was indistinguishable from adversarially bad retrieval (McNemar p = 0.678). The solver's 69.5% zero-shot accuracy is a truncation proxy (97–100% on finished answers), leaving no headroom for retrieval quality to differentiate task performance. This is an important negative result: even when surface-form bias severely degrades retrieval rank, it may not hurt downstream task success when the solver has a truncation-dominated ceiling. The effect is domain- and solver-architecture-dependent; do not generalize the null result to open-ended generation tasks where retrieval rank matters.

## Relationship to retrieval trap

[[retrieval-trap]] (arXiv:2605.19748) names the failure where a retrieved item passes retrieval ranking but fails at execution due to domain constraint infeasibility (e.g., geometric constraints in CAD generation). Surface-form bias is **orthogonal**: the failure is in ranking, not feasibility. A surface-form-biased retriever returns feasible items — just the wrong-structure ones. The two mechanisms can co-occur: a retriever simultaneously ranks lexically similar items high (surface-form bias) and those items may also be infeasible under domain constraints (retrieval trap). Neither subsumes the other.

## Application to JARVIS

JARVIS's hybrid recall (fastembed + ripgrep + RRF) is an embedding retrieval system. The ripgrep lexical component partially mitigates surface-form bias by surface-match scoring, but the fastembed semantic component can amplify it when queries and stored pages use different surface phrasings for the same concept. LLM reranking over a retrieved candidate set is the structural fix — not yet in the JARVIS stack. Document as a design risk for any recall path that fetches semantically matched content without a reranking step.

## Connections

- [[jarvis]] — production embedding recall system; surface-form bias is a live design risk for any wiki query where the user phrasing differs substantially from the source page wording
- [[auctus-systems-and-ops]] — any Auctus RAG deliverable using embedding retrieval is in scope; LLM reranker is the validated fix
- [[retrieval-trap]] — orthogonal failure mode (feasibility-constraint mismatch vs. lexical anchoring); neither subsumes the other
- [[conversational-memory]] — 15th architecture axis; surface-form bias operates at the ranking layer, orthogonal to all 14 prior storage, compression, and controller axes
- [[eval-safety-gap]] — founding source also contributes the 18th proxy-target divergence instance: retrieval rank (proxy) ≠ downstream task success (target) under solver truncation ceiling; McNemar p = 0.678 null result
- [[2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret]] — founding source
