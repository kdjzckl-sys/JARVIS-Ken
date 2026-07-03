---
title: Conformal Policy Control
type: concept
created: 2026-07-03
last_updated: 2026-07-03
sources: [2026-07-03-conformal-policy-control]
tags: [ai-safety, conformal-prediction, safe-exploration, policy-control]
status: stub
---

# Conformal Policy Control

A deployment-time safety mechanism for AI agents: use any known-safe reference policy as a probabilistic regulator for an optimized but untested new policy. Conformal calibration on data from the reference policy determines how aggressively the new policy can deviate from reference behavior, while provably enforcing the user's declared risk tolerance with finite-sample statistical guarantees.

Introduced in arXiv:2603.02196 as a new "policy control" setting within conformal prediction. Extends prior conformal prediction theory to non-monotonic bounded loss functions. Requires no model-class assumptions and no user-tuned hyperparameters. Empirically validated on natural language QA and biomolecular engineering.

## Why it matters for JARVIS and Auctus

JARVIS iterates agent configurations (`.claude/agents/` skill files). CPC offers a formal frame for deployment-time risk management on these iterations — bounding how aggressively a revised config can differ from a known-stable baseline while enforcing a declared risk tolerance. Complements [[llm-agent-skill-revision]] (which addresses *what* to revise) by bounding *how much* is safe to change per deploy.

For Auctus multi-agent client builds in high-stakes domains (healthcare admin, compliance workflows), CPC is the first deployment-time probabilistic safety mechanism in the wiki — distinct from the pre-deployment delivery checklist surfaces and from the framework-layer deductive safety of [[containment-verification]].

## Key distinction from adjacent concepts

- vs **[[containment-verification]]**: CPC is probabilistic + statistical (data-driven finite-sample bounds); containment verification is deductive + formal (Dafny proof, framework-layer). Different layers of the safety stack — complementary, not competing.
- vs **[[llm-reward-hacking]]**: Pessimism's Paradox (DPO β conservatism) addresses offline training dynamics; CPC addresses deployment-time behavioral budgeting. Both reason about the cost of conservatism, at different points in the lifecycle.

## Connections

- [[jarvis]] — entity; applies to iterative agent config updates; pairs with [[llm-agent-skill-revision]]
- [[auctus-systems-and-ops]] — entity; deployment-time safe-exploration design axis for high-stakes client builds
