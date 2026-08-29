---
title: CAST — Concept-Guided Artifact Suppression Tuning
type: concept
created: 2026-08-28
last_updated: 2026-08-28
sources: [2026-08-28-making-clinical-language-models-auditable-concept-guided-fin]
tags: [clinical-nlp, healthcare, auditable-ai, sparse-autoencoder, interpretability, fine-tuning]
status: stub
---

# CAST — Concept-Guided Artifact Suppression Tuning

SAE-based framework for auditable clinical text classification. Addresses the failure mode where clinical language models exploit note-level artifacts (templates, separators, boilerplate) rather than patient-state signals, causing degradation under deployment shift.

## Mechanism (four stages)

1. **SAE feature extraction** — Sparse Autoencoders applied to intermediate Transformer activations yield sparse, human-auditable latent features.
2. **LLM-assisted latent labeling** — An LLM interpretation pipeline labels each SAE latent; ICD-10 retrieval constraints anchor the vocabulary to clinical coding standards.
3. **Artifact latent suppression** — Verified artifact latents are suppressed via residual subtraction during fine-tuning — targeted, not blanket regularization.
4. **Per-concept attribution** — Post-hoc per-concept attributions provide an audit trail linking each prediction to the clinical concepts that supported it and the artifact concepts suppressed during training.

## Result

Outperforms fine-tuned encoder baselines on MIMIC-IV discharge-note mortality prediction; competitive with strong LLM baselines. (arXiv:2608.27397v1 — abstract only; full quantitative results not yet retrieved.)

## Position in the clinical AI delivery stack

CAST is the **clinical-domain instance** of SAE-based mechanistic interpretability applied to production fine-tuning. Distinct from:
- [[activation-steering]] — runtime intervention (post-training); CAST is training-time suppression
- [[expert-mental-model]] / [[causal-prompt-engineering]] — prompt-layer expert knowledge encoding; CAST operates at the weight/activation level

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #33; clinical NLP builds require auditable concept attribution to survive regulatory scrutiny
- [[healthcare-front-office]] — the Auctus wedge this concept directly serves
- [[jarvis]] — model-internal interpretability relevant to any JARVIS agent that processes clinical text
- [[activation-steering]] — sibling SAE-family mechanism operating at inference time rather than training time
- [[2026-08-28-making-clinical-language-models-auditable-concept-guided-fin]] — founding source
