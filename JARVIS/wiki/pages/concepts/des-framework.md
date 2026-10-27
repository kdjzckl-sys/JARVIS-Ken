---
title: Decoupled Exploration-Selection (DES) Framework
type: concept
created: 2026-10-27
last_updated: 2026-10-27
sources: [2026-10-27-cipher-a-decoupled-exploration-selection-framework-for-test]
tags: [test-time-scaling, agent-architecture, data-science, plan-generation, enterprise-analytics]
status: stub
---

# Decoupled Exploration-Selection (DES) Framework

Plan-level test-time scaling architecture for data science agents. Introduced in CIPHER (arXiv:2607.14386). Three-stage pipeline: generate N candidate analysis plans, select M < N, execute M in parallel, aggregate.

## Core mechanism

1. **Exploration** — generate N diverse candidate analysis plans. Generation diversity is the primary performance lever.
2. **Selection** — choose M < N plans for execution. Key finding: random selection matches all tuned alternatives at zero overhead.
3. **Execution + Aggregation** — run M plans in parallel; aggregate results. Aggregation quality is the second primary performance lever.

The "decoupling" allows exploration and selection to be optimized independently, but the joint sweep in CIPHER reveals that only exploration (generation) and aggregation matter — selection strategy does not.

## Key finding

**load-bearing** (founding source 2026-10-27-cipher-a-decoupled-exploration-selection-framework-for-test): random selection is the correct default. Invest in generation diversity and aggregation quality; do not spend engineering budget on selection strategy.

## Connections

[[auctus-systems-and-ops]] — applicable to Auctus data analytics client builds; plan-level parallelism is a deployable test-time scaling pattern without selection overhead.
[[jarvis]] — plan-level test-time scaling applicable to JARVIS multi-agent dispatch architecture.
[[agentic-evaluation]] — evaluated in CIPHER on Infi-DA-Bench + InsightBench (357 tasks, 48 design choices, D105).
