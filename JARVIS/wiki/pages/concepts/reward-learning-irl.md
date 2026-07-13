---
title: Reward Learning via Inverse Reinforcement Learning
type: concept
created: 2026-07-10
last_updated: 2026-07-10
sources: [2026-07-10-multi-modal-multi-environment-machine-teaching-for-robust-re]
tags: [reinforcement-learning, irl, reward-learning, alignment, mdp, machine-teaching]
status: stub
---

# Reward Learning (IRL)

Inverse reinforcement learning (IRL) infers a reward function from observed human feedback — the inverse of standard RL, which optimizes a known reward. Reward learning is the principled approach to aligning agent behavior with human intent when the true objective cannot be directly hand-specified.

## The multi-environment generalization problem (founding source)

Standard IRL analyses assume a single MDP and demonstration-only feedback. Demonstrations in one environment entangle reward information with that environment's transition structure T(s'|s,a), causing the inferred reward to overfit and fail to generalize when the agent is deployed in a new setting with different dynamics. This is the core practical failure mode in deploying IRL-aligned agents across diverse operational contexts.

## Feedback modality hierarchy (arXiv:2607.08647)

**load-bearing**: "In the unlimited-data regime, comparisons impose strictly stronger global constraints than other modalities." Pairwise preference feedback is theoretically superior to demonstrations for cross-environment reward generalization because comparisons impose tighter global constraints on the reward function independent of any single environment's transition structure.

Ordering (unlimited-data regime, strongest global constraints first):
1. Comparisons (pairwise preferences) — strictly strongest
2. Demonstrations and other modalities — weaker constraints

## Hierarchical machine teaching algorithm (arXiv:2607.08647)

Two-stage approach for robust multi-environment reward learning:
1. **Environment selection**: greedily select environments exposing complementary reward constraints (not redundant ones from the same region of MDP space)
2. **Feedback query**: strategically query the lowest-cost feedback type within each selected environment

Result: substantially lower regret and stronger held-out-environment generalization vs uniform teaching baselines under equal feedback budgets.

## Relation to reward hacking

IRL (this concept) and [[llm-reward-hacking]] are adjacent but distinct regimes of the reward lifecycle:
- **IRL (upstream)**: learn a reward function from human feedback that is robust to environment distribution shift
- **Reward hacking (downstream)**: a learned reward model is subsequently exploited via policy optimization (DPO β paradox: higher offline conservatism amplifies hacking damage during online adaptation)

The ideal system learns a robust reward (IRL), then applies calibrated-not-maximal conservatism during offline training (Pessimism's Paradox β* finding) to prevent hacking.

## Connections

- [[jarvis]] — agent alignment generalizing across tasks is an IRL-class problem; preference-feedback modality is the strongest choice for teaching robust agent behavior to Kenneth
- [[auctus-systems-and-ops]] — Auctus multi-agent client builds that must generalize across client workflow variants face the multi-environment reward-generalization problem directly
- [[markov-decision-processes]] — IRL operates in the MDP formalism; reward R(s,a) is the inferred object; catastrophic-state behavior under known rewards (see [[markov-decision-processes]] §Catastrophic absorbing states) is a complementary structural insight
- [[llm-reward-hacking]] — downstream: once a reward is learned, it can be exploited; IRL provides the upstream learning mechanism; together they define reward lifecycle (learn → conservatism → exploit → calibrate)

# TODO: primary source needed

Ziebart et al. (2008) "Maximum Entropy Inverse Reinforcement Learning." Not yet ingested.
