---
title: Prospect Theory
type: concept
created: 2026-07-01
last_updated: 2026-07-01
sources: [2026-07-01-prospect-theory-behavior-from-bellman-optimality-in-mdps-wit]
tags: [behavioral-finance, decision-theory, risk, psychology, finance]
status: stub
---

# Prospect Theory

Kahneman and Tversky's (1979) descriptive model of decision-making under risk. Replaces expected utility theory's normative account with an empirically grounded model of how humans actually choose between probabilistic outcomes.

## Core signatures

- **S-shaped value function**: concave for gains (risk-averse above the reference point), convex for losses (risk-seeking below it).
- **Loss aversion**: losses loom larger than equivalent gains; loss-aversion coefficient λ > 1 (typically cited ~2.25 in the original study).
- **Probability weighting**: overweighting of small probabilities, underweighting of medium/large — a separate behavioral anomaly (not derived from the MDP paper below).
- **Reflection effect**: risk preference reverses across the gain/loss mirror — the same person who avoids risk for gains seeks it for losses of the same magnitude.

## Structural derivation (arXiv:2606.00970)

(2026-07-01-prospect-theory-behavior-from-bellman-optimality-in-mdps-wit) shows that all three non-probability-weighting signatures — S-shaped value, λ* > 1, and reflection-effect policy reversal — emerge from standard Bellman optimality in MDPs with catastrophic absorbing states, without behavioral assumptions. The mechanism is the boundary condition imposed by the catastrophic absorber, not utility curvature or framing. This converts prospect-theory-like behavior from a human cognitive anomaly into a structural prediction of optimal control under catastrophic risk.

Design implication for [[jarvis]]: any MDP-grounded or RL-adjacent agent facing irreversible failure modes will exhibit these risk-preference patterns under optimal policy — risk-aversion near catastrophe in growth regimes, risk-seeking near catastrophe in decline regimes.

Design implication for [[finance-career]]: the behavioral account (Kahneman-Tversky) and the structural account (Bellman + absorber) are now complementary explanations of the same observed signatures. Knowing both is S&T-relevant.

## TODO: primary source needed

Kahneman, D. & Tversky, A. (1979). "Prospect theory: An analysis of decision under risk." *Econometrica*, 47(2), 263–292. Not yet ingested.

## Connections

- [[finance-career]] — behavioral finance core concept; relevant to S&T career track
- [[jarvis]] — MDP-structural derivation implies risk-sensitive optimal behavior under catastrophic states
- [[markov-decision-processes]] — the formal framework through which the structural derivation runs
