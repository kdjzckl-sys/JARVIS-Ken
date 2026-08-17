---
title: "ACEvo: Adversarial Co-Evolution of Problem Distributions and Solvers for Combinatorial Optimization"
type: source
created: 2026-08-11
last_updated: 2026-08-11
sources: []
tags: [combinatorial-optimization, adversarial-curriculum, llm-algorithm-synthesis, agentic-rl-training]
status: stub
raw: raw/web/2026-08-11-acevo-adversarial-co-evolution-of-problem-distributions-and.md
source_id: 2026-08-11-acevo-adversarial-co-evolution-of-problem-distributions-and
author: unknown
published: 2025-06
url: https://arxiv.org/abs/2506.02594
---

# ACEvo: Adversarial Co-Evolution of Problem Distributions and Solvers for Combinatorial Optimization

arXiv:2506.02594v2 (cs.AI, published 2025-06, ingested 2026-08-11). Abstract only.

LLMs are increasingly used to synthesize heuristic programs for combinatorial optimization, but existing pipelines optimize solvers against fixed benchmark distributions. ACEvo closes the loop: two LLM-authored executable programs — a heuristic solver and a problem generator — co-evolve adversarially in a closed loop. The generator proposes increasingly challenging instances; the solver is refined on the evolving distribution. Result: an automated adversarial curriculum for both program design and evaluation, where the evaluation environment is itself a learned, dynamically calibrated artifact.

Instantiated on routing problems: Travelling Salesman Problem (TSP), Orienteering Problem (OP), and Capacitated Vehicle Routing Problem (CVRP).

## Key claims

- **load-bearing**: "Closed-loop co-evolution is a promising paradigm for using language models not only to generate algorithms, but also to construct adaptive evaluation environments." The generator-solver co-evolution makes the evaluation distribution itself dynamic and adversarially calibrated — not a fixed dataset.
- ACEvo produces instance distributions that consistently induce larger optimality gaps than standard benchmarks — meaning static benchmarks systematically conceal solver weaknesses.
- Solver programs trained under ACEvo outperform those obtained from static-training baselines under distribution shift.
- ACEvo serves as a testbed for studying LLM-based algorithm design under evolving distributions: reflective mutation, adversarial feedback, and co-adaptation emerge in the evolution of both generators and solvers.

## Connections

- [[jarvis]] — multi-agent cluster paper #72; adaptive evaluation environment paradigm for JARVIS research + dispatch agents
- [[auctus-systems-and-ops]] — combinatorial optimization methods applicable to Auctus client builds (logistics sequencing, scheduling, constraint satisfaction under evolving conditions)
- [[agentic-rl-training]] — third source; adversarial co-evolution adds a distinct training-distribution axis alongside lite-virtual-world RL (LiteResearcher, fixed environment) and dual-role bootstrapping (Role-Agent, fixed environment / self-generated reward signal)
- [[adversarial-curriculum-design]] — founding source for this concept
- [[agentic-evaluation]] — D25 (adaptive evaluation environment generation): static benchmarks obscure solver weaknesses under distribution shift; co-evolving generators are the adaptive evaluation paradigm
- [[neuro-symbolic-planning]] — routing domain overlap (TSP/OP/CVRP vs NeSy-Route's constrained geospatial routing and LEGO-Puzzles' tabletop planning)
