---
title: Yokai Learning Environment (YLE)
type: entity
created: 2026-08-06
last_updated: 2026-08-06
sources: [2026-08-06-the-yokai-learning-environment-tracking-beliefs-over-space-a]
tags: [benchmark, cooperative-ai, zero-shot-coordination, multi-agent]
status: stub
---

# Yokai Learning Environment (YLE)

Open-source multi-agent RL benchmark for zero-shot coordination (ZSC), introduced in arXiv:2508.12480 as a harder successor to the [[hanabi-learning-environment]]. YLE requires agents to track and update beliefs over moving cards (not fixed hand slots), reason under ambiguous hints (not truthful-by-rule hints), and decide when to terminate the game based on inferred shared knowledge. These features test genuine belief tracking and cross-agent model alignment — capabilities absent in the HLE's simpler epistemic structure.

Load-bearing finding: methods that achieve near-perfect inter-seed cross-play in HLE show persistent SP-XP gaps and degraded belief representations in YLE, establishing that benchmark-specific progress does not generalize. See [[benchmark-contamination]] for the proxy-target divergence framing.

# TODO: source needed
Full paper (arXiv:2508.12480 full text) when available — quantitative SP-XP gaps, calibration metrics, and per-method breakdowns are not in the clipping.

## Connections

- [[agentic-evaluation]] — YLE is the founding source for the ZSC benchmark generalizability dimension (D20)
- [[hanabi-learning-environment]] — the predecessor benchmark YLE supersedes for ZSC progress tracking
- [[benchmark-contamination]] — YLE empirically instantiates the contamination failure mode in cooperative RL
- [[eval-safety-gap]] — HLE optimization → YLE failure is an instance of proxy-target divergence under optimization pressure
- [[jarvis]] — multi-agent cluster member; paper #64
- [[auctus-systems-and-ops]] — benchmark generalizability applies to Auctus multi-agent deliverable evaluation
