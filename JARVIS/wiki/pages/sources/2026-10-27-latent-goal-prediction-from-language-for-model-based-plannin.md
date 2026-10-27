---
title: "Latent Goal Prediction from Language for Model-Based Planning (LAGO)"
type: source
created: 2026-10-27
last_updated: 2026-10-27
sources: [2026-10-27-latent-goal-prediction-from-language-for-model-based-plannin]
raw: raw/web/2026-10-27-latent-goal-prediction-from-language-for-model-based-plannin.md
source_id: 2026-10-27-latent-goal-prediction-from-language-for-model-based-plannin
author: unknown
published: 2026-10-27
url: https://arxiv.org/abs/2606.20627
tags: [world-models, jepa, hierarchical-planning, language-grounding, model-based-planning, agents]
status: stub
---

# Latent Goal Prediction from Language for Model-Based Planning (LAGO)

arXiv:2606.20627v3. Auto-clipped 2026-10-27. Abstract only. Paper #184 in JARVIS multi-agent cluster.

## Summary

LAGO (Latent Goal Prediction from Language) is a hierarchical world model built on JEPA. A single predictor is trained with one regression objective over a shared latent space to do two things: (1) forecast action-conditioned future latent states, and (2) ground natural language instructions as sequences of intermediate latent subgoals. At each planning step, LAGO predicts a subgoal sequence from the language instruction and optimizes an action sequence using a soft-minimum alignment cost — rewarding proximity to the nearest subgoal without enforcing a rigid path. As the agent's state evolves, subgoals are repredicted, turning one long-horizon instruction into a series of locally tractable objectives. Evaluated on navigation and manipulation environments.

The key architectural decision: language is grounded in the world model's own latent space, not through cross-modal alignment to a separate VLM. This is LAGO's departure from prior approaches that pair a JEPA planner with an external vision-language reward model.

## Key claims

- **load-bearing**: LAGO more than doubles the success rate of a goal-conditioned behavior cloning policy on long-horizon navigation with curved, hazard-constrained paths.
- **load-bearing**: Grounding language in the world model's own latent space outperforms vision-language reward models, including one that plans with ground-truth dynamics.
- A single regression objective over a shared latent space is sufficient to jointly train dynamics prediction and language grounding — no separate large generative model required.
- Soft-minimum alignment cost enables action optimization without a rigid path constraint, allowing flexible execution across the predicted subgoal sequence.
- Subgoal reprediction as state evolves makes a single long-horizon instruction tractable as a rolling sequence of short-horizon local objectives.
- LAGO outperforms both flat image-goal planners and hierarchical image-goal planners; the advantage is largest at long horizons.

## Relation to Metro-WM

Metro-WM (arXiv:2609.31868, D95) showed that *unconstrained* latent subgoal prediction is unreliable and fixed it via retrieval from an observed-frame graph. LAGO is a third path: *language-constrained* subgoal prediction. These are complementary, not contradictory — retrieval requires an offline demonstration graph; LAGO requires natural language task specs. Where both are available, the comparison remains open.

## Quotes

> "a single predictor both forecasts action-conditioned dynamics and grounds language instructions as sequences of intermediate latent subgoals, training both modes with a single regression objective over a shared latent space"

> "Grounding language in the world model's own latent space also outperforms vision-language reward models, including one that plans with ground-truth dynamics."

## Relevance to JARVIS / Auctus

D102 in [[agentic-evaluation]]. Auctus delivery surface #111. For Auctus client builds deploying long-horizon agentic workflows that accept natural language task specifications and lack an offline demonstration graph, LAGO's architecture — language grounded in the world model's latent space rather than via an external VLM — is the current SOTA path. The soft-minimum subgoal alignment is directly applicable to instruction-following agents in unstructured environments (e.g., open-plan office navigation, warehouse pick-and-place, multi-step workflow execution under partial knowledge).

## Connections

[[lago]], [[world-models]], [[hierarchical-planning]], [[agentic-evaluation]], [[jarvis]], [[auctus-systems-and-ops]]
