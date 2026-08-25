---
title: PhyWorldBench
type: entity
created: 2026-08-21
last_updated: 2026-08-21
sources: [2026-08-21-chronoagentic-a-code-based-multi-agent-world-simulator-for-p]
tags: [benchmark, world-models, physics-simulation]
status: stub
---

# PhyWorldBench

Benchmark for evaluating physical world model quality under a joint correctness criterion: semantic adherence AND physical correctness judged simultaneously. Founding source: ChronoAgentic (arXiv:2605.14398, paper #90 in JARVIS multi-agent cluster).

ChronoAgentic achieves 82.5% correctness on 80 selected demos; the strongest of ten text-to-video models achieves 52.5% under the same criterion on their officially released benchmark videos.

The joint criterion is the distinguishing feature: video-based world models may pass semantic checks (scene plausibly resembles the prompt) while failing physical checks (contacts drift, shapes distort, trajectories violate physics). PhyWorldBench requires both simultaneously.

# TODO: source needed
Full PhyWorldBench paper / description — the clipping covers it only as an evaluation surface for ChronoAgentic.

## Connections

- [[auctus-systems-and-ops]] — benchmark for paper #90 in the JARVIS multi-agent cluster
- [[jarvis]] — cluster context
- [[code-based-world-models]] — the approach ChronoAgentic uses to outperform video-based baselines on this benchmark
- [[agentic-evaluation]] — D34 in the evaluation hierarchy
