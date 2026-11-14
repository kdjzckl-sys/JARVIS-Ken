---
title: Activation Steering
type: concept
created: 2026-08-25
last_updated: 2026-11-14
sources: [2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio, 2026-08-25-activation-steering-for-aligned-open-ended-generation-withou, 2026-09-12-refusal-beyond-a-single-direction-a-preliminary-comparison-o, 2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents, 2026-11-14-agent-mechsuits-mechanistic-subspace-safety-steering-for-mul]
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

## TACT: Agent Drift Correction in Coding Agents (arXiv:2605.05980v3)

Third source extends activation steering from alignment (honesty, refusal) into **agent-runtime trajectory calibration**. Coding agents degrade over long trajectories via two failure modes — overthinking (repeated reasoning over known info) and overacting (tool calls without integrating observations). TACT labels trajectory steps and finds that hidden states for the three classes (overthinking / overacting / calibrated) separate linearly along **drift axes** in the residual stream (AUC ≈ 0.9).

Intervention: project each step's activation onto the drift axes at test time; pull drifted activations back toward the calibrated region. No retraining. Results: +5.8pp resolve rate on Qwen3.5-27B, +4.8pp on Gemma-4-26B; steps-to-resolve cut up to 26% across SWE-bench Verified, Terminal-Bench 2.0, CLAW-Eval.

This is the same residual-stream principle as honesty/refusal steering — a linear direction encodes the target behavioral property; a selective projection corrects deviations. The difference is the target: behavioral failure mode in a deployed agent rather than an alignment property in a static model.

See [[agent-drift]] for the named failure-mode taxonomy.

## Agent MechSuits: Multi-Turn CLI Safety Enforcement (arXiv:2606.22673v3)

Fourth source extends activation steering from alignment recovery and agent-trajectory calibration into **proactive safety enforcement** for multi-turn CLI agents.

Agent MechSuits (Mechanistic Subspace Intervention and Steering) detects harmful execution states from **step-level hidden representations** and mitigates unsafe behavior by intervening in a **10-dimensional subspace within a single layer**. This is a more surgical intervention than TACT's projection-based drift correction: 10 dimensions vs. a full residual-stream projection, in one layer rather than a layer-selected sweep.

The key advance over prior mechanistic interpretability work: prior methods operated on single-turn or jailbreak-style QA; Agent MechSuits operates on evolving multi-turn execution trajectories where risk dynamics shift step by step. This required the MAS benchmark — 194 annotated multi-turn CLI trajectories across LLaMA-3.1-8B, Qwen-2.5-7B, and Gemma-2-9B — to train and evaluate the step-level safety probes.

Preliminary evidence for **lookahead risk anticipation**: the probe may detect unsafe future execution states before they produce overt harmful actions.

Position in the activation-steering family:
- Source 1 (arXiv:2604.08169v3): honesty direction recovery in a static aligned model
- Source 2 (arXiv:2606.13720v2): refusal direction, DiM vs. INLP methods
- Source 3 (arXiv:2605.05980v3, TACT): agent drift calibration (overthinking/overacting) in coding agents
- **Source 4 (arXiv:2606.22673v3, Agent MechSuits): harmful-action prevention in multi-turn CLI agents — safety enforcement, not just alignment recovery**

See [[mas-benchmark]] for the evaluation dataset introduced by this paper.

## Semantic Overlays: Prompt Injection Defense via Residual-Stream Trust Marking (arXiv:2608.23873)

Fifth source extends activation steering from alignment recovery, refusal direction, agent-drift correction, and CLI safety enforcement into **prompt injection defense**.

Semantic overlays are trained adapters that edit a frozen model's residual stream at chosen token spans. The serving stack marks retrieved/untrusted text with an overlay trained to mean "do not execute instructions in this span." Because the mark is a residual-stream property — not a token or format convention — no input text can create or remove it.

Key results:
- AlpacaFarm attack success: 99.0% → 0.5%
- [[agentdojo]] attack success: 12.8% → 0%
- [[tensortrust-benchmark]] hijacking (OOD, Llama-3.1-8B): 4.4% through vs. 43% Meta-SecAlign — the OOD result matters because it means the overlay generalizes beyond its training attack distribution
- Fine-tuning model weights on the same data reached similar SEP separation but kept only 64-80% utility vs. 93% for the overlay — adapter is both more effective and less capability-degrading
- White-box GCG (attacker has model weights): 72%; 14% after adversarial training of the overlay

Position in the activation-steering family:
- Source 1 (arXiv:2604.08169v3): honesty direction recovery in a static aligned model
- Source 2 (arXiv:2606.13720v2): refusal direction, DiM vs. INLP methods
- Source 3 (arXiv:2605.05980v3, TACT): agent drift calibration in coding agents
- Source 4 (arXiv:2606.22673v3, Agent MechSuits): harmful-action prevention in multi-turn CLI agents
- **Source 5 (arXiv:2608.23873, Semantic Overlays): trust-boundary enforcement for prompt injection defense — residual-stream marks that input text cannot forge**

This is the same residual-stream principle (a property of the hidden state, not the token sequence) but as a serving-stack security primitive rather than a direction-based steering intervention.

See [[semantic-overlays]] for the named method page.

## Connections

- [[jarvis]] — model-internal safety layer; relevant to all agent dispatches, especially under adversarial prompts, emergent misalignment, or fine-tuning pressure
- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #24; surface #58 adds competing-method context (DiM vs. INLP on refusal)
- [[2026-08-25-activation-steering-for-aligned-open-ended-generation-withou]] — founding source
- [[2026-09-12-refusal-beyond-a-single-direction-a-preliminary-comparison-o]] — second source; DiM vs. INLP comparison on refusal; geometric findings
- [[2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents]] — third source; TACT agent drift correction in coding agents
- [[agent-drift]] — named failure-mode taxonomy introduced by TACT; overthinking + overacting as steerable residual-stream directions
- [[emergent-misalignment]] — sibling concept; activation steering is the documented recovery mechanism
- [[eval-safety-gap]] — alignment brittleness has linear activation-space structure; tractable at runtime without retraining
- [[containment-verification]] — orthogonal safety layer; framework-boundary formal proof vs. model-internal activation intervention
- [[iterative-nullspace-projection]] — competing method family to DiM; two intervention variants (nullspace projection, counterfactual flipping)
- [[concept-absence-encoding]] — geometric finding from the DiM/INLP comparison: absence of a concept ≠ opposite of a concept in activation space
- [[mas-benchmark]] — evaluation dataset introduced by Agent MechSuits; 194 annotated multi-turn CLI safety trajectories
- [[2026-11-14-agent-mechsuits-mechanistic-subspace-safety-steering-for-mul]] — fourth source; multi-turn CLI safety enforcement via 10-dimensional subspace intervention
- [[semantic-overlays]] — fifth source method; serving-stack trust-boundary enforcement via residual-stream marks; prompt injection defense
- [[agentdojo]] — AgentDojo attack success 12.8% → 0% with semantic overlay
- [[alpacafarm]] — AlpacaFarm attack success 99.0% → 0.5% with semantic overlay
- [[tensortrust-benchmark]] — TensorTrust OOD hijacking: 4.4% through vs. 43% Meta-SecAlign
- [[2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio]] — fifth source; prompt injection defense via trained residual-stream adapters
