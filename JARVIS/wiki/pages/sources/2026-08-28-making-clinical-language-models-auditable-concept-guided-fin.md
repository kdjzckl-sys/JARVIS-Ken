---
title: "Making Clinical Language Models Auditable: Concept-Guided Fine-Tuning for Robust Prediction"
type: source
created: 2026-08-28
last_updated: 2026-08-28
raw: raw/web/2026-08-28-making-clinical-language-models-auditable-concept-guided-fin.md
source_id: 2026-08-28-making-clinical-language-models-auditable-concept-guided-fin
author: unknown
published: 2026-08-28
url: https://arxiv.org/abs/2608.27397
sources: []
tags: [clinical-nlp, healthcare, auditable-ai, sparse-autoencoder, interpretability, auctus, jarvis]
status: stub
---

# Making Clinical Language Models Auditable: Concept-Guided Fine-Tuning for Robust Prediction

arXiv:2608.27397v1 (cross-listed cs.AI). Abstract only.

## Summary

Proposes CAST (Concept-guided Artifact Suppression Tuning), an SAE-based framework for auditable clinical text classification. Clinical language models achieve strong in-hospital accuracy but fail under deployment shifts because they exploit note-specific artifacts (templates, separators, boilerplate) that don't reflect patient state. CAST addresses this by using Sparse Autoencoders to surface interpretable activation features, selectively suppressing artifact latents during fine-tuning, and generating post-hoc per-concept audit trails. Evaluated on MIMIC-IV discharge-note mortality prediction.

## Key claims

- **`load-bearing`** CAST uses Sparse Autoencoders to expose sparse, human-auditable features from intermediate Transformer activations, labels SAE latents with an LLM-assisted interpretation pipeline and ICD-10 retrieval constraints, suppresses verified artifact latents via residual subtraction during fine-tuning, and provides post-hoc per-concept attributions for auditing model decisions.
- CAST improves over its corresponding fine-tuned encoder baselines on MIMIC-IV discharge-note mortality prediction and remains competitive with strong LLM baselines.
- The mechanism separates clinical-concept latents from artifact latents (note templates, separators, boilerplate) — suppression is targeted, not a blanket regularization.
- An LLM-assisted interpretation pipeline combined with ICD-10 retrieval constraints is the labeling mechanism for SAE latents — making the audit trail vocabulary-aligned with clinical coding standards.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #33: clinical NLP deployments require auditable feature attribution; CAST pattern (SAE concept labeling + artifact suppression + per-prediction audit trail) is the architecture for defensible clinical AI deliverables
- [[healthcare-front-office]] — direct clinical AI delivery pattern; ICD-10-aligned audit trails are the accountability layer clinical clients will require for regulatory exposure
- [[jarvis]] — SAE-based interpretability is the model-internal auditing layer, relevant whenever agent dispatches process clinical or structured health data
- [[activation-steering]] — sibling mechanism in the SAE/activation-space family; CAST suppresses artifact latents at fine-tuning time; activation steering intervenes at runtime; complementary, not competing
- [[cast-clinical-artifact-suppression]] — founding source for this concept
