---
title: Chatbot Arena
type: entity
created: 2026-11-11
last_updated: 2026-11-11
sources: [2026-11-11-ai-isnt-getting-dumber-were-getting-pickier-rising-standards]
tags: [ai-evaluation, benchmarking, human-preference, lmsys]
status: stub
---

# Chatbot Arena

Public human-preference LLM evaluation platform run by LMSYS Org. Users compare responses from two anonymous models side-by-side and vote for the better one or declare both bad. Votes aggregated into leaderboard rankings via Elo/Bradley-Terry models. As of Aug 2024, the largest public blind human-preference LLM benchmark.

## Sources

- (2026-11-11-ai-isnt-getting-dumber-were-getting-pickier-rising-standards): 1,260,967 votes May 2023–Aug 2024 on fixed model-version pairs; founding study demonstrating evaluator calibration drift in Arena data — absolute scores drift while relative rankings hold.

## Connections

- [[auctus-systems-and-ops]] — Arena rankings are relative-comparison-stable but absolute-score-drifting; cite benchmark date alongside any leaderboard score used in Auctus proposals.
- [[evaluator-calibration-drift]] — the evaluator-side phenomenon first documented at scale on Arena data.
- [[eval-safety-gap]] — Arena absolute scores are a proxy for relative capability; that proxy drifts over time as the evaluator cohort's reference frame advances.
