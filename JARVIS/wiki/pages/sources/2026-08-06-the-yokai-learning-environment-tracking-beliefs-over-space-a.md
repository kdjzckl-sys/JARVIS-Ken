---
title: "The Yokai Learning Environment: Tracking Beliefs Over Space and Time"
type: source
created: 2026-08-06
last_updated: 2026-08-06
sources: []
raw: raw/web/2026-08-06-the-yokai-learning-environment-tracking-beliefs-over-space-a.md
source_id: 2026-08-06-the-yokai-learning-environment-tracking-beliefs-over-space-a
author: unknown
published: unknown
url: https://arxiv.org/abs/2508.12480
tags: [agentic-evaluation, zero-shot-coordination, benchmarking, cooperative-ai, multi-agent]
status: draft
---

# The Yokai Learning Environment: Tracking Beliefs Over Space and Time

arXiv:2508.12480v3 (cs.AI). Open-source multi-agent RL benchmark for zero-shot coordination (ZSC), introduced as a harder successor to the Hanabi Learning Environment (HLE). Where HLE beliefs are tied to fixed hand slots and all hints are truthful by rule, YLE requires agents to build common ground by tracking and updating beliefs over *moving* cards, reasoning under *ambiguous* hints, and deciding when to terminate the game based on inferred shared knowledge — capabilities that distinguish genuine zero-shot adaptability from benchmark-specific policy fitting.

## Key claims

- The HLE has become saturated: leading ZSC methods (High-Entropy IPPO, Other-Play, Off-Belief Learning) now achieve near-perfect inter-seed cross-play, making it unable to track further algorithmic progress.
- In YLE, these same methods exhibit persistent SP-XP gaps, degraded early-ending calibration, and weaker belief representations in cross-play — indicating failure to maintain consistent internal models with unseen partners.
- **load-bearing**: "Methods that perform best in the HLE do not perform best in the YLE, indicating that progress measured on a single benchmark may not generalise." Benchmark saturation (near-perfect performance on one benchmark) does not imply general capability — it signals the need for a harder benchmark.

Abstract only. Specific SP-XP gap sizes, calibration scores, and per-method breakdowns are not in the clipping.

## Connections

- [[jarvis]] — paper #64 in JARVIS multi-agent cluster; benchmark non-generalizability applies to multi-agent capability evaluation design for JARVIS subagent quality gates
- [[auctus-systems-and-ops]] — Auctus multi-agent client builds; any model selection decision citing single-benchmark ZSC scores is contamination-suspect by the same logic as [[benchmark-contamination]]
- [[agentic-evaluation]] — 20th dimension: ZSC benchmark generalizability failure; cooperative AI domain complement to the 19-dimension hierarchy
- [[benchmark-contamination]] — YLE is a cooperative-AI empirical instance of the same proxy-target divergence: optimizing for HLE decouples from genuine ZSC capability under strong optimization pressure
- [[eval-safety-gap]] — proxy-target divergence under optimization; HLE scores diverge from the target (general zero-shot coordination) as methods are tuned against it
- [[yokai-learning-environment]] — the new benchmark introduced in this paper; entity stub
- [[hanabi-learning-environment]] — the saturated predecessor benchmark; entity stub
