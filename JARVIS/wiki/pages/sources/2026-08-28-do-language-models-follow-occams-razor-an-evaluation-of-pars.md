---
title: "Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning"
type: source
created: 2026-08-28
last_updated: 2026-08-28
source_id: 2026-08-28-do-language-models-follow-occams-razor-an-evaluation-of-pars
raw: raw/web/2026-08-28-do-language-models-follow-occams-razor-an-evaluation-of-pars.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2509.03345
tags: [llm, reasoning, parsimony, evaluation, non-deductive-reasoning, occams-razor]
status: stub
---

# Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning

arXiv:2509.03345v3 (cs.AI). Auto-clipped 2026-08-28. Abstract only.

## Summary

Evaluates whether LLMs adhere to Occam's Razor when performing non-deductive reasoning (inductive + abductive). Non-deductive reasoning produces many valid hypotheses; parsimony — preferring the simplest correct one — is the quality criterion prior work ignores. The paper introduces a synthetic generation framework and a new automated parsimony metric. D42 in [[agentic-evaluation]]. Paper #104 in JARVIS multi-agent cluster.

## Key claims

- **load-bearing**: "LLMs can perform inductive and abductive reasoning in simple scenarios, but struggle with complex world models and with producing high-quality hypotheses, even with popular reasoning-enhancing techniques such as in-context learning and RLVR." High quality = correct AND simplest (Occam's Razor criterion).
- Non-deductive reasoning — inductive and abductive simultaneously — has many valid hypotheses; the simplest is "often most useful" but prior LLM evaluation ignores this.
- New synthetic framework generates reasoning questions expressible in first-order logic, covering both inductive and abductive reasoning simultaneously.
- New automated metric assesses whether hypotheses quantitatively adhere to Occam's Razor (quality = correct + parsimonious).

## What makes this distinct from prior reasoning-quality evaluation

The six-dimension behavioral framework ([[llm-reasoning-quality]]) evaluates *how* a model reasons (coherence, robustness, consistency, efficiency, correctness, stability). This paper evaluates *which hypothesis the model chooses when multiple correct ones exist* — a selection-criterion layer entirely absent from the six dimensions. ICL and RLVR, the two dominant reasoning-enhancement techniques, do not resolve the parsimony gap.

## Connections

- [[auctus-systems-and-ops]] — hypothesis selection in client-facing diagnostic or classification pipelines implicates parsimony; a model choosing a valid but complex hypothesis over a simpler equivalent is harder to audit and justify to clients
- [[jarvis]] — JARVIS dispatch agents producing hypotheses or explanations (e.g. in research or planning tasks) are subject to the same non-deductive reasoning gap; correctness alone is insufficient as the output quality criterion
- [[llm-reasoning-quality]] — parsimony is orthogonal to the six dimensions; adds a seventh axis specific to non-deductive reasoning tasks where multiple correct hypotheses exist
- [[agentic-evaluation]] — D42; tests a capability gap (hypothesis parsimony) invisible to all 41 prior dimensions, which evaluate output quality, retrieval, process coherence, bias, safety, and capability ceilings but not simplicity preference among valid alternatives
- [[llm-parsimony]] — concept hub for this paper
