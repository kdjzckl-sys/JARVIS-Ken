---
title: "Measurement Risk in Supervised Financial NLP: Rubric and Metric Sensitivity on JF-ICR"
type: source
created: 2026-07-15
last_updated: 2026-07-15
raw: raw/web/2026-07-15-measurement-risk-in-supervised-financial-nlp-rubric-and-metr.md
source_id: 2026-07-15-measurement-risk-in-supervised-financial-nlp-rubric-and-metr
author: unknown
published: unknown
url: https://arxiv.org/abs/2604.27374
tags: [financial-nlp, benchmarks, evaluation, llm, supervised-learning]
status: draft
---

# Measurement Risk in Supervised Financial NLP: Rubric and Metric Sensitivity on JF-ICR

## Summary

arXiv:2604.27374 (cs.AI). Abstract only — full paper not clipped. Auto-clipped from arXiv cs.AI feed 2026-07-15. Studies measurement risk in supervised financial NLP benchmarks using JF-ICR (Japanese Financial Implicit-Commitment Recognition) — a 253-item pinned test split — across 4 frontier LLMs × 5 rubrics × 3 temperatures × 5 ordinal metrics. The hidden assumption that gold labels make benchmark evidence objective breaks down when the evaluation ruler itself is sensitive to rubric wording, metric choice, or aggregation policy. The contribution is a reporting discipline for supervised financial benchmarks, not a new leaderboard.

## Key claims

- **load-bearing** Rubric wording materially changes model-assigned labels: inter-rubric agreement (R2–R3) ranges from 70.0% to 83.4%, with movement concentrated near the +1/0 implicit-commitment boundary. Consistent with a pragmatic-boundary interpretation, but the present variants confound semantics, examples, and verbosity — linguistic causality is not validated.
- Not every metric remains informative under the JF-ICR class distribution: within-one accuracy is too easy (near-misses receive credit, majority class dominates); worst-class accuracy is too noisy (rarest class has only two examples). Identifiable subset: exact accuracy, macro-F1, and weighted κ.
- Ranking claims become defensible only after a metric-identifiability audit: Bradley-Terry, Borda, and Ranked Pairs agree on the identifiable metric subset; the full five-metric sweep produces rank disagreement on the closest model pair.

## Quotes worth preserving

> "A hidden assumption is that gold labels make such evidence objective. This assumption breaks down when the benchmark ruler itself is sensitive to rubric wording, metric choice, or aggregation policy."

> "The contribution is not a new leaderboard, but a reporting discipline for supervised financial benchmarks whose gold labels exist and whose evaluation ruler still requires governance."

## Connections

- [[finance-career]] — paper addresses LLMs as "credible readers of earnings calls, investor-relations Q&A, guidance, and disclosure language"; benchmark governance for financial AI directly relevant to the S&T / AI-in-finance track
- [[supervised-financial-nlp]] — domain concept stub created during this ingest; this paper is the founding source
