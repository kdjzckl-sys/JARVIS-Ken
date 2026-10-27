---
title: DiagnosticIQ
type: entity
created: 2026-10-27
last_updated: 2026-10-27
sources: [2026-10-27-diagnosticiq-a-benchmark-for-llm-based-industrial-maintenanc]
tags: [benchmark, industrial-maintenance, llm-evaluation, symbolic-rules]
status: stub
---

# DiagnosticIQ

LLM benchmark for industrial maintenance action recommendation from symbolic rules. 6,690 MCQA questions from 118 expert-authored rule-action pairs across 16 asset types; 5 variants (Pro, Pert, Verbose, Aug, Rationale); 29 LLMs + 4 embedding baselines evaluated; human expert baseline 45.0%.

arXiv:2605.08614v2.

## Sources

- (2026-10-27-diagnosticiq-a-benchmark-for-llm-based-industrial-maintenanc) — founding source.

## Connections

[[auctus-systems-and-ops]] — Auctus delivery surface #115; brittleness evaluation gate for industrial LLM deployments.

[[symbolic-rule-translation]] — the task this benchmark evaluates.

[[agentic-evaluation]] — D106.

[[benchmark-contamination]] — pattern-matching failure mode exposed by condition inversion (Aug variant).

[[eval-safety-gap]] — 50th instance; base scores hide distractor-expansion brittleness.
