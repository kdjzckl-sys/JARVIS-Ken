---
title: Actor-Critic Pairing Asymmetry
type: concept
created: 2026-08-13
last_updated: 2026-08-13
sources: [2026-08-12-when-does-critique-improve-ai-assisted-theoretical-physics-s]
tags: [multi-agent, actor-critic, critique, agentic-reasoning]
status: stub
---

# Actor-Critic Pairing Asymmetry

The empirical finding that critique strategy effectiveness in Actor-Critic loops is **pairing-conditional**, not strategy-universal. The same feedback type (constructive, lenient, strict, adversarial) produces different — sometimes opposite — outcomes depending on whether the Actor and Critic are from the same model family or are capability-asymmetric.

## The two pairing regimes

**Asymmetric pairing** (weak Actor, strong Critic — e.g. Claude Haiku Actor guided by Claude Sonnet Critic): constructive feedback improves mean-score outcomes. The performance gap between Actor and Critic creates a productive learning gradient — the Critic has genuine epistemic authority the Actor lacks.

**Same-family pairing** (Actor and Critic from the same model family, e.g. DeepSeek-R1 8B and 70B variants): feedback strategy effects are weaker overall. Lenient feedback is sometimes favored; strict and adversarial feedback are not beneficial. The capability gap is smaller, reducing the value of authoritative critique.

## Scale does not substitute for pairing

Increasing model scale within a single family (8B→70B DeepSeek-R1) improves performance on easier problems but does not remove the hardest bottleneck. Scale is not a substitute for pairing-aware critique design.

## Design implication

When deploying an Actor-Critic loop:
1. **Identify the pairing regime first.** Asymmetric (cross-model-tier) or same-family?
2. **Match feedback strategy to regime.** Constructive feedback for asymmetric; lenient default for same-family; avoid strict/adversarial in same-family contexts.
3. **Don't assume strategy generalizes.** A feedback type that helps in asymmetric deployment may be neutral or harmful in same-family deployment.

## Founding source

arXiv:2605.06772v2 (SCALAR, paper #75 in the JARVIS multi-agent cluster). Abstract only — treat as preliminary pending full paper; domain-specificity (theoretical physics) means generalization to other task types requires verification.

## Connections

- [[jarvis]] — entity; JARVIS dispatch chains are typically asymmetric pairings (strong coordinator + lighter worker agents); constructive feedback is the recommended mode per SCALAR
- [[auctus-systems-and-ops]] — entity; mixed-capability model tiers in client builds constitute asymmetric pairings — constructive feedback design applies
- [[multi-agent-debate]] — concept; D5 in multi-agent-debate (pairing-conditioned critique); complements M3MAD-Bench's collaborative>adversarial finding (D3) by adding the pairing structure as the moderating variable
- [[agentic-evaluation]] — concept; D26 — Actor-Critic pairing asymmetry as evaluation variable
- [[2026-08-12-when-does-critique-improve-ai-assisted-theoretical-physics-s]] — founding source

# TODO: source needed
Full SCALAR paper for per-problem breakdown, exact score differences across pairing conditions, and whether the hardest-bottleneck finding holds across task domains beyond theoretical physics.
