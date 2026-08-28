---
title: "When Do Supervised UQ Ensembles Improve LLM Hallucination Detection? A Robustness Study"
type: source
created: 2026-08-27
last_updated: 2026-08-27
sources: []
tags: [hallucination-detection, uncertainty-quantification, llm-evaluation, supervised-learning, robustness]
status: stub
raw: raw/web/2026-08-27-when-do-supervised-uq-ensembles-improve-llm-hallucination-de.md
source_id: 2026-08-27-when-do-supervised-uq-ensembles-improve-llm-hallucination-de
author: unknown
published: unknown
url: https://arxiv.org/abs/2608.24492
---

# When Do Supervised UQ Ensembles Improve LLM Hallucination Detection? A Robustness Study

arXiv:2608.24492v1 (cs.AI). Abstract only — treat quantitative findings as preliminary pending full paper. Paper #103 in the JARVIS multi-agent cluster.

## Summary

Systematic robustness study of supervised ensembling for LLM hallucination detection in closed-book settings (no retrieval, tools, or reference documents). A classifier is trained over heterogeneous Uncertainty Quantification (UQ) scorer outputs on a small domain-specific labeled dataset, then applied to out-of-sample hallucination classification. Three axes evaluated: sample efficiency, in-domain dataset transfer, and generation regime dependence.

## Key claims

- **load-bearing**: Supervised ensembles outperform the best individual scorer in 30 of 32 settings across four LLMs, nine datasets, and three generation regimes (short-form QA, long-form generation, code generation).
- **load-bearing**: Gains are realized from as few as 100 labeled instances — a practically deployable threshold for domain-specific QA gates.
- Ensembles retain most of their advantage under in-domain transfer with distribution shift: outperforming best non-ensemble scorer in 23 of 28 transfer settings.
- Sampling-based black-box ensembles are nearly as effective as full ensembles — model internals not required for strong performance.
- Single-generation white-box ensembles offer limited benefit — single-pass internal signals are insufficient; diversity across UQ scorers (not whitebox depth) drives gains.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #29: supervised UQ ensembles are the practical architecture for hallucination detection in client-facing LLM outputs; 100-label threshold is operationally achievable per client deployment
- [[jarvis]] — JARVIS dispatch quality gate: UQ ensemble approach applies to detecting hallucinations in subagent outputs without retrieval infrastructure
- [[hallucination-detection-uq]] — founding source for this concept
- [[agentic-evaluation]] — D41 in the evaluation hierarchy: closed-book hallucination detection methodology as a quality-gate axis
- [[eval-safety-gap]] — hallucination is a proxy-target divergence failure at the output layer; UQ ensembles detect the failure; supervised framing resolves the measurement problem partially
- [[supervised-financial-nlp]] — adjacent supervised evaluation discipline; the 100-label practical threshold generalizes to NLP tasks beyond financial classification
