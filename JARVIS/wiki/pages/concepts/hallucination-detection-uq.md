---
title: Hallucination Detection via Uncertainty Quantification
type: concept
created: 2026-08-27
last_updated: 2026-08-27
sources: [2026-08-27-when-do-supervised-uq-ensembles-improve-llm-hallucination-de]
tags: [hallucination-detection, uncertainty-quantification, llm-evaluation, supervised-learning, closed-book]
status: stub
---

# Hallucination Detection via Uncertainty Quantification

Methods for detecting when an LLM has hallucinated (produced unfaithful or factually incorrect outputs) in closed-book settings — without retrieval, external tools, or reference documents at inference time. UQ-based approaches extract uncertainty signals from the model's own generation process and use those signals to classify outputs as hallucinated or trustworthy.

## UQ scorer types

Two broad signal families:

- **White-box**: access to model internals (token probabilities, attention patterns, hidden states). Richer signals, but requires model access.
- **Black-box (sampling-based)**: requires only the ability to sample multiple generations. Computes consistency, entropy, or semantic agreement across samples. Nearly as effective as full ensembles (arXiv:2608.24492).

Single-generation white-box signals offer limited benefit — diversity across scorers, not whitebox depth, drives ensemble gains.

## Supervised ensembling result

**Founding source**: arXiv:2608.24492 (paper #103 in JARVIS cluster). Key finding: training a classifier over heterogeneous UQ scorer outputs on a small labeled dataset substantially outperforms any individual scorer.

- **30 of 32 settings** improved over best individual scorer (4 LLMs × 9 datasets × 3 regimes)
- **100 labeled instances** sufficient to realize gains — operationally achievable per deployment
- **23 of 28 transfer settings** retain advantage under distribution shift

## Practical deployment implication

For any Auctus client AI deployment or JARVIS subagent output where ground truth is unavailable at inference time, a lightweight supervised UQ ensemble can serve as the hallucination detection gate. The 100-label threshold means domain-specific labeled data is achievable in small client engagements without a full annotation pipeline.

## TODO: source needed

- Primary sources on individual UQ scorer families (semantic entropy, eigenvalue methods, verbalized confidence)
- Comparison with RAG-based grounding approaches (when retrieval IS available)
- Application of UQ ensembles to multi-turn / agentic trajectory hallucination

## Connections

- [[auctus-systems-and-ops]] — delivery checklist surface #29; practical QA gate for client LLM deployments in closed-book settings
- [[jarvis]] — subagent output quality gate; UQ ensemble applies without retrieval infrastructure
- [[agentic-evaluation]] — D41 in the evaluation hierarchy; hallucination detection as a closed-book quality axis
- [[eval-safety-gap]] — hallucination is the prototypical proxy-target divergence failure at the output layer; UQ detection partially resolves the measurement problem
- [[supervised-financial-nlp]] — parallel supervised methodology in NLP; 100-label threshold generalizes
- [[2026-08-27-when-do-supervised-uq-ensembles-improve-llm-hallucination-de]] — founding source
