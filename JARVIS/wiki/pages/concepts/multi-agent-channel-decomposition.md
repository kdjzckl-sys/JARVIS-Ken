---
title: Multi-Agent Channel Decomposition (DIANOIA)
type: concept
created: 2026-08-29
last_updated: 2026-08-29
sources: [2026-08-29-dianoia-diagnostic-decomposition-and-joint-optimization-for]
tags: [multi-agent, evaluation, token-efficiency, reasoning, diagnosis]
status: stub
---

# Multi-Agent Channel Decomposition (DIANOIA)

A diagnostic framework that decomposes the reasoning gain of multi-agent LLM systems into three empirically measurable channels.

## The three channels

- **Coverage** — the breadth of relevant solution space explored; instantiated via role-diverse proposers that generate structurally distinct candidates
- **Fidelity** — the accuracy of intermediate reasoning steps; instantiated via execution-grounded verification that checks candidates against ground truth or executable tests
- **Synthesis** — the quality of combining diverse proposals into a single answer; instantiated via iterative synthesis

Each channel is independently measurable. The diagnostic protocol identifies which channel is the bottleneck for a given task before committing token budget to a specific multi-agent design.

## Key claim (load-bearing)

"DIANOIA reframes multi-agent design as channel-aware resource allocation: diagnose which channel is the bottleneck for your task, then invest tokens accordingly." (arXiv:2602.08586v4)

## Practical implication

For any multi-agent system design question, running the bottleneck diagnosis first determines where to invest marginal tokens. The protocol correctly identified the bottleneck channel on every benchmark tested. This is directly applicable to JARVIS dispatch design (which subagent channel is limiting?) and Auctus client delivery QA (which phase of the pipeline is the quality ceiling?).

## Benchmarks

GSM8K, AIME-2025, MBPP, BFCL-SP under matched token budgets. Pareto frontier domination on MBPP at ~5× token savings; +4.6pp at matched cost.

## Connections

- [[agentic-evaluation]] — D44; the channel-decomposition protocol is a new evaluation axis for multi-agent system design
- [[jarvis]] — applicable to JARVIS fleet dispatch design; coverage/fidelity/synthesis maps to proposal diversity / verification / aggregation in the dispatch pipeline
- [[auctus-systems-and-ops]] — Auctus delivery surface #35; token-budget allocation across the three channels is a QA design decision for multi-agent client builds
- [[2026-08-29-dianoia-diagnostic-decomposition-and-joint-optimization-for]] — founding source; arXiv:2602.08586v4; paper #109 in JARVIS multi-agent cluster
