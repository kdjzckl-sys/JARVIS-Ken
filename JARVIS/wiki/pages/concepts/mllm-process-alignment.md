---
title: MLLM Process Alignment
type: concept
created: 2026-08-18
last_updated: 2026-08-18
sources: [2026-08-18-matched-outcomes-divergent-gaze-how-foveated-mllms-search-co]
tags: [mllm, evaluation, visual-search, process-alignment]
status: stub
---

# MLLM Process Alignment

The finding that outcome alignment and saliency metrics are insufficient to certify human-like behavior in multimodal large language models because they do not measure the process axis — how the model's behavior unfolds temporally and serially, not just where it ends up.

Founding source: arXiv:2608.16514 (paper #81 in JARVIS multi-agent cluster). Established in goal-directed visual search (COCO-Search18): MLLMs match or exceed humans on target detection and first-saccade reach but produce low-entropy, self-consistent, large-amplitude scanpaths that agree with themselves far more than two humans agree with each other — consistent with single-pass non-serial architecture.

Key implication: "The gap sits on a process axis that answer-alignment and saliency metrics do not measure. Because they miss it, such metrics cannot certify human-like vision." No degradation regime recovers human-like temporal dynamics at human-like success rates.

**Design boundary**: zero-shot MLLMs are appropriate for outcome questions ("was the target present?") and spatial questions ("where to look?") but not for temporal or process-level questions ("how does search unfold over time?").

This is an instance of the [[eval-safety-gap]] proxy-target divergence thesis applied to perceptual cognition: the widely-used outcome/saliency proxies structurally cannot measure the target property (process-level temporal alignment).

## Connections

- [[agentic-evaluation]] — D29: outcome-vs-process dissociation in MLLM visual search
- [[eval-safety-gap]] — meta-framework: proxy-target divergence; outcome metrics miss temporal process axis
- [[visual-search]] — task domain in which the concept was established
- [[mllm-spatial-reasoning]] — adjacent: spatial capability deficits; this concept adds the temporal/process failure mode as an orthogonal axis
- [[jarvis]] — applies to any JARVIS evaluation asserting human-like perceptual behavior in multimodal agents
- [[auctus-systems-and-ops]] — evaluation design constraint for multimodal Auctus deliverables
