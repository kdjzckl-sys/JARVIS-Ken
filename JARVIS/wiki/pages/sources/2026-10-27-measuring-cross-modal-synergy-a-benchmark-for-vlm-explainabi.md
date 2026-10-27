---
title: "Measuring Cross-Modal Synergy: A Benchmark for VLM Explainability"
type: source
created: 2026-10-27
last_updated: 2026-10-27
raw: raw/web/2026-10-27-measuring-cross-modal-synergy-a-benchmark-for-vlm-explainabi.md
source_id: 2026-10-27-measuring-cross-modal-synergy-a-benchmark-for-vlm-explainabi
author: unknown
published: unknown
url: https://arxiv.org/abs/2605.22168
sources: []
tags: [vlm, xai, explainability, multimodal, evaluation, shapley, agentic-evaluation]
status: stub
---

# Measuring Cross-Modal Synergy: A Benchmark for VLM Explainability

arXiv:2605.22168v2 (cs.AI). Abstract only. Auto-clipper autonomous ingest 2026-10-27. D103 in [[agentic-evaluation]]. Auctus delivery surface #112. Paper #185 in JARVIS multi-agent cluster.

## Summary

Vision-Language Model (VLM) explainability evaluation is currently broken. Standard post-hoc explainers are validated with unimodal perturbation metrics, but those metrics fail because multimodal datasets carry language priors and modality biases that let VLMs answer visual queries using text alone — cross-modal redundancy. The result: unimodal metrics systematically penalize faithful explainers and cause evaluation collapse where visual and textual explainer rankings contradict each other.

The paper introduces Synergistic Faithfulness (F_syn), a scalable metric rooted in the Shapley Interaction Index that strictly isolates the joint Harsanyi dividend between modalities. Key empirical results: ρ = 0.93 correlation with ground truth at up to 88× computational speedup vs. exact computation. Evaluated 9 XAI methods across 3 VLM architectures and 3 benchmark datasets.

## Key claims

- **load-bearing**: "unimodal metrics penalize faithful explainers, triggering an evaluation collapse where visual and textual rankings fundamentally contradict each other" — the evaluation failure is structural (cross-modal redundancy in datasets), not incidental.
- VLMs frequently exhibit cross-modal redundancy: they answer visual queries using text alone due to language priors and modality biases in multimodal datasets.
- F_syn (Shapley Interaction Index / Harsanyi dividend) is a highly accurate surrogate (ρ = 0.93) for true cross-modal faithfulness at up to 88× speedup.
- XAI methods proposed specifically for VLMs heavily over-index on visual salience and significantly underperform adapted attention-based methods at capturing true cross-modal synergy.
- Scope: 9 XAI methods × 3 VLM architectures × 3 benchmark datasets. Code at https://github.com/serval-uni-lu/xai-vlms-benchmark.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #112: any Auctus client build deploying VLMs with post-hoc XAI explanations (multimodal customer service, document-image workflows, visual-language quality gates) must validate explainer quality against cross-modal synergy, not unimodal perturbation metrics; the standard evaluation approach produces rankings that can contradict the faithful ranking; F_syn is the current best available proxy (ρ=0.93, 88× faster than exact); abstract only; arXiv:2605.22168; paper #185 in JARVIS cluster. D103 in [[agentic-evaluation]]. 49th instance of [[eval-safety-gap]]. See [[vlm-cross-modal-faithfulness]], [[jarvis]].
- [[jarvis]] — paper #185 in JARVIS cluster; JARVIS deployments using VLM explainers for any modality-conditioned reasoning task should audit against F_syn rather than unimodal perturbation metrics; abstract only; arXiv:2605.22168. D103 in [[agentic-evaluation]]. See [[vlm-cross-modal-faithfulness]], [[auctus-systems-and-ops]].
- [[agentic-evaluation]] — D103; introduces cross-modal synergy faithfulness as an evaluation axis for VLM explainability methods; prior eval axes do not cover post-hoc explainer quality under modality redundancy.
- [[eval-safety-gap]] — 49th instance; proxy = unimodal perturbation score; target = cross-modal synergy faithfulness (F_syn); evaluation collapse is the mechanism — not just proxy weakness, but active contradiction between visual and textual rankings.
- [[vlm-cross-modal-faithfulness]] — founding source for this concept.
