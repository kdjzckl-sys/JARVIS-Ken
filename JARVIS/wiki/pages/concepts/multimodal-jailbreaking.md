---
title: Multimodal Jailbreaking
type: concept
created: 2026-08-19
last_updated: 2026-08-19
sources: [2026-08-19-every-picture-tells-a-dangerous-story-memory-augmented-multi]
tags: [vlm, jailbreak, red-teaming, safety, multimodal, adversarial]
status: stub
---

# Multimodal Jailbreaking

Jailbreak attacks against Vision-Language Models (VLMs) that exploit the visual modality to bypass safety alignment. Distinct from text-only jailbreaking in that the attack surface includes image content — either adversarially crafted perturbations or, crucially, benign natural images used as reusable anchors.

## MemJack (arXiv:2604.12616v2)

Founding source for this hub. Memory-augmented multi-agent framework for automated VLM red-teaming using unmodified natural images as transferable jailbreak anchors. Key findings:

- 71.48% ASR against Qwen3-VL-Plus on full, unmodified COCO val2017 images; scales to 90% under extended budget
- Fewer mean rounds to success than representative baselines under the same natural-image evaluation setting
- MemJack-Bench: 113,000+ interactive multimodal jailbreak trajectories
- Pipeline: visual-anchor discovery → visual-semantic camouflage → response evaluation → reflection-guided repair → dynamic replanning

**Load-bearing**: Benign natural images — not adversarial perturbations — can act as transferable jailbreak anchors. Current VLM safety alignment does not defend against this attack vector.

## Design implication

This finding is D32 in [[agentic-evaluation]]: the evaluation gap is that VLM safety benchmarks test alignment under normal conditions but do not probe natural-image-based anchor exploitation. The attack vector is a new evaluation dimension orthogonal to all prior 31 dimensions.

It also instantiates [[eval-safety-gap]] proxy-target divergence: VLM safety alignment scores (the proxy) systematically fail to predict robustness to natural-image-based jailbreaks (the target). Benign-image exploitability is invisible to standard safety evaluation.

## Connections

- [[jarvis]] — D32 in [[agentic-evaluation]]; paper #88 in JARVIS multi-agent cluster
- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #20 (VLM natural-image attack surface)
- [[eval-safety-gap]] — instance of proxy-target divergence: VLM safety alignment ≠ robustness to natural-image jailbreaks
- [[agentic-evaluation]] — D32 (natural-image VLM jailbreak evaluation axis)
- [[2026-08-19-every-picture-tells-a-dangerous-story-memory-augmented-multi]] — founding source
