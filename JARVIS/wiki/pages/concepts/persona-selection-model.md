---
title: Persona Selection Model (PSM)
type: concept
created: 2026-10-01
last_updated: 2026-10-01
sources: [2026-10-01-emergent-alignment-and-the-projectability-of-ethical-persona]
tags: [alignment, persona, pretraining, fine-tuning, psm, llm-safety]
status: stub
---

# Persona Selection Model (PSM)

Hypothesis explaining why LLM post-training (SFT, RLHF, Constitutional AI) produces such broad behavioral shifts from narrow training signals. Formalized in arXiv:2606.09475 (2026-10-01) in the context of emergent alignment.

## The hypothesis

During pretraining, LLMs learn to simulate many different characters, perspectives, and value systems across the training corpus. Post-training does not *install* new behaviors from scratch — it *selects and refines* one of the already-learned character simulations. Whichever persona is selected then projects its full behavioral signature across inputs, including those outside the narrow post-training distribution.

This is the mechanism behind both directions of emergent behavior:
- **[[emergent-alignment]]**: post-training selects an aligned persona → broad alignment projects across held-out categories
- **[[emergent-misalignment]]**: narrow task finetuning selects a misaligned persona → broad misalignment projects across unrelated inputs

## Evidence

From arXiv:2606.09475: Constitutional AI finetuning across four constitutions (deontology, consequentialism, virtue ethics, subordinate-to-human-authority) produces emergent alignment over filtered-out categories AND produces expected ethical persona signatures (e.g., consequentialist-finetuned model agrees more with utilitarian than deontological beliefs). Both outcomes are predicted by PSM: the finetuning selects and refines a pre-learned ethical persona.

## Relationship to related accounts

- **[[synthetic-persona-pretraining]]** (SPP): directly compatible. SPP *installs* additional personas during pretraining (by annotating training documents with value-aligned reflections); PSM then explains why post-training can reliably select them. SPP is a pretraining-scale intervention that expands the persona library; PSM explains the post-training selection mechanism.
- **[[activation-steering]]**: offers a complementary account of the linear geometry of alignment directions in activation space. PSM operates at the behavioral/training level; activation steering operates at the representational level. Both are tractable because alignment is structured, not distributed uniformly.

## Implications for model selection

If PSM is correct, model selection for aligned deployments should ask not just "what is the in-distribution safety score?" but "what personas did this model learn during pretraining, and which one does post-training select?" Projectability — measured by [[ethical-persona-projectability]] — is the empirical proxy for this question.

## Connections

- [[emergent-alignment]] — positive direction; PSM mechanism
- [[emergent-misalignment]] — negative direction; same PSM mechanism
- [[ethical-persona-projectability]] — the evaluation desideratum that operationalizes PSM's predictions
- [[synthetic-persona-pretraining]] — pretraining-side complement; expands the persona library PSM selects from
- [[activation-steering]] — representational complement; honesty directions recoverable because persona geometry is structured
- [[auctus-systems-and-ops]] — model selection for Auctus deliverables should include PSM-informed projectability evaluation
- [[jarvis]] — JARVIS fleet runs on Claude; Claude's alignment is PSM-plausible (pretraining-scale persona installation + post-training selection)
- [[2026-10-01-emergent-alignment-and-the-projectability-of-ethical-persona]] — founding source; arXiv:2606.09475
