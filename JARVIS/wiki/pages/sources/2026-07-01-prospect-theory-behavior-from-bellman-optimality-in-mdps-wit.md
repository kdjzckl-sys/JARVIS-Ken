---
title: "Prospect-Theory Behavior from Bellman Optimality in MDPs with Catastrophic States"
type: source
created: 2026-07-01
last_updated: 2026-07-01
source_id: 2026-07-01-prospect-theory-behavior-from-bellman-optimality-in-mdps-wit
raw: raw/web/2026-07-01-prospect-theory-behavior-from-bellman-optimality-in-mdps-wit.md
author: unknown
published: 2026-07-01
url: https://arxiv.org/abs/2606.00970
sources: []
tags: [prospect-theory, mdp, behavioral-finance, risk, decision-theory, cs-ai]
status: draft
---

# Prospect-Theory Behavior from Bellman Optimality in MDPs with Catastrophic States

arXiv:2606.00970v2 (cs.AI). Abstract only — full paper not clipped.

## Summary

A formal theorem: when a standard Markov decision process contains an absorbing catastrophic state, Bellman optimality alone produces three signatures of prospect theory — even when rewards are linear and the agent has no utility curvature, probability weighting, or framing dependence. The mechanism is purely structural: the boundary condition imposed by the catastrophic absorber distorts value estimates in ways that mimic the behavioral anomalies Kahneman-Tversky documented in human subjects. Tested across 495 configurations; verified to hold under tabular Q-learning (model-free agent reproduces V* at correlation 0.98 in growth regime and 1.00 in decline) and under stochastic transitions with Gaussian, heavy-tailed Student-t₃, and asymmetric skew-normal noise up to 50% of step size.

## Key claims

- **load-bearing** — Absorbing failure states are a sufficient structural mechanism for prospect-theory-like behavior under optimal control. No behavioral assumptions required.
- S-shaped value function: convex near catastrophe (risk-seeking in decline), concave in the far field (risk-averse in growth).
- Endogenous loss-sensitivity coefficient λ*(S) > 1 emerges from the boundary — not from asymmetric payoffs.
- Reflection-effect policy reversal: optimal policy plays *safe* near catastrophe in positive-drift (growth) regimes despite the risky action's higher immediate expected value; plays *risky* near catastrophe in negative-drift (decline) regimes despite the safe action's lower immediate expected loss.
- Closed-form for asymptotic loss-aversion plateau λ̄ = f(p, r, β) matches numerical solutions at R² = 0.999.
- Asymmetry share of λ̄ above unity: median 4.6% at r = 1.25, 13.9% at r = 2; boundary contribution exceeds asymmetry contribution in every cell tested.
- Robust to stochastic transitions: asymptotic plateau tracks closed-form within 0.41% for safe-channel noise, within 9.6% for risky-channel or both-channel noise.

One source, abstract only — treat structural claim as preliminary until full paper verified.

## Connections

- [[jarvis]] — JARVIS dispatches MDP-grounded or RL-adjacent agents; when those agents face catastrophic absorbing states (irreversible data loss, security breach, system corruption), this theorem predicts risk-sensitive behavior under optimal control — a structural design insight for catastrophic-state handling, not a choice the agent makes.
- [[finance-career]] — prospect theory (Kahneman-Tversky) is foundational behavioral finance; this paper provides a structural derivation of PT signatures from first principles; core conceptual toolkit for S&T track.
- [[prospect-theory]] — concept hub; this paper is the founding source; adds the MDP-structural derivation as a companion to classical behavioral explanation.
- [[markov-decision-processes]] — the formal framework the paper operates in; see stub for background.
