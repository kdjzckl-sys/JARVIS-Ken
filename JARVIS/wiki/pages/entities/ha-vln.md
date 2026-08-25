---
title: HA-VLN (Human-Aware Vision-and-Language Navigation Benchmark)
type: entity
created: 2026-08-19
last_updated: 2026-08-19
sources: [2026-08-19-ha-vln-2-0-an-open-benchmark-and-leaderboard-for-human-aware]
tags: [benchmark, vln, robot-navigation, social-awareness, dataset]
status: stub
---

# HA-VLN

Open benchmark and leaderboard for human-aware Vision-and-Language Navigation (VLN) in both discrete and continuous environments with dynamic multi-human interactions. Version 2.0 published arXiv:2503.14229v5 (2025-03).

## What it is

HA-VLN 2.0 is a VLN benchmark that adds social-awareness constraints to standard goal-reaching evaluation. The core addition: agents are scored on both goal accuracy AND personal-space adherence. The HAPS 2.0 dataset includes 16,844 socially grounded instructions with multi-human interactions, outdoor contexts, and finer language-motion alignment.

Key components:
- Standardized task and metrics capturing goal accuracy + personal-space adherence simultaneously
- HAPS 2.0 dataset and simulators (multi-human, outdoor, fine language-motion alignment)
- Real-world robot experiments validating sim-to-real transfer
- Open leaderboard for transparent comparison

## Why it matters

Leading VLN agents show sharp performance drops under human dynamics and partial observability — a failure mode invisible in static single-agent benchmarks. Explicit social modeling in navigation (respecting personal space, handling partial observability from crowds) improves robustness and reduces collisions. This is the first benchmark in the JARVIS wiki to validate agent evaluation via real robot deployment.

## Sources

- [[2026-08-19-ha-vln-2-0-an-open-benchmark-and-leaderboard-for-human-aware]] — founding source; arXiv:2503.14229v5

## Connections

- [[vision-language-navigation]] — the research domain HA-VLN operates in
- [[agentic-evaluation]] — D33; HA-VLN is the founding source for the human-aware navigation evaluation axis
- [[mllm-spatial-reasoning]] — spatial navigation capability ceiling under human dynamics
- [[jarvis]] — paper #89 in JARVIS multi-agent cluster
- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #21
