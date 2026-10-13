---
title: Data-Driven Persona Construction
type: concept
created: 2026-10-13
last_updated: 2026-10-13
sources: [2026-10-13-data-driven-persona-conditioned-agents-for-a-b-test-simulati]
tags: [persona, behavioral-data, simulation, identity, llm-agents]
status: stub
---

# Data-Driven Persona Construction

Building LLM agent personas from anonymized real user behavioral data — activity patterns, engagement signals, inferred demographics — rather than rule-based or synthetic population models. The founding result (arXiv:2609.01038) shows that behavioral-data-grounded personas produce 0.75-0.80 directional accuracy in A/B test simulation vs. prior synthetic approaches.

**Key dimensions** that determine persona fidelity:
- Persona data source alignment with test domain
- Trade-off between per-persona behavioral depth (more detail per user) and population diversity (more distinct users covered)
- Efficient subsampling to represent population without exhaustive coverage

## Contrast with [[synthetic-persona-pretraining]]

SPP installs value-aligned assistant personas into an LLM via pretraining with synthetic value-constitution annotations. Data-driven persona construction builds *user simulation* personas from observed behavioral data. Orthogonal: SPP is about aligning the model, this is about grounding the model's user representation in real population signals.

## Connections

- [[alt-ego]] — Astra's identity engine is built on this paradigm: persona construction from behavioral signals, not synthetic rule sets.
- [[auctus-systems-and-ops]] — backing for the A/B test pre-screening delivery surface.
- [[ab-test-simulation]] — the application context where data-driven persona construction's fidelity advantage is empirically demonstrated.
- [[synthetic-persona-pretraining]] — contrasting approach (synthetic training-time installation vs. behavioral-data-driven inference-time construction).
- [[knows-does-split]] — behavioral grounding partially addresses the knows-does split: agents conditioned on behavioral data sample more faithfully from real distributions than unconditioned instruction-tuned models.
