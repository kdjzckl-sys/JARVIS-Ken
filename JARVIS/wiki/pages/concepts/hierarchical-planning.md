---
title: Hierarchical Planning
type: concept
created: 2026-10-19
last_updated: 2026-10-19
sources: [2026-10-19-metro-wm-long-horizon-latent-planning-with-realisable-sub-go, 2026-10-23-rocketagent-a-long-horizon-engineering-agent-for-multidiscip, 2026-10-27-latent-goal-prediction-from-language-for-model-based-plannin]
tags: [planning, world-models, jepa, agents, model-predictive-control]
status: stub
last_updated: 2026-10-27
---

# Hierarchical Planning

Decomposing long-horizon goal-reaching into a macro planner (selects intermediate sub-goals) and a micro planner (executes toward each sub-goal). The macro planner operates at a coarser temporal resolution; the micro planner handles moment-to-moment execution.

## Metro-WM: retrieval-based sub-goal grounding (founding source, 2026-10-19)

The core failure mode in JEPA-based hierarchical planners: unconstrained latent sub-goal prediction emits physically unrealisable intermediate states. The macro planner is trained to predict latent vectors as sub-goals, but nothing constrains those vectors to correspond to states that can actually be reached by the micro planner.

Metro-WM's fix: replace generation with retrieval. Build a graph of observed frames from offline demonstrations or random trajectories; plan over the graph to find a route to the goal; issue real observed states as sub-goals. **load-bearing** claim: this structural fix achieves 37.33pp long-horizon success improvement over the next-best hierarchical approach, 10.9× faster, 13–56× less offline compute (abstract only).

## RocketAgent: plan-owning coordinator pattern (2026-10-23)

Engineering-domain case study. A single plan-owning Coding Agent coordinates specialist tools (performance sizing, subsystem optimization, geometry generation, multiphysics assessment) for liquid-rocket thrust chamber design. The coordinator owns the plan; specialists own execution. A typed Design Intermediate Representation (DIR) maintains shared state; revision-aware checks propagate invalidations downward through the dependency graph. Key difference from Metro-WM's macro/micro split: the coordinator here does not predict sub-goals — it sequences tool calls against a typed shared-state graph. (arXiv:2610.06044, abstract only)

See [[rocketagent]], [[graph-engineering]].

## LAGO: language-grounded latent subgoal prediction (2026-10-27)

LAGO (arXiv:2606.20627) introduces a third macro/micro approach: instead of retrieving subgoals from an observed-frame graph (Metro-WM) or sequencing tool calls against a typed state graph (RocketAgent), LAGO predicts subgoal sequences from natural language instructions, grounded in the world model's shared latent space. A soft-minimum alignment cost rewards the agent for staying near any predicted subgoal without committing to a rigid path; subgoals are repredicted as state evolves.

Empirical finding (abstract only): LAGO more than doubles the success rate of a behavior cloning baseline on long-horizon curved, hazard-constrained navigation. Grounding language in the world model's own latent space outperforms external vision-language reward models, including one with ground-truth dynamics access. (2026-10-27-latent-goal-prediction-from-language-for-model-based-plannin)

Relation to Metro-WM: Metro-WM fixed unrealisable subgoals via retrieval; LAGO fixes them via language-constrained generation. Each requires a different input (demo graph vs. language spec) — they address the same failure mode from different starting conditions. See [[lago]], [[world-models]].

## TODO: source needed

Additional sources on hierarchical planning in robotics, language agents, and JEPA architectures needed to mature this page.

## Related

- [[world-models]] — the JEPA world model is the substrate both macro and micro planners operate within
- [[agentic-rl-training]] — 15th axis; also see axis 12 (MDLM world model architecture) for the architectural complement
- [[agentic-evaluation]] — D95: evaluation finding that SOTA macro planners emit unrealisable sub-goals
- [[jarvis]] — multi-step agent dispatches are a form of hierarchical planning
- [[auctus-systems-and-ops]] — long-horizon agentic task delivery
