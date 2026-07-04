---
title: "BRIDGE: Predicting Human Task Completion Time From Model Performance"
type: source
created: 2026-07-03
last_updated: 2026-07-03
sources: []
raw: raw/web/2026-07-03-bridge-predicting-human-task-completion-time-from-model-perf.md
source_id: 2026-07-03-bridge-predicting-human-task-completion-time-from-model-perf
author: unknown (auto-clipped abstract only)
published: 2026
url: https://arxiv.org/abs/2602.07267
tags: [ai-evaluation, benchmarking, psychometrics, irt, capability-scaling, metr]
status: draft
---

# BRIDGE: Predicting Human Task Completion Time From Model Performance

arXiv:2602.07267v2, cs.AI. Abstract only — full paper not clipped. Auto-clipped from arXiv cs.AI feed.

## Summary

BRIDGE is a unified psychometric framework that anchors AI benchmark difficulty to human-interpretable units. The problem it solves: standard benchmarks report accuracy, but accuracy is not directly interpretable as a measure of how hard a task is for a human. Existing approaches that collect human task completion time annotations are expensive, noisy, and hard to scale.

BRIDGE uses a **two-parameter logistic Item Response Theory (2-PL IRT)** model to jointly estimate:
1. **Latent task difficulty** — derived from model response patterns across multiple benchmarks
2. **Model capability** — estimated simultaneously from the same response data

Key result: latent task difficulty varies **linearly with the logarithm of human task completion time**. This relationship allows human task completion time to be predicted for any new benchmark purely from model performance data, without any additional human annotation.

## Key claims

- **`**load-bearing**`** "Latent task difficulty varies linearly with the logarithm of human completion time" — this log-linear relationship is the anchor between the learned latent scale and human-interpretable effort.
- Human task completion time can be **inferred for new benchmarks from model performance alone** — no direct human annotation required for new benchmarks once the linear relationship is established.
- The authors **independently reproduce METR's exponential scaling result**: the 50% solvable task horizon doubles approximately every 6 months. This is a second-source replication of a widely-cited frontier-capability extrapolation.
- Abstract only — treat all quantitative claims as preliminary until full paper is reviewed.

## Relevance to JARVIS

JARVIS dispatches research agents (Mercedes, BMW, Ford) across tasks of varying complexity. The BRIDGE framework provides a way to map benchmark scores to estimated human effort — useful for calibrating which tasks are in the "6-month doubling" zone vs tasks that remain infeasible. The METR reproduction strengthens the empirical basis for the capability planning assumption underlying JARVIS's expansion roadmap.

## Relevance to Auctus

The METR 6-month doubling result (independently reproduced here) is context for framing AI capability timelines to clients. The IRT-anchored human-time scale is the kind of interpretable metric that makes capability projections legible to non-technical buyers.

## Connections

- [[jarvis]] — research agent dispatch; capability planning context; paper #30 in JARVIS multi-agent cluster
- [[auctus-systems-and-ops]] — capability timeline framing for client deliverables; interpretable capability metrics
- [[agentic-evaluation]] — adds human-time-anchored psychometric calibration as 8th evaluation dimension
- [[human-task-horizon]] — new concept; BRIDGE is the founding source
