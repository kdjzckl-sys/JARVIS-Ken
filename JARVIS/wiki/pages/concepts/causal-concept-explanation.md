---
title: Causal Concept Explanation
type: concept
created: 2026-11-11
last_updated: 2026-11-11
sources: [2026-11-11-causal-concept-explanations-for-deep-neural-models]
tags: [interpretability, xai, causal, ai-safety, neural-networks, autonomous-systems]
status: stub
---

# Causal Concept Explanation

A framework for concept-based neural network explanations that are **quantifiably causal** (necessary and sufficient for the model's output) rather than merely correlational.

Founding source: arXiv:2611.14407 (CCW-Net). Abstract only.

## Core idea

Standard concept-based explanations are correlational: a concept explanation can appear correct while being neither necessary nor sufficient for the observed output — explaining a prediction it didn't actually cause. CCW-Net (Causal Concept Wrapper Network) introduces **interventional mediation analysis** as a training objective to enforce causal alignment via counterfactual concept representations.

**Three causal alignment criteria:**
- **Necessity** — irrelevant concept effects are driven toward zero; no credit for outputs the concept didn't cause
- **Sufficiency** — relevant concept representations fully reconstruct the model's output; no causal contribution left unexplained
- **Independence** — the total effect decomposes linearly across concepts; interaction masking is excluded

Mediation analysis also works as an **evaluation tool**: per concept-label combination, quantifies the fraction of model output causally attributable to each concept.

## Why it matters

The difference between correlational and causal interpretability is the gap between "this concept tends to appear when the model predicts X" and "this concept is what causes the model to predict X." Only the causal version supports certification and safety validation for autonomous systems (aircraft control, driving, image classification are the evaluated domains).

## Connections

- [[auctus-systems-and-ops]] — Auctus client certification surface: causal concept explanation is the defensible bar for XAI in regulated environments
- [[jarvis]] — JARVIS fleet interpretability design
- [[alignment-interpretability-tradeoff]] — CCW-Net advances the interpretability instrument by making it causal rather than correlational
- [[llm-causal-reasoning]] — adjacent concept; LLM causal reasoning across Pearl's ladder vs. causal concept explanations in neural models

# TODO: source needed

Full numerical results quantifying gains over correlational baselines across the three evaluated domains (aircraft control, driving, image classification).
