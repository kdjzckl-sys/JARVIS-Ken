---
title: Evaluator Calibration Drift
type: concept
created: 2026-11-11
last_updated: 2026-11-11
sources: [2026-11-11-ai-isnt-getting-dumber-were-getting-pickier-rising-standards]
tags: [ai-evaluation, human-feedback, benchmarking, proxy-target-divergence]
status: stub
---

# Evaluator Calibration Drift

The phenomenon where human evaluators of AI systems raise their quality standards over time as the category's frontier improves. A stable (unchanged) model receives progressively worse absolute ratings while relative rankings among contemporaneous models remain fixed.

Documented in Chatbot Arena (arXiv:2611.14333v1): for fixed-version model pairs, "both are bad" votes rose 1.71 pp/month May 2023–Aug 2024 (mean base rate 17.1%), with the rate rising in all 14 pairs observed across both years (15.5% → 23.3%). Decisive-vote rankings flat over the same window. Drift holds within individual voters from their first recorded vote, ruling out cohort composition or platform changes.

**Distinct from**:
- LLM capability regression — model weights are unchanged; the drift is in the evaluators.
- Benchmark contamination — not test-set leakage; the reference frame migrates, not the test.
- Reward hacking — no optimization pressure on the fixed model versions being measured.

**Implications**:
- Leaderboard absolute scores are time-stamped; compare models against contemporaneous alternatives, not historical scores from a different evaluator cohort.
- RLHF training data from different time periods carries implicitly different quality thresholds even when preference-label vocabulary is identical.
- JARVIS routing: use relative comparisons between current model alternatives, never historical Arena absolute percentages, to justify routing decisions.

## Connections

- [[auctus-systems-and-ops]] — Auctus QA deliverables: when a client's deployed AI "seems worse," evaluator calibration drift is a live alternative hypothesis before diagnosing model regression; design client evaluation frameworks around relative comparisons and versioned evaluator cohorts, not absolute historical leaderboard scores.
- [[chatbot-arena]] — the primary platform where the phenomenon was first documented at scale.
- [[eval-safety-gap]] — evaluator calibration drift is a specific instance: absolute Arena scores (proxy) drift relative to actual relative model capability rank (target).
