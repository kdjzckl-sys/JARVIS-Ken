---
title: Supervised Financial NLP
type: concept
created: 2026-07-15
last_updated: 2026-07-15
sources: [2026-07-15-measurement-risk-in-supervised-financial-nlp-rubric-and-metr]
tags: [financial-nlp, benchmarks, evaluation, llm]
status: stub
---

# Supervised Financial NLP

LLM evaluation on structured financial language tasks using human-labeled test sets. Covers earnings call transcripts, investor-relations Q&A, forward guidance, and regulatory disclosure language. As LLMs become credible readers of these text types, supervised benchmarks increasingly function as decision evidence for model selection and deployment in capital-markets workflows.

## Benchmark measurement risk

**Core problem (arXiv:2604.27374):** gold labels do not make benchmark evidence objective. The evaluation ruler — rubric wording, metric choice, aggregation policy — is itself a variable that materially affects model rankings and label assignments.

Three failure modes identified on JF-ICR (253-item Japanese financial implicit-commitment test, 4 frontier LLMs × 5 rubrics × 3 temperatures × 5 ordinal metrics):

1. **Rubric sensitivity**: inter-rubric label agreement 70.0%–83.4%; movement concentrated near the pragmatic commitment boundary (+1/0). The rubric variants confound semantics, examples, and verbosity — linguistic causality not established.
2. **Metric non-identifiability**: class-distribution skew makes some metrics uninformative. Within-one accuracy too easy (near-misses credited, majority class dominates); worst-class accuracy too noisy (rarest class has only two examples). Identifiable subset: exact accuracy, macro-F1, weighted κ.
3. **Rank instability**: full-metric rank aggregation disagrees on the closest model pair; restricting to the identifiable subset restores agreement across Bradley-Terry, Borda, and Ranked Pairs.

**Implication**: a model "winning" a supervised financial benchmark may be an artifact of metric choice, not capability. A metric-identifiability audit is required before any benchmark-based model-selection claim is defensible. Abstract only — treat as preliminary until full paper reviewed.

## Connections

- [[finance-career]] — financial NLP benchmark quality directly relevant to AI-in-finance tooling for S&T and capital markets
- [[agentic-evaluation]] — metric-identifiability audit is a general benchmark governance technique applicable beyond financial NLP

## TODO: source needed

- Non-LLM-era sources on financial NLP benchmark design (FinBERT, FLUE, FLANG, FinGPT eval)
- Primary sources on the JF-ICR corpus and Japanese financial disclosure language
