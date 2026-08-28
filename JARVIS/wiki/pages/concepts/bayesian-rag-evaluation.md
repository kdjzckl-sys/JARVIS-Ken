---
title: Bayesian RAG Evaluation
type: concept
created: 2026-08-27
last_updated: 2026-08-27
sources: [2026-08-27-the-rat-a-unified-bayesian-model-for-rag-evaluation]
tags: [rag, evaluation, bayesian, retrieval, abstention, annotation-allocation]
status: stub
---

# Bayesian RAG Evaluation

Probabilistic framework for evaluating Retrieval-Augmented Generation pipelines by jointly modeling the pipeline's component behaviors rather than collapsing them into a single task-success metric.

## Core idea

Standard RAG evaluation measures end-to-end accuracy (did the user get a correct answer?). This marginal metric conflates three structurally distinct component behaviors:

1. **Retrieval success** — did the retriever surface relevant content?
2. **Abstention behavior** — did the generator appropriately recognize when retrieval failed and abstain?
3. **Answer correctness given retrieval outcome** — conditional on retrieval succeeding, did the generator produce a correct answer?

Factorizing evaluation along this conditional structure (the pipeline's information flow) reveals behavioral differences between configurations that marginal accuracy treats as equivalent.

## Annotation-allocation finding

Retrieval-success annotations are more informative than task-success annotations for estimating policy adherence — this is non-obvious because task success is the downstream outcome practitioners care about. The RAT framework provides an information-theoretic explanation: policy adherence is most directly revealed by retrieval-layer behavior, and labeling there is the highest-leverage annotation budget decision.

Practical implication: when annotation budget is limited, label the retrieval outcome (did the retriever succeed?) rather than only the final answer (was the user answer correct?).

## LLM-as-judge integration

The framework treats LLM-as-a-judge annotations as calibrated noisy observations within the same Bayesian model. Practitioners can combine human-labeled judgments with cheaper automated assessments without abandoning probabilistic structure — the calibration step handles the noise in automated scores.

## Relationship to EvalSafetyGap

The annotation-allocation finding is a concrete RAG-domain instance of the [[eval-safety-gap]] proxy-target divergence thesis: task-success is the standard proxy, but policy adherence is the target. The Bayesian decomposition reveals the gap the marginal proxy conceals.

## TODO: source needed

Full paper text (arXiv:2608.24753). Abstract only in wiki. Treat all quantitative claims as preliminary.

## Connections

- [[auctus-systems-and-ops]] — RAG evaluation discipline for Auctus deliverables
- [[jarvis]] — JARVIS hybrid recall architecture is a RAG pipeline; this framework applies to its evaluation
- [[agentic-evaluation]] — D40 in the evaluation hierarchy
- [[eval-safety-gap]] — proxy-target divergence instantiation in RAG evaluation
- [[intent-guided-decoding]] — sibling concept: IGD arbitrates retrieval-context vs. parametric memory; Bayesian RAG evaluation provides the framework to evaluate that system
- [[2026-08-27-the-rat-a-unified-bayesian-model-for-rag-evaluation]] — founding source; arXiv:2608.24753v1; abstract only
