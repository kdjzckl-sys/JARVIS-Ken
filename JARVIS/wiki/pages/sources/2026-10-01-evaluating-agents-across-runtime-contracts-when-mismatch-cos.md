---
title: "Evaluating Agents Across Runtime Contracts: When Mismatch Costs Efficiency or Quality"
type: source
created: 2026-10-01
last_updated: 2026-10-01
raw: raw/web/2026-10-01-evaluating-agents-across-runtime-contracts-when-mismatch-cos.md
source_id: 2026-10-01-evaluating-agents-across-runtime-contracts-when-mismatch-cos
author: unknown
published: 2026-03
url: https://arxiv.org/abs/2603.01209
sources: []
tags: [agentic-evaluation, runtime-contracts, codeact, fine-tuning, evaluation]
status: stub
---

# Evaluating Agents Across Runtime Contracts: When Mismatch Costs Efficiency or Quality

arXiv:2603.01209v3 (cs.AI). Abstract only.

## Summary

Empirical study of **runtime transfer** in CodeAct language-model agents — whether agents fine-tuned under one runtime contract (persistent state vs. stateless) remain effective when deployed under the other. CodeAct agents write Python that calls tools and use execution feedback to choose actions. Persistent runtimes preserve Python variables between actions; stateless runtimes clear them without resetting task progress. Study: three tasks requiring a working record built from tool feedback; separate Qwen3-8B agents fine-tuned per task and runtime on instance-paired persistent and stateless traces; all four training-deployment combinations evaluated with varying per-turn tool-call caps (how many tool calls one Python action may execute).

Primary task: agents inspect hidden item attributes and select a high-value subset under a weight limit.

## Key claims

- **load-bearing**: "Evaluations of trace-fine-tuned agents should specify episode limits, test runtime transfer across caps, and report cost alongside quality; otherwise, the same mismatch may appear as redundant computation or near-total quality loss."
- At **80 calls/turn**: persistent-trained agent deployed statelessly = **0.61** optimal vs. **0.77** matched; uses **4.4× as many tokens** rebuilding its record.
- At **25 calls/turn**: mismatch quality = **0.07** vs. **0.66** matched — near-total quality collapse under tight cap.
- Mechanism: cap interrupts inspection → stateless reset erases partial record → rebuilding consumes calls needed for progress.
- Gap widens with cap tightening; replicates across training seeds, a second rollout, and two additional base models.
- Fixed-runtime evaluations can conceal the training-deployment contract mismatch entirely.

## Connections

- [[auctus-systems-and-ops]] — D72 in [[agentic-evaluation]]; 31st instance of [[eval-safety-gap]] (fixed-runtime evaluation score = proxy; runtime-transfer quality + cost = target). Auctus delivery surface #76: any Auctus multi-agent build deploying fine-tuned agents must document the runtime contract (persistent vs. stateless) used during training; evaluation must be run under the deployment contract; cost must be reported alongside quality. Paper #150 in JARVIS multi-agent cluster.
- [[jarvis]] — JARVIS headless agents (`claude -p`) are stateless per-invocation; any agent fine-tuned on persistent-context traces would face this exact mismatch on the JARVIS fleet. Runtime contract must match training trace contract.
- [[agentic-evaluation]] — D72; new runtime-transfer axis: fine-tuned agent evaluation must specify episode limits, test cross-contract deployment, and report cost alongside quality.
- [[eval-safety-gap]] — 31st instance: fixed-runtime evaluation score (proxy) vs. runtime-transfer quality + cost (target); the same mismatch can appear as redundant computation at loose caps and near-total quality loss at tight caps.
- [[runtime-contract-transfer]] — founding source; names the failure mode and quantifies its cost across the cap spectrum.
