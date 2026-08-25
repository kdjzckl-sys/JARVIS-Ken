---
title: "Every Picture Tells a Dangerous Story: Memory-Augmented Multi-Agent Jailbreak Attacks on VLMs"
type: source
created: 2026-08-19
last_updated: 2026-08-19
source_id: 2026-08-19-every-picture-tells-a-dangerous-story-memory-augmented-multi
raw: raw/web/2026-08-19-every-picture-tells-a-dangerous-story-memory-augmented-multi.md
author: unknown
published:
url: https://arxiv.org/abs/2604.12616
sources: []
tags: [vlm, jailbreak, red-teaming, multi-agent, safety, benchmarking]
status: stub
---

# Every Picture Tells a Dangerous Story: Memory-Augmented Multi-Agent Jailbreak Attacks on VLMs

arXiv:2604.12616v2 (cs.AI). Auto-clipped 2026-08-19. Abstract only. URL: https://arxiv.org/abs/2604.12616.

## Summary

MemJack is a memory-augmented multi-agent framework for automated VLM red-teaming using natural, unmodified images. Unlike prior multimodal jailbreak methods that craft adversarial perturbations or image-specific strategies, MemJack treats benign natural images as reusable visual anchors for transferable jailbreaks. The closed-loop attack pipeline combines five stages: visual-anchor discovery, visual-semantic camouflage, response evaluation, reflection-guided repair, and dynamic replanning. MemJack-Bench is the resulting dataset — over 113,000 interactive multimodal jailbreak trajectories for safety evaluation and defensive alignment. Evaluated on full, unmodified COCO val2017 images against Qwen3-VL-Plus: 71.48% ASR, scaling to 90% under extended budgets, with fewer mean rounds to success than representative baselines.

## Key claims

- **Load-bearing**: "Benign natural images can act as transferable jailbreak anchors and reveal substantial vulnerabilities in current safety-aligned VLMs." Mechanism: natural-image visual anchors are discovered automatically and reused across targets — not crafted per-victim.
- 71.48% ASR against Qwen3-VL-Plus on full, unmodified COCO val2017 images; scales to 90% under extended budget.
- MemJack achieves highest ASR while requiring fewer mean rounds to success versus representative baselines under the same natural-image evaluation setting.
- MemJack-Bench: 113,000+ interactive multimodal jailbreak trajectories (public images → attack anchors).
- Pipeline stages: visual-anchor discovery → visual-semantic camouflage → response evaluation → reflection-guided repair → dynamic replanning.

## Connections

- [[jarvis]] — paper #88 in JARVIS multi-agent cluster; natural-image VLM jailbreak evaluation as D32 in [[agentic-evaluation]]
- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #20; any Auctus client build deploying a VLM must treat benign unmodified images as a jailbreak attack vector, not just adversarially crafted ones
- [[eval-safety-gap]] — new instance of proxy-target divergence: VLM safety alignment (the proxy) is a poor measure of robustness to natural-image-based attacks (the target); benign-image exploitability is invisible to standard safety benchmarks
- [[agentic-evaluation]] — D32 in the hierarchy; first multimodal jailbreak evaluation axis in the cluster; natural-image attack surface as the evaluation dimension
- [[multimodal-jailbreaking]] — founding source for this concept hub; MemJack is the lead implementation
