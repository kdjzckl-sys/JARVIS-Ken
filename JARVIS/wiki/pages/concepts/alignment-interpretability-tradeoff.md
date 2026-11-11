---
title: Alignment–Interpretability Trade-off
type: concept
created: 2026-09-02
last_updated: 2026-11-11
sources: [2026-09-02-mechanism-design-for-alignment-and-control, 2026-11-11-causal-concept-explanations-for-deep-neural-models]
tags: [ai-safety, alignment, interpretability, mechanism-design, xai, causal]
status: stub
---

# Alignment–Interpretability Trade-off

A structural tension in AI system design identified in arXiv:2609.01595: within the mechanism-design framework for AI alignment, **alignment and interpretability are substitutes in the instrument but complements in value**.

- **Substitutes in the instrument**: increasing interpretability (legibility of agent reasoning) reduces the need for alignment-verification mechanisms and vice versa — you can trade one for the other when designing the incentive structure.
- **Complements in value**: from the principal's perspective, having both aligned AND interpretable agents is worth more than the sum of each alone — the value of interpretability is higher when the agent is aligned, and alignment is more valuable when the agent is interpretable.

## Why this matters

The substitution relationship means you cannot naively optimize both simultaneously on the same mechanism instrument — pushing harder on one instrument reduces the marginal payoff of the other. The complementarity on the value side means the social optimum still wants both, but the path to it requires careful mechanism design rather than independent optimization.

## First source in this wiki (arXiv:2609.01595 — application ii)

Abstract only. The formal claim (substitute-in-instrument, complement-in-value) is stated without the proof machinery here; the full characterization is in the paper.

## Advancing the interpretability side: causal vs. correlational

CCW-Net (arXiv:2611.14407, 2026-11-11-causal-concept-explanations-for-deep-neural-models) advances the interpretability instrument from correlational to causal via interventional mediation analysis. Standard concept-based explanations can appear correct while being neither necessary nor sufficient for the model's output; CCW-Net enforces necessity, sufficiency, and independence as formal training criteria. This strengthens the value-complementarity claim: a causal interpretability instrument is worth more as a substitution mechanism than a merely correlational one. See [[causal-concept-explanation]].

## Connections

- [[mechanism-design-alignment]] — the formal framework that surfaces this trade-off
- [[activation-steering]] — runtime interpretability mechanism; this trade-off is relevant to how much alignment oversight the interpretability mechanism can substitute for
- [[causal-concept-explanation]] — CCW-Net: a causal interpretability method, advancing the instrument from correlational
- [[auctus-systems-and-ops]] — Auctus client deliverables face this trade-off when choosing between interpretable-but-weaker models and aligned-but-opaque models
- [[jarvis]] — agent fleet design: corrigibility vs interpretability as instrument choices
