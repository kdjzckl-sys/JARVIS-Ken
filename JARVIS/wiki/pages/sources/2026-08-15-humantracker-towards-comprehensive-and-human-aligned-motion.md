---
title: "HumanTracker: Towards Comprehensive and Human-Aligned Motion Tracking Benchmark"
type: source
created: 2026-08-15
last_updated: 2026-08-15
raw: raw/web/2026-08-15-humantracker-towards-comprehensive-and-human-aligned-motion.md
source_id: 2026-08-15-humantracker-towards-comprehensive-and-human-aligned-motion
author: unknown
published: 2026-08-15
url: https://arxiv.org/abs/2608.13555
tags: [evaluation, motion-tracking, humanoid, preference-alignment, benchmarking, robotics]
status: stub
---

# HumanTracker: Towards Comprehensive and Human-Aligned Motion Tracking Benchmark

arXiv:2608.13555v1 (cs.AI). Abstract only. Auto-clipped from arXiv cs.AI feed 2026-08-15.

## Summary

Introduces HumanTracker — a large-scale benchmark for humanoid motion tracking evaluation — to address two failure modes in how teleoperation and whole-body imitation systems are currently evaluated:

1. **Kinematic metrics** (per-frame pose difference averages) miss the physically salient artifacts that humans actually perceive: unstable support, foot skating, and mistimed touchdowns. These are contact and stability failures that aggregate error averaging conceals by treating every frame equivalently.
2. **Existing test suites** are small and lack the diversity needed to stress contact-rich, long-horizon behaviors.

HumanTracker provides ~153 hours of optical motion trajectories from multiple professional performers, organized into four motion families with text labels for fine-grained failure diagnosis. HumanScore — a preference-aligned metric trained on 12K human-labeled motion pairs (24K motions total) — is proposed as a calibrated replacement for kinematic error averaging. Evaluated across representative state-of-the-art trackers.

## Key claims

- **load-bearing**: "HumanScore better predicts human preferences and reveals contact and stability failures that kinematic metrics often miss" — aggregate kinematic error is a misaligned proxy for perceptual quality; preference-training on human-judged output pairs produces a metric that surfaces what the proxy misses.
- HumanScore is preference-calibrated via human-labeled motion pair comparisons (12K pairs, 24K motions) — directly analogous to reward-model training on human preferences in RLHF.
- 153 hours of optical motion capture, four motion families, text-labeled taxonomy enables fine-grained failure attribution rather than single aggregate scores.
- Evaluated on representative state-of-the-art trackers — confirms that preference-metric / kinematic-metric divergence is empirically significant across current systems, not just in theory.

## Connections

- [[jarvis]] — paper #79 in the JARVIS multi-agent cluster; preference-aligned evaluation methodology relevant to dispatch-quality design
- [[auctus-systems-and-ops]] — cluster convention; preference-aligned metric training pattern applicable to Auctus multi-agent deliverable QA pipelines
- [[agentic-evaluation]] — D28: preference-aligned metrics outperform aggregate kinematic proxies; founding instance of this pattern in the cluster hierarchy
- [[eval-safety-gap]] — structural parent (D17): kinematic error is a proxy that decouples from perceptual quality under optimization pressure; this paper is a concrete non-LLM domain instance of the EvalSafetyGap proxy-target divergence thesis
