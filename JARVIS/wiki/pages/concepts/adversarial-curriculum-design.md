---
title: Adversarial Curriculum Design
type: concept
created: 2026-08-11
last_updated: 2026-08-11
sources: [2026-08-11-acevo-adversarial-co-evolution-of-problem-distributions-and]
tags: [adversarial-curriculum, combinatorial-optimization, llm-algorithm-synthesis, evaluation-environments]
status: stub
---

# Adversarial Curriculum Design

A training and evaluation paradigm where the problem distribution a learner (solver) faces co-evolves adversarially with the learner itself. In the LLM algorithm synthesis context (ACEvo), both the problem generator and the heuristic solver are LLM-authored executable programs iteratively improved in a closed loop: the generator proposes increasingly challenging instances calibrated to the solver's current capability ceiling; the solver is refined on the evolving distribution.

## The core mechanism

A generator G and solver S co-evolve:
- G observes S's current performance → proposes instances where S's optimality gap is largest (adversarial pressure)
- S is refined on the evolving distribution from G → improves on the hardest current instances
- As S improves, G must produce harder instances → dynamic calibration that never saturates

Distinct from static curriculum learning (fixed problem set ordered by difficulty) and from standard RL training (fixed environment, evolving policy). Here the environment (problem distribution) is itself learned and adversarially updated.

## Why this matters for evaluation

Static benchmarks (standard TSP/CVRP instances) underestimate solver weaknesses because solvers can be optimized for those specific distributions. Under distribution shift, performance collapses. ACEvo's co-evolved generator produces distributions with larger optimality gaps than standard benchmarks — revealing weaknesses static benchmarks structurally conceal.

Implication: any LLM algorithm synthesis pipeline that evaluates solvers only on static benchmarks is measuring static-distribution performance, not distribution-shift robustness. The evaluation environment should co-evolve with the agent being evaluated.

## Founding source

[[2026-08-11-acevo-adversarial-co-evolution-of-problem-distributions-and]] (ACEvo, arXiv:2506.02594). Instantiated on TSP, OP, CVRP routing problems. Abstract only — treat findings as preliminary.

## Connections

- [[jarvis]] — design axis for JARVIS research agents evaluated on distribution-shift robustness; adaptive evaluation environment as a candidate upgrade over static benchmark evaluation
- [[auctus-systems-and-ops]] — applicable when Auctus client builds involve optimization under evolving constraints (logistics, scheduling pipelines, compliance sequencing)
- [[agentic-rl-training]] — sibling paradigm: adversarial co-evolution adds a training-distribution axis alongside lite-virtual-world RL (LiteResearcher) and dual-role bootstrapping (Role-Agent)
- [[agentic-evaluation]] — D25: adaptive evaluation environment generation as the response to static benchmark inadequacy under distribution shift
- [[neuro-symbolic-planning]] — routing application domain overlap (TSP/CVRP vs NeSy-Route's constrained geospatial routing)
