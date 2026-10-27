---
title: LAGO (Latent Goal Prediction from Language)
type: entity
created: 2026-10-27
last_updated: 2026-10-27
sources: [2026-10-27-latent-goal-prediction-from-language-for-model-based-plannin]
tags: [world-models, jepa, hierarchical-planning, language-grounding]
status: stub
---

# LAGO (Latent Goal Prediction from Language)

LAGO is a hierarchical world model based on JEPA that jointly learns action-conditioned dynamics and language instruction grounding in a shared latent space, via a single regression objective. Published as arXiv:2606.20627.

## Core idea

A single predictor handles two tasks: predicting future latent states given actions, and grounding language instructions as sequences of intermediate latent subgoals. Planning uses a soft-minimum alignment cost that rewards subgoal proximity without a rigid path. Subgoals are repredicted as state evolves.

## Why it matters in the wiki

Founding source for the language-grounded JEPA planning variant in [[world-models]], complementary to Metro-WM (retrieval-based). The key empirical finding — language grounding in the world model's own latent space beats external VLM reward models including one with ground-truth dynamics — challenges the assumption that a separate cross-modal model is needed for language-conditioned planning.

## TODO: source needed

Full paper (beyond abstract) needed to verify training details, environments, baselines, and exact quantitative claims.

## Sources

- 2026-10-27-latent-goal-prediction-from-language-for-model-based-plannin

## Related

[[world-models]], [[hierarchical-planning]], [[agentic-evaluation]], [[jarvis]], [[auctus-systems-and-ops]]
