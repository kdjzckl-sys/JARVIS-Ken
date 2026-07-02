---
title: "ReplicatorBench: Benchmarking LLM Agents for Replicability in Social and Behavioral Sciences"
type: source
created: 2026-07-01
last_updated: 2026-07-01
sources: []
tags: [ai-benchmarking, llm-agents, scientific-replication, agentic-evaluation, multi-agent]
status: draft
raw: raw/web/2026-07-01-replicatorbench-benchmarking-llm-agents-for-replicability-in.md
source_id: 2026-07-01-replicatorbench-benchmarking-llm-agents-for-replicability-in
author: unknown (CenterForOpenScience)
published: 2026-02-01
url: https://arxiv.org/abs/2602.11354
---

# ReplicatorBench: Benchmarking LLM Agents for Replicability in Social and Behavioral Sciences

arXiv:2602.11354v3 (cs.AI). End-to-end benchmark for evaluating AI agents on scientific replication tasks in social and behavioral sciences. Introduces ReplicatorBench — a benchmark containing human-verified replicable and non-replicable research claims — and ReplicatorAgent, a baseline agentic framework. Evaluated across four LLMs and varying levels of code access. Code and data publicly available at github.com/CenterForOpenScience/llm-benchmarking. Abstract only — full paper not clipped.

## Key claims

- **`**load-bearing**`**: "current LLM agents are capable of effectively designing and executing computational experiments, they struggle with retrieving resources, such as new data, necessary to replicate a claim." — Data retrieval is the primary bottleneck for replication agents, not computational experiment design.
- ReplicatorBench spans three evaluation stages: (1) extraction and retrieval of replication data; (2) design and execution of computational experiments; (3) interpretation of results — the first benchmark to cover the full replication process rather than only outcomes.
- Existing benchmarks fail to capture two real-world conditions: inconsistent availability of new (as opposed to original) replication data; and lack of non-replicable claims (prior benchmarks focus only on reproducible papers, preventing evaluation of an agent's ability to identify non-replicable research).
- ReplicatorAgent equips the baseline with web search and iterative interaction with sandboxed environments — matching tools available to human replicators.
- Performance evaluated across four underlying LLMs with different programming-language and code-access configurations.

## Context

This is paper #21 in the JARVIS multi-agent architecture cluster. It adds scientific replication as a new evaluation domain for research agents — one where data retrieval is the revealed bottleneck rather than reasoning or computation.

Prior benchmarks in this cluster address: computation-heavy tasks where code/data exist (reproduction rather than replication), multi-agent security surfaces, and reasoning process quality. ReplicatorBench is the first cluster entry that explicitly quantifies a **retrieval bottleneck** in agents performing real-world research — not retrieval of training-time knowledge but acquisition of new external data at inference time.

This pairs with [[agentic-rl-training]] (LiteResearcher: training paradigm quality matters for research agents) and [[agentic-evaluation]] (JADE + multi-dimensional reasoning quality) to build a fuller picture of research-agent capability limits: retrieval is where they break, even when computation is solved.

## Quotes worth preserving

> "current LLM agents are capable of effectively designing and executing computational experiments, they struggle with retrieving resources, such as new data, necessary to replicate a claim"

(Abstract, arXiv:2602.11354v3)

## Connections

- [[jarvis]] — paper #21 in the multi-agent cluster; data-retrieval bottleneck directly applies to JARVIS research-agent design (Mercedes, BMW, Ford dispatch on external data tasks)
- [[auctus-systems-and-ops]] — Auctus research-agent builds; retrieval-side validation belongs in the delivery checklist alongside JADE output quality and multi-dimensional reasoning quality
- [[agentic-evaluation]] — extends the evaluation picture into scientific replication; three-stage framework (retrieval → design/execution → interpretation) complements JADE's output-layer claim gating and the reasoning quality framework's process-layer assessment
- [[agentic-rl-training]] — sibling capability finding: training paradigm quality > model scale (LiteResearcher); together these two define the research-agent capability frontier — training for retrieval is the next open problem
