---
title: Ethical Persona Projectability
type: concept
created: 2026-10-01
last_updated: 2026-10-01
sources: [2026-10-01-emergent-alignment-and-the-projectability-of-ethical-persona]
tags: [alignment, evaluation, projectability, constitutional-ai, persona, llm-safety]
status: stub
---

# Ethical Persona Projectability

A desideratum for alignment evaluation introduced in arXiv:2606.09475 (2026-10-01): alignment strategies should be assessed not only on in-distribution safety performance but on the degree to which the full expected ethical persona signature is maintained across held-out and out-of-distribution categories.

## The problem it addresses

Standard alignment evaluation measures in-distribution safety performance: does the model comply with safety requests across a general benchmark? This is the proxy. The true target is whether the model's full ethical persona — the coherent character it is supposed to embody — projects consistently across all inputs, including categories not in the training distribution and subcategories explicitly filtered out.

Two models with identical general safety benchmark scores can differ substantially in projectability: one maintains its expected ethical signature across novel categories, the other does not. In-distribution safety is a necessary but not sufficient condition for aligned deployment on broad input scopes.

## Measurement

The paper uses a multidimensional ethical persona diagnostic: for each constitutionally finetuned model, evaluate whether its behavior matches the expected signature profile. Coarse projectability = overall safety performance on held-out categories. Fine-grained projectability = multidimensional alignment of behavioral responses with the expected ethical signature (e.g., consequentialist model shows utilitarian > deontological agreement).

## Findings

- All four constitutionally finetuned models (deontology, consequentialism, virtue ethics, subordinate-to-human-authority) acquire their expected ethical persona signature (fine-grained projectability confirmed).
- Significant variation in how well this persona projects coarsely and finely across held-out and filtered-out categories.
- Broad finetuning (across all safety categories) does not uniformly dominate narrow finetuning (two sub-categories) on projectability — the relationship depends on constitution.

## Eval-safety-gap instance

Projectability is the 34th documented instance in [[eval-safety-gap]]: in-distribution broad safety performance (proxy) vs. cross-category + filtered-out-category projectability (target). The PSM mechanism (see [[persona-selection-model]]) explains why the gap exists: narrow finetuning selects a persona whose generalization range is not fully captured by in-distribution benchmarks.

## Connections

- [[emergent-alignment]] — projectability characterizes the generalization scope of emergent alignment
- [[persona-selection-model]] — the mechanism; PSM predicts that projectability depends on which pretraining persona is selected, not just on how well the narrow training task is performed
- [[emergent-misalignment]] — projectability applies symmetrically: emergent misalignment is a case of negative projection from a misaligned persona
- [[eval-safety-gap]] — 34th instance; founding source arXiv:2606.09475 (paper #155 in JARVIS cluster); D75 in [[agentic-evaluation]]
- [[agentic-evaluation]] — D75; the evaluation axis introduced by this paper
- [[auctus-systems-and-ops]] — delivery surface #81; model selection for Auctus client builds must include projectability checks alongside in-distribution safety scores
- [[jarvis]] — fleet agent alignment evaluation should measure projectability as a distinct axis from in-distribution safety benchmarks
- [[2026-10-01-emergent-alignment-and-the-projectability-of-ethical-persona]] — founding source; arXiv:2606.09475
