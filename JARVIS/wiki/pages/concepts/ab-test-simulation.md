---
title: A/B Test Simulation
type: concept
created: 2026-10-13
last_updated: 2026-10-13
sources: [2026-10-13-data-driven-persona-conditioned-agents-for-a-b-test-simulati]
tags: [experimentation, simulation, ab-testing, llm-agents, persona]
status: stub
---

# A/B Test Simulation

Using LLM-powered agents conditioned on behavioral personas to predict A/B test outcomes before running them on real user traffic. Reduces experiment cost (no real traffic, less engineering effort, shorter measurement window) at the price of directional accuracy.

**Founding result** (arXiv:2609.01038): 0.75-0.80 directional accuracy on 40 A/B tests when agents are conditioned on data-driven behavioral personas (activity patterns, engagement signals, demographics). Accuracy depends on (i) question design format, (ii) persona data source alignment with test domain, (iii) trade-off between per-persona depth and population diversity, (iv) subsampling efficiency.

**Practical ceiling**: directional screening, not effect-size estimation. The simulation tells you which variant is likely better, not by how much.

## Connections

- [[auctus-systems-and-ops]] — delivery surface: offer clients LLM-persona A/B pre-screening to reduce wasted traffic and engineering cycles.
- [[alt-ego]] — Astra world constructs behavioral personas from user data; same input substrate that A/B test simulation uses.
- [[data-driven-persona-construction]] — the persona construction method that makes simulation viable.
- [[eval-safety-gap]] — 41st instance: synthetic/rule-based persona = proxy; data-driven behavioral persona = target.
