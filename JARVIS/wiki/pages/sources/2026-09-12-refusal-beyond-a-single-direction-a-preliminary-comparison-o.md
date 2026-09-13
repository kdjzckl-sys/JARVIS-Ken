---
title: "Refusal Beyond a Single Direction: A Preliminary Comparison of Diff-in-Means and INLP"
type: source
created: 2026-09-12
last_updated: 2026-09-12
tags: [activation-steering, mechanistic-interpretability, refusal, safety, alignment, inlp, diff-in-means]
status: stub
raw: raw/web/2026-09-12-refusal-beyond-a-single-direction-a-preliminary-comparison-o.md
source_id: 2026-09-12-refusal-beyond-a-single-direction-a-preliminary-comparison-o
author: unknown
published: 2026-09-12
url: https://arxiv.org/abs/2606.13720
---

# Refusal Beyond a Single Direction: A Preliminary Comparison of Diff-in-Means and INLP

arXiv:2606.13720v2 (cs.AI). Abstract only. Paper #132 in JARVIS multi-agent cluster. Auctus delivery surface #58.

## Summary

Comparison of Difference-in-Means (DiM) and Iterative Nullspace Projection (INLP) as competing intervention families for steering refusal behavior in safety fine-tuned chat LLMs. Starting point: Arditi et al. (2024) showed refusal in safety fine-tuned models is mediated by a single linear direction in the residual stream, recoverable by DiM on harmful vs. harmless activations. This paper asks whether INLP — which has a richer parameterization — can match or beat DiM and whether that richer parameterization yields more tweakable interventions. Tested on five open-weight chat models.

**Method summary**:
- DiM interventions: (1) activation addition — adds the refusal direction during inference; (2) directional ablation — removes the refusal direction from activations
- INLP interventions: (1) nullspace projection — projects activations into the nullspace of the refusal subspace; (2) counterfactual flipping — moves activations to the opposite side of the classifier decision boundary

## Key claims

- **INLP counterfactual flipping ≈ DiM directional ablation** on refusal suppression across five models. INLP nullspace projection is weaker on most models.
- **DiM's apparent edge is selection-procedure-dependent**: applying each method at the layer selected by the other shows flipping's competitiveness is robust to cross-method layer selection while directional ablation's is not. This suggests DiM's advantage is partly an artifact of its own layer-selection criterion rather than an intrinsic superiority of the method.
- **Rank truncation preserves most suppression**: restricting INLP to leading directions of the extracted subspace preserves most suppression effect at near-baseline perplexity, yielding a tunable capability dial.
- **`**load-bearing**` Geometric finding — absence ≠ opposite**: nullspace projection collapses transformed activations into the region *between* the harmful and harmless clusters; counterfactual flipping moves them into the *opposite* cluster. This means the model encodes the *absence* of refusal differently from the *opposite* of refusal in activation space — an intriguing distinction that challenges a naïve single-direction reading of refusal.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #58: any Auctus client build deploying safety fine-tuned models must account for the fact that refusal is a mediatable activation-space phenomenon; both DiM and INLP counterfactual flipping can suppress refusal with comparable effectiveness, meaning safety guarantees in adversarial contexts require more than alignment fine-tuning alone; layer selection is a meaningful variable when comparing intervention methods — cross-method layer testing is the diagnostic for distinguishing method quality from selection-procedure quality; paper #132 in JARVIS cluster
- [[activation-steering]] — second source; extends the founding source's three-method taxonomy (SwFC/StTP/StMP for honesty) with a competing-family comparison (DiM vs. INLP) on the refusal axis specifically
- [[iterative-nullspace-projection]] — INLP is introduced as the competing method family; stub created this ingest
- [[concept-absence-encoding]] — founding source for the absence-vs-opposite geometric distinction in LLM activation space
- [[jarvis]] — model-internal safety layer; refusal mediability via activation intervention is relevant to all agent safety stacks
