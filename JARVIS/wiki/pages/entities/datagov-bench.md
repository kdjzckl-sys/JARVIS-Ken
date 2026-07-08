---
title: DataGovBench
type: entity
created: 2026-07-08
last_updated: 2026-07-08
sources: [2026-07-08-data-analysis-in-the-wild-benchmarking-large-language-models]
tags: [benchmark, dataset, llm-evaluation, data-analysis]
status: stub
---

# DataGovBench

Benchmark for evaluating LLMs on real-world data analysis tasks, derived from governmental open data. Introduced in arXiv:2607.06482. Paper #33 in the JARVIS multi-agent cluster.

Two evaluation tasks:
- **Table QA** — complex decomposable questions requiring textual answers or visualizations from large multi-tabular datasets
- **Table Insight** — expert-level finding generation via exploratory data analysis (generative, not retrieval-based)

Key finding: "significant performance gaps across both tasks" — current LLM-based systems "remain far from satisfying the demands of real-world data analytics." Evaluated SOTA LLMs both with and without agentic frameworks.

The benchmark distinguishes itself from prior small-table fact-retrieval benchmarks by targeting the three challenges that dominate real-world analytics: large multi-tabular datasets, external knowledge integration, and exploratory insight discovery.

Code and sample data: https://github.com/SoHasegawa/datagovbench

## Connections

- [[jarvis]] — capability benchmark for JARVIS research agents on realistic data analysis tasks
- [[auctus-systems-and-ops]] — capability ceiling for Auctus multi-agent analytics deliverables
- [[agentic-evaluation]] — founding source for real-world data analysis evaluation axis (tenth dimension in the cluster)
