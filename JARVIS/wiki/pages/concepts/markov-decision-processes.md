---
title: Markov Decision Processes
type: concept
created: 2026-07-01
last_updated: 2026-10-19
sources: [2026-10-19-oscc-certified-observation-safe-coupling-optimization-for-gr, 2026-07-01-prospect-theory-behavior-from-bellman-optimality-in-mdps-wit, 2026-07-10-multi-modal-multi-environment-machine-teaching-for-robust-re, 2026-08-25-reinforcing-the-worlds-edge-a-continual-learning-problem-in, 2026-09-17-social-laws-for-multi-agent-coordination-in-stochastic-envir]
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

## Reward learning via IRL (arXiv:2607.08647)

(2026-07-10-multi-modal-multi-environment-machine-teaching-for-robust-re) adds the reward-learning axis: when the reward R(s,a) is unknown and must be inferred from human feedback (inverse reinforcement learning), demonstrations in a single MDP entangle reward information with that environment's transition structure — causing the inferred reward to overfit and fail when the agent is deployed in a new environment with different dynamics. **load-bearing**: comparison feedback (pairwise preferences) imposes strictly stronger global constraints on the inferred reward than demonstrations or other modalities in the unlimited-data regime, making comparisons the optimal modality for cross-environment reward generalization. A hierarchical machine teaching algorithm — greedily selecting environments that expose complementary reward constraints, then querying low-cost feedback within them — substantially reduces regret and improves held-out-environment generalization vs uniform baselines.

This pairs with the catastrophic-absorbing-states insight: under a *known* reward with catastrophic absorbers, Bellman optimality produces prospect-theory-like behavior; under an *unknown* reward inferred via IRL, modality choice and environment coverage determine whether the inferred reward generalizes. Two complementary lenses on MDP reward structure. See [[reward-learning-irl]].

## Decentralized Markov games and the focal-agent continual RL problem (arXiv:2603.06813)

(2026-08-25-reinforcing-the-worlds-edge-a-continual-learning-problem-in) extends the single-agent MDP setting to decentralized multi-agent Markov games. The joint game is stationary, but the focal agent's effective rewards and dynamics drift as peers update their policies — each peer's policy update induces a new MDP for the focal agent. The invariant core (see [[invariant-core]]) represents reusable structure in successful focal trajectories; the conditioning theorem bounds how fast it degrades: drift ε → coverage loss ≤ ε/p₀ (sharp). This connects the formalism of MDPs to the continual RL literature via a certifiable survival horizon.

## Social-law robustness verification via MDP reduction (arXiv:2609.18929)

(2026-09-17-social-laws-for-multi-agent-coordination-in-stochastic-envir) adds a third use of MDP formalism: verifying that a proposed social law achieves α-robustness in a stochastic, reward-based multi-agent environment. Robustness verification reduces to solving a series of MDPs — each MDP in the series corresponds to a scenario the social law must survive. If the series is solvable with values ≥ α for every agent, the law is α-robust. This makes social-law design a first-class MDP application, using the same tooling (value iteration, policy gradient) as standard RL. See [[social-laws-multi-agent]] and [[alpha-robustness]] for the coordination design concepts this enables.

## Counterfactual coupling in imperfect-information Markov games (arXiv:2609.33543)

<!-- source added 2026-10-19: 2026-10-19-oscc-certified-observation-safe-coupling-optimization-for-gr (OSCC extends imperfect-information Markov games with certified coupling primitives for policy-gradient optimization) -->

(2026-10-19-oscc-certified-observation-safe-coupling-optimization-for-gr) adds a coupling layer on top of imperfect-information Markov game structure. In multi-action GRPO-style training, naive common-random-number (CRN) coupling of rollouts violates the information-state partition of the game — either by revealing hidden state or by synchronizing policy randomness across branches that diverged. OSCC defines five admissibility criteria that make a coupling legal under the MDP/Markov-game information structure, then identifies the correct optimization target: for marginal-preserving couplings, policy-gradient noise is governed by policy-Jacobian-weighted off-diagonal return covariance, not raw return-contrast variance. This is a structural result about Markov game gradient estimators, not a hyperparameter choice. See [[counterfactual-coupling]] for the full coupling framework.

## Connections

- [[jarvis]] — multi-agent agentic systems are MDP-grounded or RL-adjacent; catastrophic-state behavior insight applies; reward-learning axis adds alignment methodology; decentralized Markov game framing applies to the JARVIS fleet
- [[prospect-theory]] — the behavioral theory whose signatures emerge from MDP structure under catastrophic states
- [[reward-learning-irl]] — concept hub for IRL and multi-environment machine teaching; this page is the MDP formalism backbone
- [[llm-reward-hacking]] — downstream of IRL: once a reward is learned, it can be exploited; reward hacking is the post-learning failure mode
- [[invariant-core]] — reusable focal-agent structure whose degradation rate is bounded by the conditioning theorem
- [[continual-rl-multi-agent]] — problem framing that elevates the MDP non-stationarity to a certifiable continual RL problem
- [[social-laws-multi-agent]] — coordination rules whose robustness is verified by solving a series of MDPs
- [[alpha-robustness]] — the utility-retention measure certified by MDP reduction
- [[counterfactual-coupling]] — certified coupling class (OSCC) for policy-gradient optimization in imperfect-information Markov games; five admissibility criteria; gradient-noise governed by policy-Jacobian-weighted off-diagonal return covariance
