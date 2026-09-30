---
title: Multimodal Jailbreaking
type: concept
created: 2026-08-19
last_updated: 2026-09-29
sources: [2026-08-19-every-picture-tells-a-dangerous-story-memory-augmented-multi, 2026-09-29-the-plot-twist-jailbreaking-unified-multimodal-models-with-a]
tags: [vlm, jailbreak, red-teaming, safety, multimodal, adversarial, umm, narrative]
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

## NarrativeAttack (arXiv:2509.26473v2)

Second substantive source. Targets Unified Multimodal Understanding and Generation Models (UMMs) — models that both understand and generate images. The attack is self-contained: the UMM's own generator produces the setup and resolution images; no external adversarial perturbations are needed.

- Three-act narrative structure: setup (benign generated image) → concealed climax (malicious intent hidden as a gap) → resolution (another generated image) → "guessing game" that compels the model to select the malicious query from among benign candidates
- 88.25% ASR on Gemini-2.5-Flash
- Dynamic difficulty mechanism improves attack stability
- Key structural gap: "existing jailbreak evaluations mostly study text rewriting or isolated visual prompts" — cross-turn narrative grounding is an unprobed attack surface

**Distinct from MemJack**: MemJack attacks VLMs with static natural images. NarrativeAttack attacks UMMs using the model's own cross-turn generative loop. Different model class, different mechanism, orthogonal evaluation gap. See [[cross-turn-visual-grounding]].

D69 in [[agentic-evaluation]]. 28th instance of [[eval-safety-gap]] (proxy: single-turn/isolated-visual alignment scores; target: cross-turn narrative grounding robustness). Auctus delivery surface #74. Paper #148 in JARVIS multi-agent cluster. (2026-09-29-the-plot-twist-jailbreaking-unified-multimodal-models-with-a)

## Connections

- [[jarvis]] — D32 (MemJack, paper #88) and D69 (NarrativeAttack, paper #148) in JARVIS multi-agent cluster
- [[auctus-systems-and-ops]] — Auctus delivery surface #20 (MemJack: VLM natural-image attack surface) and #74 (NarrativeAttack: UMM cross-turn attack surface)
- [[eval-safety-gap]] — two instances of proxy-target divergence: VLM safety alignment ≠ robustness to natural-image jailbreaks (D32); isolated-visual alignment ≠ cross-turn narrative grounding robustness (D69/28th)
- [[agentic-evaluation]] — D32 (natural-image VLM jailbreak axis) and D69 (cross-turn narrative attack axis)
- [[cross-turn-visual-grounding]] — concept founded by NarrativeAttack; specific UMM attack surface orthogonal to MemJack
- [[2026-08-19-every-picture-tells-a-dangerous-story-memory-augmented-multi]] — founding source (MemJack)
- [[2026-09-29-the-plot-twist-jailbreaking-unified-multimodal-models-with-a]] — second source (NarrativeAttack)
