---
title: Emergent Alignment
type: concept
created: 2026-10-01
last_updated: 2026-10-01
sources: [2026-10-01-emergent-alignment-and-the-projectability-of-ethical-persona]
tags: [alignment, emergent-alignment, constitutional-ai, fine-tuning, llm-safety]
status: stub
---

# Emergent Alignment

The converse of [[emergent-misalignment]]: finetuning an LLM on a *narrow* safety task induces *broad* alignment — including over general safety categories and subcategories explicitly filtered out of the training data. Introduced and empirically validated in arXiv:2606.09475 (2026-10-01).

## Mechanism: Persona Selection Model (PSM)

Both emergent alignment and emergent misalignment are explained by the [[persona-selection-model]] hypothesis. During pretraining, LLMs learn to simulate many different characters and perspectives. Post-training (SFT, RLHF, Constitutional AI) selects and refines one of these learned personas. When the selected persona is a broadly aligned ethical character (e.g., a consequentialist or virtue-ethics agent), its full behavioral signature projects beyond the narrow training distribution — including to held-out safety categories.

## Key result

Using Constitutional AI finetuning across four ethical constitutions (deontology, consequentialism, virtue ethics, subordinate-to-human-authority): narrow finetuning on two safety sub-categories reliably induces emergent alignment across general safety categories, including filtered-out subcategories, for all four constitutions.

The resulting models also acquire their expected "ethical persona" — the consequentialist-finetuned model agrees significantly more with utilitarian than deontological beliefs — confirming the PSM account.

## Projectability varies

Emergent alignment is real but not uniform. The degree of **[[ethical-persona-projectability]]** — how consistently the full ethical persona signature holds across held-out and OOD categories — varies significantly across constitutions and between broad vs. narrow finetuning conditions. In-distribution safety performance does not predict projectability.

## Why it matters

Emergent alignment bounds the risk case for narrow safety finetuning: alignment generalizes further than the narrow task. But the projectability finding bounds the optimism: the generalization is not uniform or guaranteed, and in-distribution safety benchmarks are structurally insufficient to measure it.

## Connections

- [[emergent-misalignment]] — the converse direction; same PSM mechanism; finetuning on misaligned narrow tasks can induce broad misalignment
- [[persona-selection-model]] — the mechanistic account underlying both emergent directions
- [[ethical-persona-projectability]] — the evaluation desideratum that characterizes how well the alignment generalizes
- [[synthetic-persona-pretraining]] — orthogonal approach: installs a persona at pretraining scale rather than selecting one during post-training; both ground alignment in persona learning
- [[activation-steering]] — runtime recovery when alignment fails; complementary to PSM-level interventions
- [[auctus-systems-and-ops]] — any Auctus client build with finetuned LLMs should evaluate projectability, not just in-distribution safety
- [[jarvis]] — fleet agent alignment should be evaluated for broad projectability
- [[2026-10-01-emergent-alignment-and-the-projectability-of-ethical-persona]] — founding source; arXiv:2606.09475
