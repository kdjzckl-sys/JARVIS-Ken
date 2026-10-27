---
title: "HealthAgentBench: A Unified Benchmark Suite of Realistic Agentic Healthcare Environments"
type: source
created: 2026-10-27
last_updated: 2026-10-27
raw: raw/web/2026-10-27-healthagentbench-a-unified-benchmark-suite-of-realistic-agen.md
source_id: 2026-10-27-healthagentbench-a-unified-benchmark-suite-of-realistic-agen
author: unknown
published: 2026
url: https://arxiv.org/abs/2606.31179
tags: [agentic-evaluation, healthcare, benchmarking, clinical-ai]
status: stub
---

# HealthAgentBench: A Unified Benchmark Suite of Realistic Agentic Healthcare Environments

arXiv:2606.31179v2 (cs.AI, Microsoft). Benchmark suite of 75 agentic healthcare tasks across 9 categories, each with its own unique clinical environment. Spans diagnosis, specimen assessment, research, and data management workflows across a broad range of modalities. Evaluates 6 frontier agents: three GPT models (via Codex) and three Claude models (via Claude Code), one scored attempt per task (450 evaluations total). Released at https://github.com/microsoft/HealthAgentBench. Abstract only.

## Key claims

- **load-bearing**: "Overall success ranges from 32.0% to 57.3%; Claude Code Opus-5.5 leads with a 57.3% success rate, followed by GPT-6-astra and Sonnet-5.5 at 50.7% each." — even the best frontier agent fails on >42% of realistic clinical workflow tasks.
- Performance varies substantially by category: specialized imaging modalities such as CT and MRI are especially difficult.
- "HealthAgentBench provides a challenging and realistic benchmark with substantial room for future progress."
- Each task replicates an end-to-end clinical workflow: an agent must explore raw healthcare data, operate within a complex environment, and execute multi-step solutions such as querying large clinical databases or interpreting gigapixel pathology images.
- All tasks scored using binary success criteria derived from reference labels, executable rules, or computational baselines.

## Connections

[[auctus-systems-and-ops]] — Auctus delivery surface #110: any Auctus healthcare pitch should cite HealthAgentBench as the empirical capability floor — even the best frontier agent (Claude Code Opus-5.5) fails on >42% of realistic clinical tasks; specialized imaging (CT, MRI) is hardest; the 9-category taxonomy provides granularity for scoping which workflows are tractable now vs. future-state.

[[jarvis]] — Paper #183 in JARVIS multi-agent cluster. D101 in [[agentic-evaluation]]. Healthcare-specific calibration anchor for clinical workflow automation expectations; complements ALE's economic-value framing (D100) with domain-specific task taxonomy.

[[healthagentbench]] — the benchmark entity itself.

[[agentic-evaluation]] — D101. First healthcare-domain multi-task agentic benchmark in the wiki. 9-category task taxonomy (diagnosis, specimen assessment, research, data management); binary success criteria; 450 evaluations across 6 frontier models; Claude Code Opus-5.5 57.3% ceiling; CT/MRI imaging as hardest subclass. Paper #183 in JARVIS cluster.

[[eval-safety-gap]] — 48th instance. Proxy: static or narrow existing healthcare AI benchmark scores. Target: end-to-end clinical workflow completion rate on raw patient data with multi-step agentic execution. Gap measured directly: best frontier model (Claude Code Opus-5.5) achieves only 57.3% on 75 realistic tasks.

[[healthcare-front-office]] — empirical benchmark evidence for healthcare AI capability limits; HealthAgentBench's 9-category taxonomy spans tasks directly relevant to the Auctus healthcare wedge (diagnosis, data management, research).
