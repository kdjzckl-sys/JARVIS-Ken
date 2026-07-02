---
title: Markov Decision Processes
type: concept
created: 2026-07-01
last_updated: 2026-07-01
sources: [2026-07-01-prospect-theory-behavior-from-bellman-optimality-in-mdps-wit]
tags: [reinforcement-learning, decision-theory, ai, control-theory]
status: stub
---

# Markov Decision Processes (MDPs)

The standard mathematical framework for sequential decision-making under uncertainty. Characterized by (S, A, T, R, β): state space S, action space A, transition function T(s'|s,a), reward function R(s,a), discount factor β ∈ (0,1).

**Bellman optimality**: the optimal value function V* satisfies the recursive equation V*(s) = max_a [R(s,a) + β · Σ T(s'|s,a) · V*(s')]. The optimal policy π* is the arg-max over actions at each state.

MDPs underlie reinforcement learning, robotics control, and any sequential agentic decision problem. Tabular Q-learning is a model-free algorithm that learns V* from interaction without knowing T.

## Catastrophic absorbing states (arXiv:2606.00970)

(2026-07-01-prospect-theory-behavior-from-bellman-optimality-in-mdps-wit) adds the structural insight: when S contains an absorbing catastrophic state (zero reward forever once entered), Bellman optimality produces prospect-theory-like signatures (S-shaped value, λ* > 1, reflection effect) without behavioral assumptions. The catastrophic absorber acts as a hard boundary condition that distorts the value landscape around states near it.

This is relevant to any agentic system — including [[jarvis]] — where certain states are practically irreversible (data loss, unrecoverable configuration errors, security breaches). Under optimal policy, such systems will exhibit structured risk-sensitivity near those states as a mathematical consequence of optimization, not an emergent behavioral quirk.

## TODO: primary source needed

Sutton, R.S. & Barto, A.G. *Reinforcement Learning: An Introduction* (2nd ed., 2018). Not yet ingested.

## Connections

- [[jarvis]] — multi-agent agentic systems are MDP-grounded or RL-adjacent; catastrophic-state behavior insight applies
- [[prospect-theory]] — the behavioral theory whose signatures emerge from MDP structure under catastrophic states
