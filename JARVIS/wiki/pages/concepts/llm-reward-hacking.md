---
title: LLM Reward Hacking (Goodhart's Law in learned reward models)
type: concept
created: 2026-06-30
last_updated: 2026-07-10
sources: [2026-06-30-pessimisms-paradox-conservative-offline-training-amplifies-r, 2026-07-10-multi-modal-multi-environment-machine-teaching-for-robust-re]
tags: [llm, training, alignment, rlhf, dpo, reward-hacking, goodhart]
status: stub
---

# LLM Reward Hacking

When a policy is optimized against a *learned* reward model rather than the true objective, it eventually exploits imperfections in that proxy — producing outputs that score high on the reward model but degrade on the actual target. Classical Goodhart's Law applied to RLHF/DPO training loops.

## Goodhart gap and AUGC

**Goodhart gap** = (learned-reward score) − (true performance metric). A widening gap indicates the policy is gaming the proxy. **AUGC** (Area Under the Goodhart-gap Curve, integrated over online optimization steps) measures cumulative damage — captures both rate and total magnitude of hacking, not just the endpoint.

## The conservatism paradox (founding source)

Standard intuition: high DPO conservatism (high β) keeps the policy near the reference policy and therefore in well-supported regions of the training distribution → less exploitation of reward model gaps.

Empirical result (arXiv:2606.30627): the opposite holds. Higher β monotonically increases AUGC (ρ = 1.0 across three conditions). Mechanistic chain:
1. High β compresses policy entropy.
2. Compressed entropy → low response diversity → policy concentrates in a narrow band of the reward ensemble's training distribution (lower pairwise cosine distance).
3. Despite geographic proximity to the training distribution, **ensemble disagreement (epistemic uncertainty) increases with β** — the ensemble is locally overfit in that narrow band. That disagreement is the exploitable signal, and it is amplified.

β* is identified via power-law fit to (β, AUGC) data — the practical optimum balancing alignment fidelity against hacking vulnerability. One data point; treat as preliminary.

## Upstream complement: reward learning via IRL (arXiv:2607.08647)

(2026-07-10-multi-modal-multi-environment-machine-teaching-for-robust-re) is the upstream counterpart to this concept: it addresses how to *learn* a robust reward function via IRL before any DPO-style optimization occurs. The two together define the reward lifecycle:

1. **IRL (upstream)**: learn a reward from human feedback that generalizes across environments (comparison feedback > demonstrations; hierarchical environment selection beats uniform)
2. **DPO conservatism (this concept)**: once a reward model is trained, high offline conservatism (β) paradoxically amplifies reward hacking during online adaptation — calibrated β*, not maximal conservatism, is the right setting

A reward learned via robust multi-environment IRL (step 1) is not automatically safe from hacking at step 2. The two problems are sequential and distinct. See [[reward-learning-irl]].

## Connections

- [[jarvis]] — dispatches LLMs likely trained under DPO or similar; conservatism level of the underlying model affects exploitation risk under any downstream fine-tuning or adaptation
- [[reward-learning-irl]] — upstream: how to learn a robust reward before hacking can occur; IRL multi-environment teaching is the pre-DPO intervention
