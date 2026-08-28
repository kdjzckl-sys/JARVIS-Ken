---
title: "Automatic Model Card Generation Using an LLM"
type: source
created: 2026-08-27
last_updated: 2026-08-27
sources: []
raw: raw/web/2026-08-27-automatic-model-card-generation-using-an-llm.md
source_id: 2026-08-27-automatic-model-card-generation-using-an-llm
author: unknown
published: unknown
url: https://arxiv.org/abs/2608.24807
tags: [model-documentation, llm-documentation, hugging-face, ml-transparency, ai-governance]
status: draft
---

# Automatic Model Card Generation Using an LLM

arXiv:2608.24807v1, cs.AI. Auto-clipped 2026-08-27. Abstract only.

## Summary

Two contributions for automating ML model documentation. **MCTidy**: LLM-based approach that reorganizes existing model cards into a standardized template — applied to 48 Hugging Face model cards; finds high information retention with minimal textual loss, accurate section assignment, rare hallucinations (primarily in descriptive sections), and strong stability across runs. **MCGenie**: LLM-based system that generates model cards directly from model repository data — evaluated on the same 48 models; achieves high semantic similarity (mean ~0.9) to human-authored cards; over half fully correct; most remaining errors minor. Generation quality depends strongly on availability of supporting resources, particularly associated papers.

## Key claims

- **load-bearing**: "Generation quality depended strongly on the availability of supporting resources, particularly associated papers" — no paper = degraded MCGenie output; the associated-paper is the primary context input.
- MCTidy achieves "high information retention with minimal textual loss, accurate section assignment, rare hallucinations primarily in descriptive sections, and strong stability across runs" — standardization is tractable for existing cards.
- Over half of MCGenie-generated cards were fully correct; most remaining errors minor — LLM generation of structured ML documentation is viable at scale.
- Hugging Face model cards are the benchmark corpus (48 models) — findings are grounded in the dominant open-model-sharing platform.

## Quotes worth preserving

> "Model cards are structured documents that summarize key information about machine learning models to improve transparency, usability, and accountability. However, they often lack a consistent structure, and many models provide no model cards, making comparison and interpretation difficult."

> "Our findings demonstrate the potential of LLM-based methods to enable scalable, standardized model card documentation."

## Connections

- [[hugging-face]] — primary evaluation corpus (48 model cards from the platform); Hugging Face is the dominant open-weight model distribution hub
- [[auctus-systems-and-ops]] — Auctus AI client deliverables include AI systems that may require model documentation for governance/client handoff; MCTidy/MCGenie pattern is a candidate automation layer; Auctus delivery checklist surface #26
- [[jarvis]] — JARVIS orchestrates LLM agents; model card generation is an adjacent documentation-automation pattern
- [[model-cards]] — the concept this paper operationalizes
