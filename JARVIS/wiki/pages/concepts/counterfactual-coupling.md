---
title: Counterfactual Coupling
type: concept
created: 2026-10-19
last_updated: 2026-10-19
sources: [2026-10-19-oscc-certified-observation-safe-coupling-optimization-for-gr]
tags: [policy-gradient, reinforcement-learning, imperfect-information, grpo]
status: stub
---

# Counterfactual Coupling

Technique for constructing paired rollouts that compare counterfactual actions (what the agent *did* versus what it *could have done*) using shared randomness — reducing gradient variance in policy optimization without introducing bias.

## The imperfect-information problem

In perfect-information environments, common-random-number (CRN) coupling is straightforward. In imperfect-information environments (partial observability, hidden state, multi-agent settings), naive CRN constructions fail in two ways:
1. They may expose hidden state that agents should not observe, violating the environment's information structure.
2. They may synchronize policy randomness across branches, misalign chance events after counterfactual histories diverge, or couple in ways that are invalid under the declared information-state partition.

## OSCC admissibility criteria (founding source)

OSCC (arXiv:2609.33543) defines an admissible coupling class through five criteria:
1. **Marginal preservation** — each branch's marginal distribution is unchanged by the coupling.
2. **Information-state safety** — the coupling does not reveal hidden state to the acting agent.
3. **Branch-local policy randomness** — policy randomness after a branch point is drawn independently per branch.
4. **Semantic event alignment** — chance events are aligned only when semantically the same event occurs in both branches.
5. **Trace-before-oracle replay** — coupling decisions are made from the trace, not from privileged oracle access.

## Gradient-aware criterion

The key theoretical result: for marginal-preserving couplings, **policy-gradient noise changes are determined by policy-Jacobian-weighted off-diagonal return covariance**, not raw return-contrast variance. This means minimizing return-contrast variance (the naive objective) is the wrong target — the correct objective is minimizing gradient-noise trace, which depends on the local policy geometry.

## OSCC-Select

Calibration-only selector choosing among four strategies — independent, root-only, continuation-only, fully coupled — using separate safety certificates and gain certificates. Gain target: projected gradient noise minus measured physical sampling cost. Falls back to independent sampling when a simultaneous lower confidence bound does not certify improvement. Certification rises from 0.327 (64 calibration groups) to 0.995 (2,048 groups).

## Empirical results (Leduc poker)

On 100,000 fixed-root Leduc comparisons, fully coupled CP-GRPO reduces return-contrast variance from 41.1158 to 18.1441 (55.87%) while preserving declared branch marginals. With three actions, gradient-noise trace 0.0783 (OSCC-Select: continuation coupling) vs. 0.0917 (return-variance selection) — gradient-aware objective outperforms naive variance minimization.

## Related

- [[agentic-rl-training]] — 16th axis; OSCC extends the GRPO cluster with a certified coupling primitive
- [[markov-decision-processes]] — formal imperfect-information Markov game framework
- [[auctus-systems-and-ops]] — delivery surface: Auctus multi-agent builds training agents with GRPO in partial-observability settings
- [[jarvis]] — applies to RL-trained JARVIS agents using counterfactual comparisons
