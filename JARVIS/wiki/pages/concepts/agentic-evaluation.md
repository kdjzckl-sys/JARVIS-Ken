---
title: Agentic Evaluation
type: concept
created: 2026-06-16
last_updated: 2026-07-01
sources: [2026-06-16-jade-expert-grounded-dynamic-evaluation-for-open-ended-profe, 2026-07-01-measuring-reasoning-quality-in-llms-a-multi-dimensional-beha, 2026-07-01-replicatorbench-benchmarking-llm-agents-for-replicability-in, 2026-07-01-dont-gamble-gamble-analytical-framework-adrs]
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

## Multi-dimensional reasoning quality framework (arXiv:2605.24661)

Whereas JADE evaluates whether output *conclusions* are evidence-grounded (output layer), this framework evaluates whether the *reasoning process* that generated them is coherent, robust, and efficient — orthogonal signals covering a structurally distinct failure mode.

Six dimensions: Correctness (CQ), Consistency (CS), Robustness (RS), Logical Coherence (LS), Efficiency (ES), Stability (SS). Discriminant validity confirmed for 11/15 pairs (|r| < 0.50) — each dimension is a genuinely independent signal.

**Key result**: LS–CQ orthogonality (r = -0.172, ns). Correct outputs are not evidence of coherent reasoning. Accuracy-only benchmarking has a structural blind spot at the process layer.

**Together with JADE**: JADE gates whether conclusions rest on non-refuted premises (evidence-dependency gating). The six-dimension framework gates whether the reasoning path that produced those conclusions is coherent, robust, and efficient. Two complementary layers — JADE is the output layer, the multi-dimensional framework is the process layer. See [[llm-reasoning-quality]] for the full concept page.

## ReplicatorBench: scientific replication evaluation (arXiv:2602.11354)

Where JADE evaluates output evidence-grounding and the multi-dimensional framework evaluates reasoning process quality, ReplicatorBench evaluates the full replication pipeline across three stages:

1. **Data retrieval** — extraction and sourcing of replication data (new data, not original study data)
2. **Experiment design and execution** — computational reproduction of the analysis
3. **Result interpretation** — judgment of whether the claim replicates

**Key finding**: LLM agents currently handle stages 2 and 3 well; they fail at stage 1. Data retrieval — finding and accessing new external datasets to replicate a claim — is the bottleneck.

This creates a hierarchy of evaluation needs for research agents:
- JADE gates whether outputs rest on non-refuted premises (evidence layer)
- Multi-dimensional framework gates whether reasoning is coherent and robust (process layer)
- ReplicatorBench surfaces that neither gate catches the upstream failure: an agent that cannot retrieve the necessary data cannot even get to the reasoning and output stages

Implication for JARVIS and Auctus: when deploying research agents on tasks that require novel external data sourcing, add an explicit retrieval-capability test before reasoning quality evaluation.

## Relevance to JARVIS

Current Rolls / Maybach chief-of-staff review is holistic — no encoded Layer 1 skill set per agent. Worth encoding stable evaluation criteria explicitly per agent type (e.g. what makes a BMW lead list valid, what makes a Mercedes gap analysis rigorous). Evidence-dependency gating is implicit today (uncited claims flagged in wiki ingest) but not wired into dispatch pipelines.

## Relevance to Auctus

BizBench is the evaluation domain closest to Auctus multi-agent outputs. Claim-level gating is a QA pattern for any multi-agent business-recommendation chain — each conclusion should be gated on whether its supporting premises survive scrutiny before the deliverable ships.

# TODO: source needed
Primary JADE paper (arXiv:2602.06486 full text) when available. Benchmarks BizBench, HealthBench, DR.BENCH — worth a full ingest once the clipping captures the complete paper.

## GAMBLe: ADRS component-selection framework (arXiv:2606.02863)

Where JADE, the multi-dimensional framework, and ReplicatorBench evaluate *how well* a research agent performs, GAMBLe addresses *why* performance varies by decomposing ADRS behavior into four parameters plus one compositional object:

- **G** (generator), **A** (assessor), **M** (mechanism), **B** (budget)
- **L_eff = A∘G** (effective landscape) — the compositional object; distinct generator-assessor pairs induce structurally different per-problem optimization landscapes

**Key finding**: no total ordering of generators or mechanisms. Frontier models can underperform open-source alternatives; the simplest mechanism sometimes outperforms state-of-the-art meta-search. The right component choices yield 13–67% performance improvement and 6–39x search efficiency over wrong choices under limited budgets (60 iterations/run), backed by 760+ replicated runs, >46,000 iterations across three NP-hard problems.

**Together with the other axes**: JADE gates whether output conclusions rest on non-refuted premises. The multi-dimensional framework gates whether the reasoning path is coherent and robust. ReplicatorBench identifies retrieval as the upstream capability bottleneck. GAMBLe identifies the component pairing (L_eff = A∘G) as the optimization-landscape determinant — a pre-evaluation configuration constraint that shapes what any of the evaluation layers can see. See [[adrs-component-selection]] for the concept hub.

## Connections

- [[jarvis]] — dispatch architecture this concept applies to
- [[auctus-systems-and-ops]] — primary beneficiary for business-domain deliverables
- [[llm-reasoning-quality]] — process-layer complement to JADE's output-layer claim gating; founding source arXiv:2605.24661
- [[multi-agent-llm-privacy]] — sibling failure-mode axis: inter-agent channel privacy
- [[multi-agent-debate]] — sibling architectural layer: reasoning diversity
- [[adrs-component-selection]] — ADRS component-selection concept hub; GAMBLe framework
- [[agentic-rl-training]] — training-time complement: training paradigm > model scale (LiteResearcher); pairs with GAMBLe's inference-time finding
- [[2026-07-01-measuring-reasoning-quality-in-llms-a-multi-dimensional-beha]] — founding source for the multi-dimensional reasoning quality framework
- [[2026-07-01-dont-gamble-gamble-analytical-framework-adrs]] — founding source for ADRS component-selection framework
