---
title: "Data Analysis in the Wild: Benchmarking LLMs Against Real-World Data Complexities (DataGovBench)"
type: source
created: 2026-07-08
last_updated: 2026-07-08
sources: []
raw: raw/web/2026-07-08-data-analysis-in-the-wild-benchmarking-large-language-models.md
source_id: 2026-07-08-data-analysis-in-the-wild-benchmarking-large-language-models
author: unknown (not listed in abstract)
published: 2026-07-08
url: https://arxiv.org/abs/2607.06482
tags: [llm-evaluation, benchmarking, data-analysis, agentic-systems]
status: draft
---

# Data Analysis in the Wild: Benchmarking LLMs Against Real-World Data Complexities

arXiv:2607.06482. Auto-clipped from arXiv cs.AI feed, 2026-07-08. Abstract only — full paper not clipped. Code and sample data at https://github.com/SoHasegawa/datagovbench.

## Summary

DataGovBench is a benchmark derived from governmental open data, designed to evaluate LLMs on realistic data analysis scenarios. The paper identifies a structural gap in existing LLM evaluation: current benchmarks focus on fact retrieval from small tables and systematically miss the three challenges that dominate real-world analytics — large multi-tabular datasets, external knowledge integration, and exploratory insight discovery. Two evaluation tasks are defined: Table QA (complex decomposable questions requiring textual answers or visualizations) and Table Insight (expert-level finding generation via exploratory data analysis). Comprehensive experiments with SOTA LLMs — both with and without agentic frameworks — reveal significant performance gaps across both tasks. Current LLM-based systems remain far from satisfying real-world data analytics demands.

## Key claims

- **load-bearing**: "current LLM-based systems remain far from satisfying the demands of real-world data analytics" — evidenced by significant performance gaps on both Table QA and Table Insight tasks across SOTA LLMs, with and without agentic frameworks.
- Existing benchmarks fail to reflect real-world settings: focus on small-table fact retrieval, miss multi-tabular complexity, external knowledge requirements, and exploratory insight generation.
- Table QA task: complex decomposable questions → textual answers or visualizations from large multi-tabular datasets.
- Table Insight task: exploratory data analysis → expert-level findings (generative, not retrieval-based).
- Benchmark grounded in governmental open data — domain-authentic evaluation surface, externally sourced.
- Abstract only — quantitative performance numbers not in clipping. Capability-gap finding is preliminary.

## Quotes worth preserving

> "Current benchmarks for evaluating Large Language Models (LLMs) in data analysis often fail to reflect real-world settings. They typically focus on fact retrieval from small tables and overlook the challenges of large multi-tabular datasets, external knowledge integration, and exploratory insight discovery."

> "Comprehensive experiments with state-of-the-art LLMs, both with and without agentic frameworks, reveal significant performance gaps across both tasks. These results suggest that current LLM-based systems remain far from satisfying the demands of real-world data analytics."

## Connections

- [[jarvis]] — research agents (ford, mercedes, bmw) run data analysis pipelines; JARVIS dispatch faces this capability ceiling on large multi-tabular or external-knowledge-dependent analysis tasks
- [[auctus-systems-and-ops]] — Auctus multi-agent client deliverables include analytics pipelines and reporting; DataGovBench establishes the real-world capability floor and identifies the three failure modes
- [[datagov-bench]] — entity stub for the benchmark dataset itself
- [[agentic-evaluation]] — paper #33 in JARVIS multi-agent cluster; adds real-world data analysis as a tenth evaluation dimension
