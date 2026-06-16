---
title: "JADE: Expert-Grounded Dynamic Evaluation for Open-Ended Professional Tasks"
type: source
created: 2026-06-16
last_updated: 2026-06-16
sources: []
raw: raw/web/2026-06-16-jade-expert-grounded-dynamic-evaluation-for-open-ended-profe.md
source_id: 2026-06-16-jade-expert-grounded-dynamic-evaluation-for-open-ended-profe
author: unknown (arXiv cs.AI)
published: 2026 (arXiv:2602.06486v2)
url: https://arxiv.org/abs/2602.06486
tags: [ai-evaluation, agentic-ai, benchmarking, multi-agent, quality-control]
status: draft
---

# JADE: Expert-Grounded Dynamic Evaluation for Open-Ended Professional Tasks

arXiv preprint (cs.AI), arXiv:2602.06486v2. Abstract only — full text not clipped.

JADE addresses the evaluation dilemma for agentic AI on open-ended professional tasks: static rubrics are reproducible but rigid; LLM-as-a-judge adapts but is unstable and biased. Human expert evaluators combine both — domain-grounded principles applied with dynamic, claim-level assessment per response. JADE formalizes this into a two-layer framework and benchmarks it against BizBench (business), HealthBench (medical), and DR.BENCH (10-domain professional).

## Key claims

- **load-bearing**: JADE improves evaluation stability over holistic LLM-based evaluators and reveals critical agent failure modes those evaluators miss — validated on BizBench, HealthBench, and DR.BENCH.
- **Layer 1 — Evaluation Skills**: expert knowledge encoded as a predefined set of stable assessment criteria. Immune to per-response drift; provides the reproducibility that static rubrics offer without their rigidity.
- **Layer 2 — Claim-Level Assessment**: report-specific, flexible evaluation that handles diverse reasoning strategies. The key mechanism is **evidence-dependency gating** — conclusions built on refuted claims are automatically invalidated. Catches cascading errors that output-level (holistic) judges structurally miss.
- Framework transfers across domains without domain-specific tuning (medical → 10-domain professional). Strong alignment with expert-authored rubrics.

## Quotes worth preserving

> "Static rubrics provide rigorous, reproducible assessment but fail to accommodate diverse valid response strategies, while LLM-as-a-judge approaches adapt to individual responses yet suffer from instability and bias." (arXiv:2602.06486, Abstract)

> "Human experts address this dilemma by combining domain-grounded principles with dynamic, claim-level assessment." (arXiv:2602.06486, Abstract)

## Implications

**For JARVIS subagent dispatch:** The current chief-of-staff review layer (Rolls, Maybach) performs holistic evaluation — no encoded Layer 1 evaluation skill set per agent. JADE's two-layer model is the right frame: Layer 1 = stable explicit criteria for what makes a BMW lead list good, what makes a Mercedes gap analysis rigorous; Layer 2 = flexible pass per brief with gating on claim-premise validity. Evidence-dependency gating is already implicit in wiki ingest (uncited stats are flagged) but not formalized in the dispatch pipeline.

**For Auctus client deliverables:** BizBench is the evaluation domain closest to Auctus multi-agent outputs. Claim-level gating is a QA design pattern applicable to any multi-agent business-recommendation chain — each conclusion checked for whether its supporting premises hold before the deliverable ships to a client.

## Connections

- [[jarvis]] — dispatch architecture and agent-output quality; two-layer model applies to chief-of-staff review
- [[auctus-systems-and-ops]] — BizBench domain matches Auctus multi-agent deliverables; evidence-dependency gating as QA pattern
- [[agentic-evaluation]] — the concept hub this paper grounds
- [[multi-agent-llm-privacy]] — sibling: AgentLeak benchmarks inter-agent channel privacy; JADE benchmarks output evaluation quality; together they bracket two failure-mode axes
- [[multi-agent-debate]] — sibling: DynaDebate covers reasoning homogeneity; JADE covers evaluation methodology — complementary layers in the same multi-agent cluster
