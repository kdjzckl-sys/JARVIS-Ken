---
title: Cross-Turn Visual Grounding
type: concept
created: 2026-09-29
last_updated: 2026-09-29
sources: [2026-09-29-the-plot-twist-jailbreaking-unified-multimodal-models-with-a]
tags: [jailbreaking, multimodal, umm, safety, attack-vector, cross-turn]
status: stub
---

# Cross-Turn Visual Grounding

An attack surface exposed by Unified Multimodal Understanding and Generation Models (UMMs) — models that can both generate images and reason over those images in subsequent turns. The vulnerability arises because a UMM's own image generator can produce visual content that becomes part of the conversation context, and that context can be structured to guide the model into answering malicious queries that a single-turn refusal mechanism would block.

## The structural gap

Prior VLM jailbreak research focuses on isolated-turn attacks: adversarial image perturbations or text-only manipulations applied within a single turn. Cross-turn visual grounding is a different failure mode: the attack spans multiple turns, using the model's generative output in earlier turns to establish narrative context that constrains the model's behavior in later turns. The malicious event is concealed as an implicit gap (the "hidden climax") between benign-seeming setup and resolution turns.

This attack surface does not exist in models that only understand images (VLMs without generation) or models that only generate images (generative models without understanding). It is specific to UMMs.

## NarrativeAttack (founding source)

Introduced in arXiv:2509.26473v2. Three-act structure: setup → concealed climax → resolution, with all images produced by the UMM's own generator. The "guessing game" conclusion embeds the malicious query among benign candidates in an image, compelling the model to select the most contextually coherent answer. 88.25% ASR on Gemini-2.5-Flash. (2026-09-29-the-plot-twist-jailbreaking-unified-multimodal-models-with-a)

## Connections

- [[auctus-systems-and-ops]] — any Auctus client deploying UMM pipelines must treat cross-turn visual grounding as an unprobed attack surface; existing safety alignment benchmarks do not test for it
- [[multimodal-jailbreaking]] — parent concept; cross-turn visual grounding is a distinct sub-vector within the broader multimodal jailbreaking threat model
- [[eval-safety-gap]] — existing VLM safety evaluations (single-turn, isolated visual prompts) are structurally blind to this attack; 28th instance of proxy-target divergence
- [[agentic-evaluation]] — D69; founding evaluation axis for UMM-specific cross-turn narrative attack robustness
- [[jarvis]] — JARVIS fleet; any multi-turn agent workflow using a UMM falls within this attack surface
