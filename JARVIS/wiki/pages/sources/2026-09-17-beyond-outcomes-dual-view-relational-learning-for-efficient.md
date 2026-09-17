---
title: "Beyond Outcomes: Dual-View Relational Learning for Efficient Agent Benchmarking"
type: source
created: 2026-09-17
last_updated: 2026-09-17
sources: []
raw: raw/web/2026-09-17-beyond-outcomes-dual-view-relational-learning-for-efficient.md
source_id: 2026-09-17-beyond-outcomes-dual-view-relational-learning-for-efficient
author: unknown
published: 2026-09-17
url: https://arxiv.org/abs/2609.18909
tags: [ai-evaluation, benchmarking, agent-evaluation, benchmark-compression, process-signals]
status: stub
---

# Beyond Outcomes: Dual-View Relational Learning for Efficient Agent Benchmarking

arXiv:2609.18909v1 (cs.AI). Auto-clipped 2026-09-17. Abstract only.

## Summary

Agent benchmarks are substantially more costly to evaluate than conventional LLM benchmarks — each evaluation requires running a full agent trajectory, not a single forward pass. Benchmark compression (selecting a minimal representative task subset that predicts full-benchmark scores) is the natural solution. Existing methods model redundancy only in task–model **final-score distributions** (outcome view), ignoring process information embedded in agent trajectories.

DualViewEval identifies six complementary process signals from large-scale trajectory analysis that are systematically associated with final agent performance, then jointly exploits outcome and process relations to learn an exact-size miniset and predict full-benchmark scores. The dual-view approach achieves best results across five agent benchmarks and five baselines.

## Key claims

- **load-bearing**: Existing benchmark compression methods that rely solely on outcome (final-score) distributions are structurally incomplete — they miss six process-level signals from agent trajectories that systematically predict final performance. Outcome-only compression is a worse proxy than outcome+process compression.
- With only 20 tasks, DualViewEval achieves **24×–40× compression** on APEX-Agents and BFCL, reducing MAE by **14.5%–28.2%** over the strongest competitor.
- Kendall's τ improves by up to **7.2%** relative to EssenceBench on SWE-bench Verified.
- The six process signals are identified from large-scale trajectory analysis but are not named in the abstract.
- The selected minisets reveal **capability differences** among different agents, providing compact diagnostic feedback for efficient agentic model development.

## Quotes worth preserving

> "Agent benchmarks are substantially more costly to evaluate than conventional LLM benchmarks. Benchmark compression is therefore a natural solution, yet existing methods primarily model redundancy in task--model final-score distributions, which is important in agentic evaluation."

> "We analyze large-scale trajectories and identify six complementary process signals that are systematically associated with final agent performance."

## Connections

- [[auctus-systems-and-ops]] — D65 in [[agentic-evaluation]]; Auctus delivery surface #67: any Auctus client build that runs agent evaluation at scale benefits from benchmark compression; DualViewEval's compression ratio (24×–40×) directly translates to evaluation cost reduction; outcome-only compression (the current default) is structurally underspecified — process signals must be incorporated for reliable miniset construction
- [[jarvis]] — JARVIS dispatch quality evaluation and fleet benchmarking are subject to this finding; when running agent capability sweeps across the fleet, process-signal-aware compression is the right design target
- [[agentic-evaluation]] — D65; benchmark compression as a new evaluation-methodology axis; first entry that addresses the cost problem of agentic evaluation rather than a capability gap
- [[eval-safety-gap]] — 24th instance of proxy-target divergence; outcome-only final scores (proxy) vs. outcome+process combined view (target); the gap is empirical: DualViewEval consistently dominates outcome-only methods on MAE and Kendall's τ
- [[swe-bench]] — one of the five benchmarks evaluated; Kendall's τ improvement measured on SWE-bench Verified specifically
