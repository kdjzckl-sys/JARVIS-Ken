---
title: "The RAT: A Unified Bayesian Model for RAG Evaluation"
type: source
created: 2026-08-27
last_updated: 2026-08-27
sources: []
raw: raw/web/2026-08-27-the-rat-a-unified-bayesian-model-for-rag-evaluation.md
source_id: 2026-08-27-the-rat-a-unified-bayesian-model-for-rag-evaluation
author: unknown
published: 2026-08-27
url: https://arxiv.org/abs/2608.24753
tags: [rag, evaluation, bayesian, retrieval, abstention, llm-as-judge]
status: stub
---

# The RAT: A Unified Bayesian Model for RAG Evaluation

arXiv:2608.24753v1 (cs.AI), abstract only. Paper #102 in the JARVIS multi-agent cluster.

## Summary

Introduces the RAT (Retrieval-Augmented Testing) framework — a Bayesian evaluation model for RAG systems that jointly models three pipeline components: retrieval success, abstention behavior, and answer correctness. The factorization follows the pipeline's information flow, producing conditional distributions rather than the marginal accuracy metrics that standard RAG evaluation uses. Applied across 27 RAG configurations (3 datasets × 3 retrievers × 3 generators). Key additional finding: retrieval-success annotations are informationally asymmetric to task-success annotations — retrieval-success annotations are more informative for estimating policy adherence, with an information-theoretic explanation provided. Extended to treat LLM-as-a-judge scores as calibrated noisy observations within the same probabilistic model.

## Key claims

- **load-bearing**: "The conditional decomposition reveals substantial behavioral differences between systems that appear equivalent under marginal metrics." — marginal task-success metrics collapse distinctions that conditional Bayesian decomposition preserves.
- **load-bearing**: "Retrieval-success annotations are more informative than task-success annotations for estimating policy adherence" — the annotation-allocation problem has a non-obvious optimum: label the retrieval component, not just the final answer.
- The model distinguishes two notions of task success: whether the user received a correct answer (generator success) and whether the generator behaved appropriately given the retrieval outcome (policy adherence). These are not interchangeable.
- LLM-as-a-judge scores are incorporated as calibrated noisy observations — practitioners can mix limited human labels with cheaper automated assessments without discarding the probabilistic structure.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #28: RAG pipelines inside Auctus deliverables should be evaluated with retrieval-success annotations, not task-success-only proxies; marginal metrics hide real behavioral differences
- [[jarvis]] — JARVIS's hybrid recall system (keyword + semantic via RRF) is a RAG architecture; this framework is the principled evaluation methodology for it
- [[agentic-evaluation]] — D40 in the evaluation hierarchy: Bayesian conditional decomposition of RAG pipeline evaluation
- [[bayesian-rag-evaluation]] — founding source for this concept
- [[eval-safety-gap]] — annotation-allocation asymmetry is a proxy-target divergence in RAG evaluation: task-success is the cheaper proxy but the weaker estimator of policy adherence; structurally fits the Goodhart Instability Decomposition
- [[intent-guided-decoding]] — sibling RAG evaluation concern: IGD addressed the retrieval-context vs. parametric-memory arbitration problem; RAT addresses how to evaluate the pipeline that includes that arbitration
