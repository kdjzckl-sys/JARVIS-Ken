---
title: "AI Isn't Getting Dumber, We're Getting Pickier: Rising Standards in Human Evaluation of LLMs"
type: source
created: 2026-11-11
last_updated: 2026-11-11
sources: []
source_id: 2026-11-11-ai-isnt-getting-dumber-were-getting-pickier-rising-standards
raw: raw/web/2026-11-11-ai-isnt-getting-dumber-were-getting-pickier-rising-standards.md
author: unknown
published: 2026-11-11
url: https://arxiv.org/abs/2611.14333
tags: [ai-evaluation, benchmarking, human-feedback, chatbot-arena, evaluation-drift]
status: draft
---

# AI Isn't Getting Dumber, We're Getting Pickier

arXiv:2611.14333v1 (cs.AI). Auto-clipped 2026-11-11. Abstract only.

## Summary

Analysis of 1,260,967 blind Chatbot Arena votes cast May 2023–Aug 2024 on pairs of models whose versions are fixed (dated vendor snapshots and fixed open-weight models). For the same unchanged model pair, the share of "both are bad" votes rose 1.71 percentage points per month (mean base rate 17.1%), and 1.91 pp/month in 2024. In 14 pairs observed in both 2023 and 2024, the rate rose in every one — from 15.5% to 23.3%. Relative rankings held flat: in 2024, the stronger model's decisive-vote share shows no time trend. The drift persists within the same voter on the same pair and across first-vote arrival cohorts; holds with prompt controls, in every major language, for dated vendor snapshots, open-weight models, models with stable answer length, and across interface changes. Drift is shared across models: month effects estimated from other model pairs remove it from each pair's own series. Platform-wide, the average model would be expected to score 78% against the 2023 average, yet the "both are bad" share ended near where it began.

## Key claims

- **load-bearing**: "The pattern fits a standard that follows the category's progress, so a product that stands still is judged as declining." — human evaluator quality standards track the category's frontier, so absolute vote shares are not a stable capability measure.
- Relative comparisons (which model wins decisive votes) are stable over the same period that absolute "both are bad" rates rose 7.8 pp. Leaderboard rank is more stable than leaderboard score.
- Drift is evaluator-side: it appears within individual voters from their first vote onward, ruling out cohort composition, platform interface changes, and model-side explanations (versions are fixed).
- Implication for RLHF training data: preference labels collected in 2024 carry an implicitly harder quality threshold than 2023 labels — same wording, different reference frame.

## Connections

- [[auctus-systems-and-ops]] — 57th instance of [[eval-safety-gap]] for Auctus AI consulting context: when a client's AI-powered product "seems worse than it used to be," evaluator calibration drift is a live alternative hypothesis before concluding model regression; Auctus QA frameworks should track relative comparisons between current alternatives rather than relying on historical absolute Arena scores.
- [[chatbot-arena]] — the platform from which all votes were drawn; also the platform whose leaderboard is directly affected by evaluator drift.
- [[jarvis]] — JARVIS model routing implication: a model's historical Chatbot Arena score is a snapshot tied to its evaluator cohort and date window; use relative comparisons between contemporaneous models, never historical absolute Arena percentages, to justify JARVIS routing decisions.
- [[evaluator-calibration-drift]] — founding source for this concept.
- [[eval-safety-gap]] — 57th instance; proxy = Chatbot Arena absolute vote share / "both are bad" rate; target = relative model capability rank between contemporaneous alternatives.
- [[agentic-evaluation]] — D129; evaluation methodology axis: human preference as a shifting reference frame, not a fixed capability measure.
