---
title: Explanation-Augmented Prompting
type: concept
created: 2026-08-18
last_updated: 2026-08-18
sources: [2026-08-18-when-do-explanations-help-in-context-learning-a-comparative]
tags: [prompting, icl, nlp, few-shot]
status: stub
---

# Explanation-Augmented Prompting

The practice of including natural language explanations (NLEs) alongside examples in few-shot ICL prompts to improve downstream task performance. NLEs act as rationales — they tell the model *why* a label is correct, not just what it is.

## Source taxonomy

Three sources of NLEs, ranked by data cost:

1. **Human-written** — highest quality baseline, available only for tasks with curated annotation datasets.
2. **Self-generated (self-NLEs)** — the same model being prompted generates its own rationales during a prior step; cheapest but most sensitive to selection strategy.
3. **External-LLM-generated** — a separate (often stronger) model generates rationales; competitive with human rationales on classification tasks (founding source below).

## Key design constraints (founding source: arXiv:2608.16627)

- External LLM-NLEs are competitive with human rationales on classification benchmarks — the data-cost advantage is real and should be the default when human annotations are unavailable.
- Self-NLEs underperform external LLMs and are sensitive to how faithfulness filtering is applied; do not assume faithfulness-based selection universally helps.
- Math reasoning is more model- and source-dependent — no single NLE strategy dominates.
- Different faithfulness metrics disagree substantially on which self-NLE examples to select; metric choice is a hyperparameter that needs evaluation, not a solved problem.

## Applied to JARVIS / Auctus

When building few-shot prompting pipelines:

- Prefer external-LLM-generated rationales over self-generated ones when classification accuracy is the target.
- Treat faithfulness-based self-NLE filtering as experimental, not as a default quality boost.
- On reasoning tasks (math, multi-step logic), validate NLE strategy per model family — don't assume transfer.

## Connections

- [[jarvis]] — entity hub; JARVIS agent prompting uses ICL patterns throughout dispatch chain.
- [[auctus-systems-and-ops]] — entity hub; Auctus client pipeline builds use few-shot prompting extensively.
- [[agentic-evaluation]] — D-axis context for prompting pipeline performance evaluation.
- [[llm-reasoning-quality]] — related concept: reasoning quality is orthogonal to output correctness; NLE-augmented prompting addresses the correctness axis but may not improve coherence.
