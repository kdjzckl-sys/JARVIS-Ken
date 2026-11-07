---
title: "Diagnosing and Improving Probabilistic Reasoning in Large Language Models"
type: source
created: 2026-11-06
last_updated: 2026-11-06
source_id: 2026-11-06-diagnosing-and-improving-probabilistic-reasoning-in-large-la
raw: raw/web/2026-11-06-diagnosing-and-improving-probabilistic-reasoning-in-large-la.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2609.38005
sources: []
tags: [probabilistic-reasoning, decision-theory, reinforcement-learning, llm-evaluation, belief-formation]
status: stub
---

# Diagnosing and Improving Probabilistic Reasoning in Large Language Models

arXiv:2609.38005v3 (cs.AI). Auto-clipped 2026-11-06. Abstract only — no full text available.

## Summary

Proposes a decision-theoretic framework for evaluating LLM probabilistic reasoning. Decomposes decision loss into two components: (1) belief formation — forming accurate beliefs from provided evidence; and (2) belief-to-action translation — translating those beliefs into actions that optimize a provided utility function. Using a synthetic benchmark with known ground truth, the framework is applied to characterize probabilistic reasoning in frontier and open-source models. The paper then tests whether RL interventions targeting one or both components improve performance across three domains, whether improvements transfer across components and elicitation formats, and whether decision performance can improve without improvement in belief formation.

## Key claims

- **load-bearing** "Targeting one component of probabilistic reasoning redistributes decision loss, improving the target without necessarily transferring to others" — RL specialized to belief formation or decision translation alone leaves the other component unimproved.
- Jointly targeting belief formation and decision-making improves both but hinges on matched formats between training and evaluation — format mismatch can negate the joint-training benefit.
- Decision performance can improve without improvement in belief formation (the two components are partially decoupled) — this means strong downstream task performance is not evidence of good belief calibration.

## Quotes

> "We propose a decision-theoretic framework that decomposes LLMs' decision loss into two components: forming accurate beliefs from provided evidence and translating those beliefs into actions that optimize a provided utility function."

> "We find that targeting one component of probabilistic reasoning redistributes decision loss, improving the target without necessarily transferring to others, and that jointly targeting belief formation and decision-making improves both but hinges on matched formats between training and evaluation."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #137; practical implication: RL-trained agents may appear to improve on decision metrics while belief calibration degrades — scope evaluation to cover both components separately when speccing agent training for Auctus client decision-automation builds.
- [[jarvis]] — JARVIS fleet: when evaluating JARVIS agent training runs for research or decision tasks, component-specific eval (belief accuracy vs. action optimality) is required; a single decision-loss score masks which component drove the change.
- [[llm-probabilistic-reasoning-decomposition]] — founding source for this concept.
- [[agentic-evaluation]] — D124; adds decision-loss decomposition axis to the synthetic benchmark methodology cluster.
- [[agentic-rl-training]] — 20th axis; characterizes component-specific RL for probabilistic reasoning — RL improvement on belief formation does not transfer to decision translation and vice versa.
