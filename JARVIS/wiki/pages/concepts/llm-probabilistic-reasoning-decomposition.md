---
title: LLM Probabilistic Reasoning Decomposition
type: concept
created: 2026-11-06
last_updated: 2026-11-06
sources: [2026-11-06-diagnosing-and-improving-probabilistic-reasoning-in-large-la]
tags: [probabilistic-reasoning, decision-theory, belief-formation, llm-evaluation]
status: stub
---

# LLM Probabilistic Reasoning Decomposition

# TODO: source needed beyond abstract — expand when full text is available.

A decision-theoretic framework for decomposing LLM performance on probabilistic decision tasks into two separable components.

## The two-component framework

**Component 1 — Belief formation**: the accuracy of beliefs the LLM forms from provided evidence. Measured independently of what the model does with those beliefs.

**Component 2 — Belief-to-action translation**: the accuracy with which the model translates its beliefs into actions that optimize a provided utility function. Measured against a known-ground-truth synthetic benchmark.

The decomposition is diagnostic: a model can fail at decision tasks by being miscalibrated (bad beliefs) or by translating accurate beliefs into suboptimal actions, or both. Single-metric evaluation cannot distinguish these.

## Key finding

RL interventions targeting one component improve that component but do not necessarily transfer to the other. Joint training improves both but requires matched formats between training and evaluation.

Corollary: strong downstream decision performance is not evidence of well-calibrated beliefs — a model can optimize actions without accurate intermediate beliefs.

## Relevance

- **Agentic system evaluation**: any JARVIS or Auctus agent evaluation that uses decision outcome as the sole metric cannot distinguish capability source; component-specific evaluation is required.
- **RL training scope**: format matching between training and evaluation is a hard constraint for joint improvement — training-eval format mismatch can negate the joint-training gain.

## Connections

- [[auctus-systems-and-ops]] — evaluation design implication for Auctus client decision-automation builds.
- [[jarvis]] — evaluation methodology for JARVIS agent training.
- [[agentic-evaluation]] — adjacent methodology cluster.
- [[agentic-rl-training]] — RL training characterization.
