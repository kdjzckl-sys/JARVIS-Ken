---
title: "How Small Can You Go? LoRA Fine-Tuning 270M–8B Models for Merchant Information Extraction in Financial Transactions"
type: source
created: 2026-09-10
last_updated: 2026-09-10
source_id: 2026-09-10-how-small-can-you-go-lora-fine-tuning-270m-8b-models-for-mer
raw: raw/web/2026-09-10-how-small-can-you-go-lora-fine-tuning-270m-8b-models-for-mer.md
author: unknown
published: 2026-09-10
url: https://arxiv.org/abs/2606.08051
sources: []
tags: [lora, fine-tuning, financial-nlp, information-extraction, model-efficiency, throughput, merchant-data]
status: stub
---

# How Small Can You Go? LoRA Fine-Tuning 270M–8B Models for Merchant Information Extraction

arXiv:2606.08051v4 (cs.AI). Abstract only.

## Summary

Evaluates whether compact LoRA fine-tuned models can replace a deployed LLaMA 3.1-8B (rank-32, 96.95% F1) for merchant information extraction — converting noisy financial transaction descriptors into structured fields at production scale. 23 retained fine-tuning runs spanning Gemma 3 (270M–4B), Qwen 3.5 (0.8B–4B), Aya 3.35B, and LLaMA 3.1-8B across LoRA ranks, prompt formats, training templates, and 14 Databricks serving endpoints.

## Key claims

- **Rank-8 LLaMA 3.1-8B** reaches 96.75% F1 — only 0.20 points below the rank-32 production reference. LoRA rank is not a significant accuracy lever beyond rank 8.
- **`**load-bearing**` Qwen 3.5 4B + JSON-Only prompting**: 96.60% F1, 91.67% strict record-level exact match, 3.8× lower inverse-throughput time than rank-8 8B. This is the compact deployment target: near-production accuracy at substantially lower compute cost.
- **Qwen 3.5 0.8B**: 94.75% F1 — viable sub-1B model with <2.2pp accuracy loss vs. production reference.
- **Qwen Think vs. Nothink templates**: <0.004 F1 difference — reasoning-template overhead provides no extraction benefit.
- **Serving-stack degradation**: mean F1 change from local evaluation to 14 Databricks endpoints is −0.0081. Aya is the only family with a 2.7–5.1 point decline under serving — serving environment is an independent deployment-planning variable, not a benchmark afterthought.
- **Design conclusion**: "model selection must account for prompt choice, throughput, and serving-stack behavior" — three variables orthogonal to model size and LoRA rank alone.

## Quotes worth preserving

> "A rank-8 LLaMA fine-tune reaches 96.75% F1, only 0.20 points below the rank-32 production reference."

> "Qwen 3.5 4B with JSON-Only prompting reaches 96.60% F1 and strict record-level exact match of 91.67%, with a 3.8× lower inverse-throughput time estimate than the rank-8 8B model."

> "These results show that compact fine-tuned models can preserve most extraction accuracy, but model selection must account for prompt choice, throughput, and serving-stack behavior."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #56: any Auctus client build with a financial text extraction pipeline should default to 4B-class compact fine-tunes (Qwen 3.5 4B + JSON-Only) rather than 8B before evaluating the throughput–accuracy tradeoff; serving environment must be included in the evaluation plan
- [[supervised-financial-nlp]] — sixth axis (compact model selection for financial extraction): prompt choice + throughput + serving-stack behavior are independent measurement variables alongside the five previously documented axes (metric identifiability, evaluation protocol, sample efficiency, algorithmic determinism, candidate-set disambiguation); paper #130 in JARVIS cluster
- [[anchored-supervised-fine-tuning]] — sibling concept: low-data conservative SFT for production agentic tool-use; here the analogous finding is that low-rank LoRA (rank 8) preserves near-production accuracy on a structured extraction task
