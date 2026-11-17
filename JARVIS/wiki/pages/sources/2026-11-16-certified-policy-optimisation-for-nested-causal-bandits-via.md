---
title: "Certified Policy Optimisation for Nested Causal Bandits via PAC-Bayes Risk"
type: source
created: 2026-11-16
last_updated: 2026-11-16
sources: []
tags: [rl, causal-inference, bandits, pac-bayes, deployment-certification, agentic-systems]
status: stub
raw: raw/web/2026-11-16-certified-policy-optimisation-for-nested-causal-bandits-via.md
source_id: 2026-11-16-certified-policy-optimisation-for-nested-causal-bandits-via
author: unknown
published: unknown
url: https://arxiv.org/abs/2605.29788
---

## Summary

Introduces Nested Contextual Causal Bandits (NCCBs) — a hierarchical SCM where each level's action sets the next level's context distribution, formalizing the causal coupling between strategic and tactical decision timescales that standard bandit and RL theory does not capture. Proposes Nested Causal Thompson Sampling (NCTS), which draws a mechanism-factorised belief per episode and acts recursively under it. Main theoretical result: a causal PAC-Bayesian excess-risk bound that certifies any candidate deployment policy from historic data alone, off-policy and anytime, directly answering: "can we trust this agent here, and at what risk?" Establishes progressive certified handover — a safe-deployment method where each timescale independently flips from a legacy controller to NCTS once gains are certifiable. Experiments on a hierarchical SCM show factorised SCM-mechanism posterior transfers significantly better zero-shot under exogenous distribution shifts than matched RFF-GP joint regression, recursive meta-to-inner commit dominates joint-commit in distribution, and the certificate contracts as offline data accumulates.

## Key claims

- **load-bearing**: NCCBs formalize multi-timescale causal coupling that standard bandit and RL theory does not capture — a strategic decision causally shapes the context for every subsequent tactical decision.
- **load-bearing**: "We establish progressive certified handover, a safe-deployment method: each timescale flips from a legacy controller to NCTS when gains can be certified, independently of the others."
- The causal PAC-Bayesian bound certifies any candidate deployment policy from historic data alone, off-policy and anytime.
- Factorised SCM-mechanism posterior transfers significantly better zero-shot under exogenous distribution shifts than joint regression on the same function class.
- Recursive meta-to-inner commit significantly dominates the joint-commit alternative in distribution.
- Certificate contracts as offline data accumulates — anytime certification improves monotonically with data.

## Connections

- [[auctus-systems-and-ops]] — agentic delivery surface; NCCB hierarchical structure maps to multi-stage Auctus workflows (strategy → tactical execution). D144 in [[agentic-evaluation]]. Paper #234 in JARVIS cluster. Auctus delivery surface #159.
- [[jarvis]] — JARVIS orchestrates hierarchical agent loops; NCCB structure and progressive certified handover are relevant to safe deployment of overnight loop components from run logs alone.
- [[agentic-rl-training]] — 21st axis; causal hierarchical bandit variant of the RL training cluster.
- [[nested-causal-bandits]] — primary concept hub for the NCCB problem class; founding source this paper.
- [[pac-bayes-policy-certification]] — concept hub for the causal PAC-Bayesian deployment certification method; founding source this paper.
