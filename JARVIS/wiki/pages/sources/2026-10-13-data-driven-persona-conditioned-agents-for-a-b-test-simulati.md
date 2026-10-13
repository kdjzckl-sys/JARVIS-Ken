---
title: "Data-Driven Persona-Conditioned Agents for A/B Test Simulation"
type: source
created: 2026-10-13
last_updated: 2026-10-13
source_id: 2026-10-13-data-driven-persona-conditioned-agents-for-a-b-test-simulati
raw: raw/web/2026-10-13-data-driven-persona-conditioned-agents-for-a-b-test-simulati.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2609.01038
sources: []
tags: [ai-evaluation, persona, ab-testing, simulation, behavioral-data, llm-agents]
status: stub
---

# Data-Driven Persona-Conditioned Agents for A/B Test Simulation

arXiv:2609.01038 (cs.AI). Abstract only.

## Summary

Proposes a simulation framework for predicting A/B test outcomes using LLM-powered agents conditioned on **data-driven personas** grounded in real user behavioral signals — activity patterns, engagement signals, and inferred demographics — rather than synthetic or rule-based personas. Frames A/B test simulation as a structured question task. Best configuration achieves 0.75-0.80 directional accuracy across 40 A/B tests spanning two metric types. Paper #164 in JARVIS multi-agent cluster. D83 in [[agentic-evaluation]]. Auctus delivery surface #90.

## Key claims

- **load-bearing**: "data-driven personas are a viable path toward fast, low-cost experiment pre-screening" — 0.75-0.80 directional accuracy on 40 A/B tests (2 metric types) using LLM agents conditioned on anonymized behavioral data.
- Unlike prior work: personas constructed from real user behavioral signals (activity patterns, engagement signals, demographics), not synthetic or rule-based population models.
- Studies four dimensions: (i) question design formats; (ii) impact of persona data source and domain alignment; (iii) trade-off between per-persona behavioral depth and population diversity; (iv) efficient population subsampling.
- 41st instance of [[eval-safety-gap]] (proxy: synthetic/rule-based persona for user simulation → inaccurate A/B directional predictions; target: data-driven behavioral persona → 0.75-0.80 directional accuracy).

## Connections

- [[alt-ego]] — Astra's identity engine constructs user personas from behavioral signals; this paper provides empirical grounding for that design choice: data-driven behavioral personas outperform rule-based ones for population modeling. The "domain alignment" dimension maps directly to Alt. Ego's personalization thesis.
- [[auctus-systems-and-ops]] — New delivery surface: Auctus can offer clients LLM-persona-driven A/B test pre-screening to reduce wasted engineering effort and traffic. Directional accuracy threshold (0.75-0.80) is the benchmark to cite when scoping this offer.
- [[ab-test-simulation]] — founding source
- [[data-driven-persona-construction]] — founding source; behavioral signals (activity, engagement, demographics) as the construction inputs
- [[synthetic-persona-pretraining]] — orthogonal approach: SPP installs aligned personas via pretraining; this paper constructs behavioral personas from real user data for simulation. Both address persona fidelity but from opposite directions (alignment vs. predictive fidelity).
- [[knows-does-split]] — related: instruction-tuned models collapse to a single output when asked to sample from a distribution; this paper's data-driven approach partially circumvents this by grounding agents in real behavioral data rather than asking the model to self-simulate a demographic.
- [[agentic-evaluation]] — D83; evaluates LLM agent capability for population simulation and experiment pre-screening.
- [[eval-safety-gap]] — 41st instance; synthetic/rule-based persona = proxy; data-driven behavioral persona = target.
