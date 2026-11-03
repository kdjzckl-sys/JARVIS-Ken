---
title: "Fine-Tuning VLM for Enhancing AI's Spatial Intelligence: Understanding 3D and 2D Rotations"
type: source
created: 2026-11-03
last_updated: 2026-11-03
source_id: 2026-11-03-fine-tuning-vlm-for-enhancing-ais-spatial-intelligence-under
raw: raw/web/2026-11-03-fine-tuning-vlm-for-enhancing-ais-spatial-intelligence-under.md
author: unknown
published: 2026-10 (v3 replace; arXiv:2610.04206)
url: https://arxiv.org/abs/2610.04206
sources: []
tags: [vlm, spatial-reasoning, fine-tuning, moe, gemma, rotation-detection]
status: stub
---

# Fine-Tuning VLM for Enhancing AI's Spatial Intelligence

arXiv:2610.04206v3. Auto-clipped 2026-11-03. Abstract only.

## Summary

Vision-Language Models (VLMs) face documented limitations in spatial reasoning (see [[mllm-spatial-reasoning]] for the failure-mode baseline). This paper reports a fine-tuning study using multiple object-rotation datasets on Google DeepMind's Gemma-4 model family, comparing a mixture-of-experts (MoE) variant against a generalist Gemma-4 model. Both 2D and 3D rotation detection are tested.

## Key claims

- **load-bearing**: Fine-tuned Gemma-4 MoE models "significantly outperformed" fine-tuned Gemma-4 generalist models at predicting rotations defined by both axes and angles.
- Fine-tuning improved 2D angle estimation "without requiring an explicit coordinate system."
- Objects with prominent linear features improved angle-detection accuracy. Identifiable objects did not.
- Improvements demonstrated in both 2D and 3D rotation detection.

Note: "significantly outperformed" is the paper's own language (abstract only). Effect sizes not available from abstract.

## Context

Existing [[mllm-spatial-reasoning]] sources document failure modes (≥20% human gap on elementary tasks; 0% accuracy at multi-step planning). This paper adds a complementary angle: fine-tuning on task-specific rotation datasets can recover some of that gap for rotation-specific sub-tasks. The MoE architecture advantage over generalist fine-tuning is the novel finding — it is not simply "fine-tuning works" but "MoE fine-tuning is the right substrate."

The domains cited as motivating spatial intelligence improvement: STEM, Medicine, Architecture, Construction — all active Auctus delivery verticals.

## Connections

- [[google-deepmind]] — organization that built the Gemma-4 MoE and generalist models evaluated here
- [[mllm-spatial-reasoning]] — this paper adds a remediation path (MoE fine-tuning) to the existing failure-mode record
- [[jarvis]] — VLM spatial capability improvements are relevant to any JARVIS agent dispatched on spatial tasks
- [[agentic-evaluation]] — rotation detection as a specific sub-domain of the broader MLLM spatial evaluation cluster
