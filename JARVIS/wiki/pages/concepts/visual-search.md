---
title: Visual Search
type: concept
created: 2026-08-18
last_updated: 2026-08-18
sources: [2026-08-18-matched-outcomes-divergent-gaze-how-foveated-mllms-search-co]
tags: [visual-cognition, mllm, eye-tracking, evaluation]
status: stub
---

# Visual Search

Goal-directed visual search: the process by which a viewer moves the fovea (high-acuity central region) sequentially across a scene to locate a specific target. Human visual search is serial — the fovea must land on a candidate to confirm it, and those landings form a temporal scanpath.

COCO-Search18 is the benchmark used to study this at scale (18 target categories, human eye-movement ground truth).

In the wiki as the task class for arXiv:2608.16514 (paper #81), which compared three MLLMs to human scanpaths under foveated input conditions. Finding: MLLMs match human outcomes (target detection, first-saccade efficiency) but diverge on the process (low-entropy, self-consistent, large-amplitude scanpaths inconsistent with human serial search). See [[mllm-process-alignment]] for the concept.

## Connections

- [[mllm-process-alignment]] — founding concept established in this task domain
- [[agentic-evaluation]] — D29: outcome-vs-process dissociation in MLLM visual search
- [[mllm-spatial-reasoning]] — sibling capability domain: spatial planning in MLLMs
- [[jarvis]] — indirectly: evaluation design for multimodal JARVIS agents
- [[auctus-systems-and-ops]] — indirectly: evaluation design for multimodal Auctus client builds
