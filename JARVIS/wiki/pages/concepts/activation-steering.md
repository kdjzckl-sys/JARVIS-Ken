---
title: Activation Steering
type: concept
created: 2026-08-25
last_updated: 2026-09-12
sources: [2026-08-25-activation-steering-for-aligned-open-ended-generation-withou, 2026-09-12-refusal-beyond-a-single-direction-a-preliminary-comparison-o]
tags: [alignment, activation-steering, safety, mechanistic-interpretability, runtime-defense]
status: stub
---

# Activation Steering

Runtime intervention in LLM activation space to steer model behavior without retraining. Operates by identifying a direction in activation space encoding a target behavioral property (e.g. honesty), then applying a controlled offset to push token activations toward the aligned region.

## Three-method taxonomy (arXiv:2604.08169v3)

- **SwFC (Steer-With-Fixed-Coefficient)**: uniform additive steering — applies the honesty direction to every token with a fixed coefficient. Simple; risks degrading general capabilities by over-steering already-aligned tokens.
- **StTP (Steer-to-Target-Projection)**: projection-aware — uses a logistic regression decision boundary in activation space; intervenes only on tokens whose activations fall below the alignment threshold, steering them to the aligned region. Preserves capabilities better than SwFC.
- **StMP (Steer-to-Mirror-Projection)**: projection-aware variant; mirrors activations across the decision boundary. Comparable capability preservation to StTP.

Both projection-aware methods outperform SwFC on capability benchmarks (MMLU, MT-Bench, AlpacaEval) while achieving equivalent alignment recovery. The logistic regression decision boundary is the core innovation: it converts a uniform intervention into a selective one, concentrating the perturbation on genuinely misaligned tokens.

## OOD generalization finding

A single honesty direction extracted from an aligned model generalizes across four out-of-distribution evaluation surfaces not used to identify the direction:

1. **MASK benchmark** — raises honesty scores significantly
2. **AuditBench** — doubles the hidden-behavior discovery rate
3. **Among Us (multi-agent setting)** — suppresses deception in a multi-agent strategic game
4. **Emergent misalignment restoration** — restores honesty in a model that developed misalignment without explicit adversarial fine-tuning

This generalization pattern is the key result: alignment directions have structural stability across deployment contexts beyond their source distribution.

## Position in the JARVIS safety stack

Activation steering is the model-internal layer, below all framework-layer safety mechanisms:
- [[containment-verification]] — action-boundary formal proof at framework layer
- [[conformal-policy-control]] — probabilistic behavioral deviation bounds at deployment
- [[nl-runtime-safety-compilation]] — NL→runtime monitor compilation
- [[dynamic-safety-shielding]] — parametric runtime adaptation when specifications evolve
- [[stateful-authorization-effects]] — delivery/idempotency enforcement for side-effecting tool calls
- **Activation steering** — model-internal: operates on whether the underlying model is honest at all

## Refusal direction: DiM vs. INLP (arXiv:2606.13720v2)

Second source adds a competing-family comparison on the refusal axis specifically. Arditi et al. (2024) showed refusal is mediated by a single linear direction in the residual stream recoverable via Difference-in-Means (DiM). This paper compares DiM-based interventions (activation addition, directional ablation) against INLP-based interventions (nullspace projection, counterfactual flipping) on five open-weight chat models.

Key results:
- INLP counterfactual flipping ≈ DiM directional ablation on refusal suppression; INLP nullspace projection is weaker
- DiM's apparent edge over INLP is partly a property of DiM's own layer-selection procedure — not an intrinsic method advantage (cross-method layer test reveals this)
- INLP with rank-truncated leading directions preserves most suppression at near-baseline perplexity — tunable capability dial
- **Geometric finding**: nullspace projection collapses activations *between* harmful/harmless clusters (absence); counterfactual flipping moves them *into* the opposite cluster — see [[concept-absence-encoding]]

## Connections

- [[jarvis]] — model-internal safety layer; relevant to all agent dispatches, especially under adversarial prompts, emergent misalignment, or fine-tuning pressure
- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #24; surface #58 adds competing-method context (DiM vs. INLP on refusal)
- [[2026-08-25-activation-steering-for-aligned-open-ended-generation-withou]] — founding source
- [[2026-09-12-refusal-beyond-a-single-direction-a-preliminary-comparison-o]] — second source; DiM vs. INLP comparison on refusal; geometric findings
- [[emergent-misalignment]] — sibling concept; activation steering is the documented recovery mechanism
- [[eval-safety-gap]] — alignment brittleness has linear activation-space structure; tractable at runtime without retraining
- [[containment-verification]] — orthogonal safety layer; framework-boundary formal proof vs. model-internal activation intervention
- [[iterative-nullspace-projection]] — competing method family to DiM; two intervention variants (nullspace projection, counterfactual flipping)
- [[concept-absence-encoding]] — geometric finding from the DiM/INLP comparison: absence of a concept ≠ opposite of a concept in activation space
