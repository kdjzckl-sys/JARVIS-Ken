---
title: "Retrieved but not ranked: surface-form bias in structural retrieval, from mathematics to agent trajectories"
type: source
created: 2026-09-02
last_updated: 2026-09-02
source_id: 2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret
raw: raw/web/2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret.md
author: unknown
published: 2026-09-02
url: https://arxiv.org/abs/2609.01556
sources: []
tags: [retrieval, rag, embedding, surface-form-bias, eval-safety-gap, structural-retrieval]
status: draft
---

# Retrieved but not ranked: surface-form bias in structural retrieval

arXiv:2609.01556v1 (cs.AI). Two-domain empirical study evaluating embedding retrieval when surface form and meaning are deliberately decoupled, using a single unified protocol: competition mathematics (MathNet-Retrieve; 500 queries, 117,088-item corpus; multiple disguise tiers that vary lexical overlap while preserving mathematical structure) and embodied-agent trajectories (ALFWorld-derived; 118 queries, 336 trajectories; surface variation is incidental, not adversarial). Paper #122 in JARVIS multi-agent cluster.

## Key claims

- **load-bearing** Strict Hit@1 at the heaviest disguise tier in mathematics is 0.0% for both production embedders (bootstrap 95% CI [0.0, 0.0]), while the correct item sits in the top 10 nearly always — the embedder retrieves the structurally correct item but cannot rank it first because lexically similar but structurally wrong items outrank it.
- **load-bearing** "In 95.2 to 99.8% of misses the winner is more lexically similar to the query than the correct answer" — retrieval anchors on literal tokens, not task structure. This is a systematic bias direction, not noise.
- In trajectories, where surface variation is incidental, the same embedders land at or near hypergeometric chance when gold must involve a different object; **below chance for all three embedders once gold must differ in both object and receptacle** — the bias actively suppresses correct retrieval in structurally adversarial conditions, not just failing to improve on random.
- Lexical reranker control: hurts in mathematics (surface variation is adversarial — same structure, different words), helps in trajectories (surface variation is incidental). The sign of the lexical reranker reveals whether a benchmark's surface variation is adversarial or incidental (closing 26–36% of the trajectory gap; CIs excluding zero).
- LLM reranker: recovers 5–63% of the gap in mathematics and 43–76% in trajectories. Direction replicates across all 21 cells (three judges × seven conditions). Effect sizes and tier profiles vary with domain. LLM recovery in mathematics concentrates on well-known competitions (+19.8 pp, CI [+6.7, +33.2], one of six cells) — flagged as partial memorization.
- **load-bearing** Downstream experiment (210 queries, grader agreement 96–99%): oracle retrieval was indistinguishable from adversarially bad retrieval (McNemar p = 0.678). The solver's 69.5% zero-shot accuracy is a truncation proxy (97–100% on finished answers), leaving no headroom for retrieval quality to differentiate downstream performance. This is a clean null result on the retrieval-rank → task-success pathway under a solver truncation ceiling.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #48: any Auctus RAG pipeline using embedding-only retrieval is vulnerable to surface-form bias wherever the query and the correct document differ in surface wording despite structural equivalence; LLM reranker is the validated fix; lexical reranker sign should be used to classify whether surface variation in a target domain is adversarial or incidental before choosing a reranking strategy
- [[jarvis]] — JARVIS hybrid recall (fastembed + ripgrep + RRF) is a production embedding retrieval system; surface-form bias is active whenever queries and stored wiki source pages differ in surface form but share underlying structure; the ripgrep lexical component partially mitigates but the fastembed semantic component can amplify; LLM reranking over a candidate set is the structural fix not yet in the stack
- [[surface-form-bias]] — founding source for this concept
- [[retrieval-trap]] — second independent mechanism alongside feasibility-constraint mismatch: surface-form anchoring operates even when all retrieved items are feasible; this paper establishes that the failure is a pure ranking artifact, not only an execution-time feasibility failure
- [[conversational-memory]] — 15th architecture axis: surface-form bias is a retrieval-ranking failure mode orthogonal to all 14 prior axes (verbatim/artifact storage, E-mem, embedding norm calibration, GraphRAG, semantic enrichment, multimodal ingestion, safety-critical design intent, ToC-guided structure, adaptive KG controller, CLS lookup ceiling, MemFly compression, CogniFold proactive memory, dual-track RL retrieval, intent-guided decoding, hard-distractor nonlinearity)
- [[eval-safety-gap]] — 18th proxy-target divergence instance: retrieval rank (proxy) ≠ downstream task success (target) under solver truncation ceiling; McNemar p = 0.678 null result is one of the cleanest proxy-target decoupling instances in this wiki
