---
title: Agentic Evaluation
type: concept
created: 2026-06-16
last_updated: 2026-06-16
sources: [2026-06-16-jade-expert-grounded-dynamic-evaluation-for-open-ended-profe]
tags: [ai-evaluation, benchmarking, multi-agent, quality-control]
status: stub
---

# Agentic Evaluation

Methodology for assessing agentic AI output quality on open-ended professional tasks. The core tension: static rubrics are reproducible but too rigid for diverse valid response strategies; LLM-as-a-judge adapts per response but is unstable and biased. Human expert evaluators combine both via domain-grounded principles applied dynamically per claim.

## JADE framework (arXiv:2602.06486)

Two-layer design that formalizes how expert evaluators work:

- **Layer 1 — Evaluation Skills**: predefined expert criteria, stable across evaluations. Provides the reproducibility anchor without locking in a rigid answer template.
- **Layer 2 — Claim-Level Assessment**: report-specific, flexible. **Evidence-dependency gating** is the key mechanism: any conclusion whose supporting premise is refuted is automatically invalidated — holistic LLM judges cannot do this structurally.

BizBench (business), HealthBench (medical), DR.BENCH (10-domain professional): JADE outperforms holistic LLM-based evaluators on stability and failure-mode detection; strong alignment with expert-authored rubrics.

## Relevance to JARVIS

Current Rolls / Maybach chief-of-staff review is holistic — no encoded Layer 1 skill set per agent. Worth encoding stable evaluation criteria explicitly per agent type (e.g. what makes a BMW lead list valid, what makes a Mercedes gap analysis rigorous). Evidence-dependency gating is implicit today (uncited claims flagged in wiki ingest) but not wired into dispatch pipelines.

## Relevance to Auctus

BizBench is the evaluation domain closest to Auctus multi-agent outputs. Claim-level gating is a QA pattern for any multi-agent business-recommendation chain — each conclusion should be gated on whether its supporting premises survive scrutiny before the deliverable ships.

# TODO: source needed
Primary JADE paper (arXiv:2602.06486 full text) when available. Benchmarks BizBench, HealthBench, DR.BENCH — worth a full ingest once the clipping captures the complete paper.

## Connections

- [[jarvis]] — dispatch architecture this concept applies to
- [[auctus-systems-and-ops]] — primary beneficiary for business-domain deliverables
- [[multi-agent-llm-privacy]] — sibling failure-mode axis: inter-agent channel privacy
- [[multi-agent-debate]] — sibling architectural layer: reasoning diversity
