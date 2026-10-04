---
title: "Emergent alignment and the projectability of ethical personas"
type: source
created: 2026-10-01
last_updated: 2026-10-01
raw: raw/web/2026-10-01-emergent-alignment-and-the-projectability-of-ethical-persona.md
source_id: 2026-10-01-emergent-alignment-and-the-projectability-of-ethical-persona
author: unknown
published: 2026-06
url: https://arxiv.org/abs/2606.09475
sources: []
tags: [alignment, emergent-alignment, constitutional-ai, persona-selection, projectability, llm-safety]
status: draft
---

# Emergent alignment and the projectability of ethical personas

arXiv:2606.09475. Investigates "emergent alignment" — the converse of emergent misalignment — and uses it to support and refine the Persona Selection Model (PSM) hypothesis while motivating a new desideratum for alignment evaluation: projectability. Abstract only.

## Summary

Work on "emergent misalignment" shows that finetuning LLMs on narrow tasks can induce broadly misaligned behavior. The PSM hypothesis explains the mechanism: during pretraining, LLMs learn to simulate many different characters and perspectives; post-training selects and refines one of these learned personas. This paper investigates the converse: **emergent alignment** — whether finetuning on narrow safety tasks reliably induces broad alignment beyond the narrow training distribution.

The authors finetune a helpful-only model using Constitutional AI (CAI): SFT samples generated from four constitutions encoding different alignment strategies (deontology, consequentialism, virtue ethics, subordinate-to-human-authority). For each constitution, narrow finetuning on two safety sub-categories produces emergent alignment across general safety categories — including categories explicitly filtered out of the training data.

A multidimensional ethical persona diagnostic then tests whether the finetuned model's behavioral signature matches the expected profile for its constitution (e.g., does the consequentialist-finetuned model agree more with utilitarian than deontological beliefs?). The results confirm the signature match but reveal significant variation in *projectability* — how well the broad ethical persona projects across held-out and filtered-out categories — across the four constitutions.

## Key claims

- **Narrow safety finetuning → broad alignment** (emergent alignment): reliable across all four constitutions and across general safety categories not in the training data. (**load-bearing** — empirically grounded converse of emergent misalignment; supports PSM as the mechanism)
- **Persona Selection Model (PSM) supported**: CAI finetuning selects and refines one of the LLM's pre-learned character simulations, which then projects its full behavioral signature beyond the narrow training task.
- **Ethical persona signatures confirmed**: each constitutionally finetuned model acquires the expected signature (e.g., consequentialist model shows significantly higher utilitarian vs. deontological agreement).
- **Significant cross-constitution variation in projectability**: broad and narrow finetuned CAI models differ substantially in how well they maintain the full ethical persona signature across held-out categories. Projectability is not a binary property.
- **Novel desideratum**: "alignment strategies should be evaluated, not just on their (in-distribution) general safety performance, but also specifically on their degree of coarse and fine-grained projectability."

## Quotes

> "Work on 'emergent misalignment' shows that finetuning LLMs on narrow tasks can induce broadly misaligned behavior. This supports the 'persona selection' (PSM) hypothesis: during pre-training, LLMs learn to simulate different characters/perspectives, which can be elicited and refined during post-training."

> "We conclude that alignment strategies should be evaluated, not just on their (in-distribution) general safety performance, but also specifically on their degree of coarse and fine-grained projectability."

## Applied implications

- **Model selection**: projectability is a new dimension in aligned model selection beyond in-distribution safety scores. Two models with identical general safety benchmarks may differ in how consistently their alignment extends to held-out or OOD categories — a critical gap for production deployments with heterogeneous input distributions.
- **JARVIS fleet**: agent alignment strategies should be evaluated for projectability. Narrow instruction-following finetuning may or may not project the full intended persona; the divergence is not visible from in-distribution eval alone.
- **Auctus deliverables**: any Auctus client build selecting or finetuning an aligned LLM must include a projectability check — not just benchmarked in-distribution safety — before deployment on tasks with broad input scope.

D75 in [[agentic-evaluation]] (constitutional alignment × projectability as a new evaluation axis). 34th instance of [[eval-safety-gap]] (in-distribution broad safety = proxy; cross-category + filtered-out-category projectability = target). Auctus delivery surface #81. Paper #155 in the JARVIS multi-agent cluster.

## Connections

- [[auctus-systems-and-ops]] — delivery surface #81; model selection for any Auctus client build deploying an aligned LLM must include a projectability check beyond in-distribution safety scores
- [[jarvis]] — fleet alignment evaluation; JARVIS agent alignment strategies require projectability validation, not just in-distribution safety benchmarking
- [[emergent-misalignment]] — direct converse: this paper establishes emergent alignment and provides the PSM mechanistic account underlying both directions; narrow finetuning can induce broad alignment or broad misalignment depending on the training signal
- [[emergent-alignment]] — new concept stub; this is the founding source
- [[persona-selection-model]] — new concept stub; this is the founding source; PSM is the mechanistic account of both emergent alignment and emergent misalignment
- [[ethical-persona-projectability]] — new concept stub; this is the founding source; projectability is the desideratum for evaluating alignment strategy scope
- [[synthetic-persona-pretraining]] — orthogonal approach: SPP installs a persona at pretraining scale; this paper shows post-training CAI finetuning selects and projects one of the already-learned pretraining personas; both approaches ground alignment in the persona-learning framework
- [[activation-steering]] — related: activation-steering can restore honesty in emergently misaligned models; PSM explains why both directions (misalignment and alignment) emerge from the same persona selection mechanism
- [[agentic-evaluation]] — D75: constitutional alignment × projectability as a new evaluation axis; significant variation in projectability across constitutions makes this an operationalizable quality gate
- [[eval-safety-gap]] — 34th instance: in-distribution safety score = proxy; cross-category + filtered-out-category projectability = target; the PSM mechanism explains why broad projection is not guaranteed by narrow finetuning performance
- [[deontology]] — one of the four constitutional alignment strategies tested; deontological constitution produces a distinct ethical persona signature
- [[virtue-ethics]] — one of the four constitutional alignment strategies tested; virtue ethics constitution produces a distinct ethical persona signature
- [[utilitarianism]] — consequentialist constitution is tested; model finetuned on consequentialist constitution agrees significantly more with utilitarian than deontological beliefs
