---
title: "CogniFold: Always-On Proactive Memory via Cognitive Folding"
type: source
created: 2026-08-06
last_updated: 2026-08-06
sources: []
tags: [llm, memory, agentic-memory, neuroscience, cls, proactive-memory]
status: stub
raw: raw/web/2026-08-06-cognifold-always-on-proactive-memory-via-cognitive-folding.md
source_id: 2026-08-06-cognifold-always-on-proactive-memory-via-cognitive-folding
author: unknown
published: unknown
url: https://arxiv.org/abs/2605.13438
---

# CogniFold: Always-On Proactive Memory via Cognitive Folding

arXiv:2605.13438v4 (cs.AI). Abstract only — full paper not clipped.

## Summary

CogniFold proposes a brain-inspired "always-on" agent memory system intended to move beyond reactive retrieval toward genuinely autonomous agents. Rather than waiting to be queried, CogniFold continuously folds incoming event streams into self-emerging cognitive structures via graph-topology self-organization.

The core architecture: cognitive structures proactively assemble under the event stream, merge when semantically similar, decay when stale, relink through associative recall, and surface intents when concept-cluster density crosses a threshold.

## Key claims

- **load-bearing**: CogniFold extends Complementary Learning Systems (CLS) theory from two layers (hippocampus + neocortex) to three by adding a **prefrontal intent layer**, emulating the prefrontal cortex as the locus of intentional control and decision-making. This is the only paper in the wiki claiming to implement all three CLS layers.
- Evaluated on CogEval-Bench (structural formation benchmark) — paper claims CogniFold "uniquely produces memory structures that match cognitive expectations and concept emergence."
- Also evaluated across eight downstream benchmarks: two probing long-term conversational memory (LoCoMo, LongMemEval) and six spanning other cognitive domains. Paper claims robust simultaneous performance on conventional memory tasks.
- Code available: https://github.com/OpenNorve/CogniFold

## Caveats

Abstract only. Full implementation details, ablation results, and benchmark numbers are not in the clip. The claim of "uniquely" matching cognitive expectations is strong and requires full-paper verification. CogniFold is the first proactive/emergent memory architecture in the wiki — the contrast with prior reactive retrieval axes is real, but whether the three-layer CLS extension works as claimed cannot be adjudicated from the abstract.

## Connections

- [[jarvis]] — entity; CogniFold's proactive memory model is the design direction beyond JARVIS's current hippocampal-only retrieval (ripgrep + fastembed + RRF on verbatim pages)
- [[auctus-systems-and-ops]] — entity; Auctus client builds with persistent agent memory inherit the CLS lookup ceiling; CogniFold is the first candidate for crossing it (pending full-paper verification)
- [[conversational-memory]] — concept hub; CogniFold adds the 11th architecture axis — the first proactive/emergent memory model, contrasting with the prior ten axes which are all reactive retrieval optimizations
- [[complementary-learning-systems]] — concept hub; CogniFold is the implementation attempting to close the two-layer gap identified in arXiv:2604.27707 by adding the prefrontal intent layer
