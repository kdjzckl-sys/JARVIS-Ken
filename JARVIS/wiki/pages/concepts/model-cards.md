---
title: Model Cards
type: concept
created: 2026-08-27
last_updated: 2026-08-27
sources: [2026-08-27-automatic-model-card-generation-using-an-llm]
tags: [ml-transparency, model-documentation, ai-governance, responsible-ai]
status: stub
---

# Model Cards

Structured documents summarizing key information about machine learning models to improve transparency, usability, and accountability. Cover intended use, evaluation results, training data, limitations, and ethical considerations. Introduced by Mitchell et al. (Google, 2019); adopted as the de facto standard on Hugging Face.

**Problem**: model cards often lack consistent structure; many models ship with none — making comparison and interpretation difficult at scale.

**Automation finding** (arXiv:2608.24807): LLM-based generation (MCGenie) achieves mean semantic similarity ~0.9 to human-authored cards on 48 Hugging Face models; standardization of existing cards (MCTidy) retains information with minimal loss and rare hallucinations. Generation quality depends strongly on availability of associated papers as context.

## Auctus relevance

When Auctus delivers an AI system to a client, a model card is a candidate governance artifact for the handoff package — summarizing the deployed model's capabilities, limitations, and evaluation results. MCTidy/MCGenie pattern (LLM-generated cards from repo data) is a scalable automation candidate for this. Auctus delivery checklist surface #26.

## Connections

- [[hugging-face]] — primary platform hosting model cards; the 48-model evaluation corpus
- [[auctus-systems-and-ops]] — delivery checklist surface #26 (model documentation governance for client AI handoffs)
- [[jarvis]] — adjacent documentation-automation pattern for LLM agent systems
- [[ai-governance-legitimacy]] — model cards are a transparency mechanism addressing the opacity failure site
