---
title: "HA-VLN 2.0: An Open Benchmark and Leaderboard for Human-Aware Navigation in Discrete and Continuous Environments with Dynamic Multi-Human Interactions"
type: source
created: 2026-08-19
last_updated: 2026-08-19
sources: []
raw: raw/web/2026-08-19-ha-vln-2-0-an-open-benchmark-and-leaderboard-for-human-aware.md
source_id: 2026-08-19-ha-vln-2-0-an-open-benchmark-and-leaderboard-for-human-aware
author: unknown
published: 2025-03
url: https://arxiv.org/abs/2503.14229
tags: [vln, robot-navigation, benchmarking, social-awareness, human-aware]
status: stub
---

# HA-VLN 2.0

arXiv:2503.14229v5 (cs.AI). Abstract only. URL: https://arxiv.org/abs/2503.14229

## Summary

HA-VLN 2.0 is a unified benchmark for Vision-and-Language Navigation (VLN) that introduces explicit social-awareness constraints. Prior VLN benchmarks studied navigation in either discrete or continuous spaces but paid little attention to dynamic, crowded environments. HA-VLN 2.0 addresses this gap with standardized metrics that capture both goal accuracy and personal-space adherence, a new dataset (HAPS 2.0) modeling multi-human interactions and outdoor contexts, and real-world robot validation confirming sim-to-real transfer. Results on 16,844 socially grounded instructions demonstrate sharp performance drops in leading agents under human dynamics and partial observability — and show that explicit social modeling improves navigation robustness and reduces collisions.

## Key claims

- **load-bearing**: "Benchmarks on 16,844 socially grounded instructions, revealing sharp performance drops of leading agents under human dynamics and partial observability." Leading VLN agents are not robust to human presence — the benchmark reveals a gap not visible in static or single-human settings.
- Explicit social modeling (personal-space adherence metrics, multi-human simulation) improves navigation robustness and reduces collisions.
- Sim-to-real transfer validated via real-world robot experiments — the benchmark findings generalize beyond simulation.
- Open leaderboard enables transparent comparison across systems.
- HAPS 2.0 dataset introduces finer language-motion alignment and outdoor contexts alongside indoor multi-human scenarios.

## Quotes worth preserving

> "Results show that explicit social modeling improves navigation robustness and reduces collisions, underscoring necessity of human-centric approaches."

> "sharp performance drops of leading agents under human dynamics and partial observability"

## Connections

- [[jarvis]] — paper #89 in the JARVIS multi-agent cluster; D33 in [[agentic-evaluation]] (human-aware navigation evaluation axis)
- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #21 (human-dynamics evaluation requirement: agents deployed in environments with human presence must be tested under dynamic, partially-observable human conditions)
- [[ha-vln]] — the benchmark entity this paper introduces
- [[vision-language-navigation]] — the research domain this paper operates in
- [[agentic-evaluation]] — D33; social-navigation performance drops under human dynamics and partial observability as a new evaluation axis
- [[mllm-spatial-reasoning]] — third source; VLN agents exhibit the same sharp capability degradation under real-world complexity (human dynamics) that LEGO-Puzzles and NeSy-Route document under multi-step planning
