---
title: Iterative Nullspace Projection
type: concept
created: 2026-09-12
last_updated: 2026-09-12
sources: [2026-09-12-refusal-beyond-a-single-direction-a-preliminary-comparison-o]
tags: [mechanistic-interpretability, activation-steering, representation-engineering, safety]
status: stub
---

# Iterative Nullspace Projection

# TODO: source needed for original INLP paper (Ravfogel et al.)

Method for iteratively identifying and removing directions from a representation space that are predictive of a target concept or label. At each iteration, a linear classifier is trained on the current representation to predict the target; the representation is then projected into the nullspace of that classifier (removing the identified direction); the process repeats.

Used as an intervention technique for steering model behavior by nullifying the directions encoding a target property in activation space.

## Two INLP intervention variants (2026-09-12-refusal-beyond-a-single-direction-a-preliminary-comparison-o)

Applied to refusal suppression in safety fine-tuned LLMs, two interventions derived from INLP were compared to DiM-based methods:

1. **Nullspace projection** — projects activations into the nullspace of the refusal subspace; geometrically collapses transformed activations into the region *between* harmful and harmless clusters. Weaker on most models compared to DiM directional ablation.
2. **Counterfactual flipping** — moves activations to the opposite side of the INLP decision boundary; geometrically places them into the *opposite* cluster. Competitive with DiM directional ablation on refusal suppression.

**Key finding**: flipping's competitiveness is robust to cross-method layer selection; directional ablation's is not — DiM's apparent edge is partly a property of its own layer-selection procedure, not an intrinsic method advantage.

**Rank truncation**: restricting INLP to leading directions of the extracted subspace preserves most suppression effect at near-baseline perplexity — yields a tunable capability dial.

## Connections

- [[auctus-systems-and-ops]] — INLP is a competing family to DiM for activation-space interventions in Auctus safety deliverables; cross-method layer testing is the diagnostic for method comparison
- [[activation-steering]] — INLP as a competing family to DiM-based steering; both SwFC/StTP/StMP (honesty) and counterfactual flipping (refusal) operate in activation space
- [[concept-absence-encoding]] — nullspace projection and counterfactual flipping land in geometrically distinct regions, giving evidence for absence ≠ opposite in activation space
