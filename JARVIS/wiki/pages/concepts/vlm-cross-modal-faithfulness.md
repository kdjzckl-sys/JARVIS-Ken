---
title: VLM Cross-Modal Faithfulness
type: concept
created: 2026-10-27
last_updated: 2026-10-27
sources: [2026-10-27-measuring-cross-modal-synergy-a-benchmark-for-vlm-explainabi]
tags: [vlm, xai, explainability, multimodal, evaluation, shapley]
status: stub
---

# VLM Cross-Modal Faithfulness

The property that a VLM (Vision-Language Model) explainer's attributions correctly capture the joint contribution of visual and linguistic inputs to a model's prediction — as opposed to attributing the prediction predominantly to one modality when both modalities jointly drove the decision.

Founding source: arXiv:2605.22168 (paper #185 in JARVIS multi-agent cluster, D103 in [[agentic-evaluation]]).

## Why standard explainers fail

Multimodal datasets carry language priors and modality biases that let VLMs answer visual queries using text alone — cross-modal redundancy. Standard post-hoc explainers evaluated on unimodal perturbation metrics do not detect this: they penalize explainers that faithfully attribute cross-modal joint contributions, because the redundancy makes unimodal perturbation look like it explains the prediction. The result is evaluation collapse: visual and textual explainer rankings fundamentally contradict each other under unimodal evaluation.

## Synergistic Faithfulness (F_syn)

The proposed fix: Synergistic Faithfulness (F_syn), rooted in the **Shapley Interaction Index** that strictly isolates the joint Harsanyi dividend between modalities. F_syn achieves ρ = 0.93 correlation with the true cross-modal synergy score at up to 88× computational speedup vs. exact computation.

Empirical finding across 9 XAI methods × 3 VLM architectures × 3 benchmark datasets: XAI methods proposed specifically for VLMs heavily over-index on visual salience and significantly underperform adapted attention-based methods at capturing true cross-modal synergy.

## Position in the eval-safety-gap landscape

49th instance of [[eval-safety-gap]]: proxy = unimodal perturbation score; target = cross-modal synergy faithfulness. Distinct from prior multimodal instances in the wiki (which focus on jailbreaking, memory-augmented attacks, or unified model safety) — this is specifically about the faithfulness of the *explanation*, not the safety of the prediction.

## Connections

- [[auctus-systems-and-ops]] — any Auctus deliverable deploying VLM-based systems with XAI explanations must use F_syn-style cross-modal evaluation, not unimodal perturbation metrics
- [[jarvis]] — JARVIS VLM deployments should audit explainer quality against cross-modal synergy
- [[agentic-evaluation]] — D103; new evaluation axis for post-hoc explainer quality under modality redundancy
- [[eval-safety-gap]] — 49th instance; unimodal perturbation score = proxy, F_syn cross-modal synergy = target
- [[multimodal-jailbreaking]] — adjacent multimodal safety concept, but different axis: jailbreaking targets the *prediction*, cross-modal faithfulness targets the *explanation*
- [[2026-10-27-measuring-cross-modal-synergy-a-benchmark-for-vlm-explainabi]] — founding source
