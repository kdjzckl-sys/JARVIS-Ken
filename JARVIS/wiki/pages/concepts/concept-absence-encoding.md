---
title: Concept Absence Encoding
type: concept
created: 2026-09-12
last_updated: 2026-09-12
sources: [2026-09-12-refusal-beyond-a-single-direction-a-preliminary-comparison-o]
tags: [mechanistic-interpretability, activation-steering, geometry, representation-engineering]
status: stub
---

# Concept Absence Encoding

The observation that LLMs encode the *absence* of a concept differently from the *opposite* of a concept in activation space. Discovered empirically from the geometric behavior of competing INLP interventions on refusal suppression.

## Evidence (founding source)

From (2026-09-12-refusal-beyond-a-single-direction-a-preliminary-comparison-o):

- **Nullspace projection** (removing refusal direction): transformed activations collapse into the region *between* harmful and harmless clusters — they occupy the absence of refusal space.
- **Counterfactual flipping** (moving across INLP decision boundary): activations move into the *opposite* cluster — they now look like a model that would actively not-refuse, landing in the harmless cluster.

These are geometrically distinct outcomes from two interventions both targeting the same property (refusal suppression). The distinction suggests that "not refusing" and "being actively harmless" are separable representations, not two readings of a single direction.

Authors flag this as "an intriguing distinction that warrants further investigation in future work."

## Why it matters

A single linear direction model of refusal (Arditi et al. 2024) implies absence = opposite in the direction sense. The geometric finding here suggests this is incomplete — the residual stream may encode a richer structure where the presence, absence, and opposite of a concept each have distinct geometric signatures.

If confirmed with further work: intervention methods targeting "absence" (nullspace projection) may behave differently from methods targeting "opposite" (counterfactual flipping) in ways that matter for targeted alignment interventions.

## Connections

- [[auctus-systems-and-ops]] — relevant to any Auctus safety deliverable selecting between nullification-class vs. counterfactual-class interventions; the choice has different geometric implications and likely different robustness properties under distribution shift
- [[activation-steering]] — this finding challenges the naive single-direction reading that absence and opposite are equivalent; it is a geometric refinement, not a contradiction
- [[iterative-nullspace-projection]] — the two INLP intervention variants (nullspace vs. flipping) are the empirical source of the absence/opposite distinction
