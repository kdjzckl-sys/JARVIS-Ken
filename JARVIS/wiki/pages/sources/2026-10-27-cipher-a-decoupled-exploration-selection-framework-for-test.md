---
title: "CIPHER: A Decoupled Exploration-Selection Framework for Test-Time Scaling of Data Science Agents"
type: source
created: 2026-10-27
last_updated: 2026-10-27
sources: []
raw: raw/web/2026-10-27-cipher-a-decoupled-exploration-selection-framework-for-test.md
source_id: 2026-10-27-cipher-a-decoupled-exploration-selection-framework-for-test
author: unknown
published: unknown
url: https://arxiv.org/abs/2607.14386
tags: [llm, agents, data-science, test-time-scaling, enterprise-analytics, cs-ai, arxiv]
status: stub
---

# CIPHER: A Decoupled Exploration-Selection Framework for Test-Time Scaling of Data Science Agents

arXiv:2607.14386v2 (cs.AI). Auto-clipped 2026-10-27. Abstract only.

## Summary

CIPHER is a data science agent built on a Decoupled Exploration-Selection (DES) framework. The core mechanism applies test-time scaling at the plan level:

1. **Exploration** — generate N candidate analysis plans.
2. **Selection** — choose M < N plans to execute.
3. **Execution + Aggregation** — run M plans in parallel, aggregate results.

Evaluated jointly on two complementary enterprise analytics workload types:
- **Infi-DA-Bench** — closed-ended information extraction with verifiable answers.
- **InsightBench** — open-ended insight discovery.

48 distinct design choices swept across 357 tasks, covering generation strategy, selection strategy, budget allocation, and aggregator capacity. Evaluated on a proprietary and an open-weights base model.

## Key claims

- **load-bearing**: "Random selection — the only strategy with zero overhead — matches its tuned alternatives." Generation and aggregation are the most influential performance levers; selection strategy is not.
- A single zero-tuning DES configuration is competitive with purpose-built specialist baselines: within 1.2pp of DataWise and 1.3pp of Agent-Poirot under matched models.
- Establishes that one system can serve both closed-ended and open-ended enterprise analytics workloads.

## Connections

[[auctus-systems-and-ops]] — delivery surface #114; enterprise analytics agent architecture directly relevant to Auctus client data automation builds; design rule: invest in generation diversity and aggregation quality, use random selection (zero overhead) as the default.
[[jarvis]] — paper #187 in JARVIS multi-agent cluster; plan-level test-time scaling applicable to JARVIS agent dispatch design.
[[des-framework]] — founding source for the Decoupled Exploration-Selection architecture.
[[agentic-evaluation]] — D105; new benchmark axis for data-science agent evaluation spanning closed- and open-ended workloads.
