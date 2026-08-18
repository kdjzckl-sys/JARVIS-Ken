---
title: "Matched Outcomes, Divergent Gaze: How Foveated MLLMs Search Compared to Humans"
type: source
created: 2026-08-18
last_updated: 2026-08-18
sources: []
tags: [agentic-evaluation, mllm, visual-search, process-alignment, eye-tracking]
status: stub
raw: raw/web/2026-08-18-matched-outcomes-divergent-gaze-how-foveated-mllms-search-co.md
source_id: 2026-08-18-matched-outcomes-divergent-gaze-how-foveated-mllms-search-co
author: unknown
published: 2026-08-18
url: https://arxiv.org/abs/2608.16514
---

# Matched Outcomes, Divergent Gaze: How Foveated MLLMs Search Compared to Humans

arXiv:2608.16514v1 (cs.AI cross-list cs.CogSci), 2026-08-18. Compares three general-purpose MLLMs to human scanpaths on COCO-Search18 goal-directed visual search. Each model is driven fixation-by-fixation through an identical, human-matched foveated view. Evaluation across three dissociable axes: (1) target presence decision, (2) efficiency of reaching the target, (3) gaze process dynamics (scanpath).

Abstract only — full paper not in clipping. Paper #81 in the JARVIS multi-agent cluster.

## Key claims

- **load-bearing**: "The gap sits on a process axis that answer-alignment and saliency metrics do not measure. Because they miss it, such metrics cannot certify human-like vision." MLLMs match or exceed humans on outcome axes (target detection near ceiling; first-saccade reach better than humans) while diverging entirely on the process axis.
- All three MLLMs under the human-matched foveated condition share one signature: low-entropy, large-amplitude, self-consistent scanpaths that agree with themselves far more closely than two humans agree with each other. This is identified as consistent with a single-pass, non-serial architecture.
- Matched retinal input reproduces where humans look but not how the looking unfolds in time.
- "No degradation regime recovers human-like search at human-like success." The temporal process failure is not fixable by reducing acuity.
- "Zero-shot models suit outcome and spatial questions but not temporal, process-level ones."

## Quotes

> "The gap sits on a process axis that answer-alignment and saliency metrics do not measure. Because they miss it, such metrics cannot certify human-like vision." (abstract)

> "Matched retinal input reproduces where humans look but not how the looking unfolds in time, and no degradation regime recovers human-like search at human-like success." (abstract)

## Connections

- [[jarvis]] — D29 in [[agentic-evaluation]] applies to any JARVIS or Auctus evaluation asserting human-like perceptual behavior in multimodal systems
- [[auctus-systems-and-ops]] — outcome-alignment metrics are insufficient for certifying human-like visual behavior in multimodal Auctus client builds
- [[agentic-evaluation]] — founding source for D29: outcome-vs-process dissociation in MLLM visual search
- [[eval-safety-gap]] — concrete instantiation of the proxy-target divergence thesis: outcome and saliency metrics are the proxy; process-level temporal dynamics are the target; the gap is structural and cannot be closed by degradation regimes
- [[mllm-process-alignment]] — new concept; this paper is the founding source
- [[visual-search]] — new stub; the task class evaluated (COCO-Search18 goal-directed visual search)
- [[mllm-spatial-reasoning]] — adjacent failure mode: spatial planning deficits (LEGO-Puzzles, NeSy-Route); this paper adds a temporal/process-axis failure mode orthogonal to the spatial capability gap
