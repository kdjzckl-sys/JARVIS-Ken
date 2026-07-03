---
title: Conformal Policy Control (arXiv:2603.02196)
type: source
created: 2026-07-03
last_updated: 2026-07-03
sources: []
raw: raw/web/2026-07-03-conformal-policy-control.md
source_id: 2026-07-03-conformal-policy-control
author: unknown
published: unknown
url: https://arxiv.org/abs/2603.02196
tags: [ai-safety, conformal-prediction, policy-control, safe-exploration, agentic-systems]
status: draft
---

# Conformal Policy Control (arXiv:2603.02196)

arXiv:2603.02196v3 (cs.AI). Auto-clipped 2026-07-03. Abstract only — full paper not clipped.

## Summary

Conformal Policy Control (CPC) is a deployment-time safety mechanism for AI agents exploring beyond a known-safe reference policy. The mechanism: run conformal calibration on data drawn from the safe reference policy to compute a bound on how much the new, optimized policy can deviate from reference behavior, then enforce that bound at deployment. This provably guarantees the user's declared risk tolerance is met with finite-sample statistical guarantees. Unlike conservative optimization methods, CPC requires no assumptions about the correct model class and no user-tuned hyperparameters. Unlike prior conformal prediction methods, the theory extends to non-monotonic bounded loss functions and introduces a new "policy control" problem setting.

Experiments range from natural language question answering to biomolecular engineering — the method is domain-agnostic.

## Key claims

- **Safe exploration is possible from the first moment of deployment** — no burn-in period during which the agent operates without safety bounds while gathering calibration data. **load-bearing**
- **Conformal calibration on reference-policy data converts a declared risk tolerance into a binding constraint on policy deviation** — the probability of exceeding the declared tolerance is provably bounded with finite-sample guarantees. **load-bearing**
- Finite-sample guarantees hold for non-monotonic bounded loss functions — prior conformal prediction theory required monotonic loss.
- The method requires no assumed model class and no user-tuned hyperparameters — unlike conservative optimization methods that assume one or both.
- Safe exploration can improve performance (not merely preserve it) — empirically demonstrated.

## Quotes worth preserving

> "An agent must try new behaviors to explore and improve. In high-stakes environments, an agent that violates safety constraints may cause harm and must be taken offline, curtailing any future interaction."

> "Conformal calibration on data from the safe policy determines how aggressively the new policy can act, while provably enforcing the user's declared risk tolerance."

> "...safe exploration is not only possible from the first moment of deployment, but can also improve performance."

## Connections

- [[jarvis]] — entity; paper #27 in the JARVIS multi-agent safety cluster. JARVIS iterates agent configurations (`.claude/agents/` skill files) against a stable reference behavior — CPC offers a deployment-time probabilistic safety frame for validating how aggressively revised configs can deviate from the known-working baseline. Directly complements [[llm-agent-skill-revision]] (SkillRevise addresses *what* to revise; CPC bounds *how much* is safe to change at once).
- [[auctus-systems-and-ops]] — entity; new safe-exploration design insight for Auctus multi-agent client deliverables in high-stakes environments (healthcare admin, compliance-sensitive workflows). CPC provides the first deployment-time probabilistic safety mechanism in the wiki — distinct from the existing eleven delivery checklist surfaces, which are mostly pre-deployment audits.
- [[conformal-policy-control]] — concept page; this source is the founding source.
- [[containment-verification]] — concept; complementary paradigm. Containment verification is deductive + framework-layer (Dafny formal proof, alignment-independent); CPC is probabilistic + deployment-time (conformal calibration, data-driven). Different layers of the safety stack — not competing.
- [[llm-reward-hacking]] — concept; orthogonal. Pessimism's Paradox addresses offline training conservatism (DPO β); CPC addresses deployment-time exploration budgeting. Both reason about the cost of conservatism, but at different points in the model lifecycle.
