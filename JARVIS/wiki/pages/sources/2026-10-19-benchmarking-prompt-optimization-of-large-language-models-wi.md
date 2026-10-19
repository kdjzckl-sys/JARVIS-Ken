---
title: "Benchmarking Prompt Optimization of Large Language Models With Chess"
type: source
created: 2026-10-19
last_updated: 2026-10-19
source_id: 2026-10-19-benchmarking-prompt-optimization-of-large-language-models-wi
raw: raw/web/2026-10-19-benchmarking-prompt-optimization-of-large-language-models-wi.md
author: unknown (imec-ailabs)
published: 2026-10-01
url: https://arxiv.org/abs/2610.00416
sources: []
tags: [automatic-prompt-optimization, benchmarking, chess, llm-evaluation, frozen-llm]
status: stub
---

# Benchmarking Prompt Optimization of Large Language Models With Chess

arXiv:2610.00416. Abstract only. Introduces a chess-puzzle benchmark built from 1,118 Lichess puzzles to study Automatic Prompt Optimization (APO) for frozen LLMs — optimizing prompts without updating model weights. Evaluates 6 APO algorithms on 8 target models, measuring baseline strength, optimization responsiveness, and cross-model/game-play prompt transfer.

## Key claims

- **load-bearing**: "Chess is thus a well-suited benchmark for APO: it is (i) challenging, as even the strongest evaluated model, Gemini 3.5 Flash (used as the meta-model), solves only about 55% of puzzles; (ii) discriminative, revealing gains, unchanged performance, and regressions across methods and models; (iii) renewable, with fresh puzzles to reduce contamination risk and adjustable difficulty to maintain headroom as models improve; and (iv) affordable, as the complete study runs for around $800."
- APO algorithms do not uniformly improve performance — regressions are observed across method-model pairings. Optimization success is not guaranteed.
- Optimized prompts transfer across models and to game-play rollouts is measured (not assumed), revealing variation.
- Chess combines inexpensive exact-match scoring, engine-based evaluation of alternative moves, and a renewable supply of problems with adjustable difficulty.
- Complete study cost: ~$800. This is the cost floor for a discriminative APO evaluation at this scale.

## Connections

- [[auctus-systems-and-ops]] — direct delivery relevance: any Auctus client build deploying a prompted LLM should verify APO gains with a cheap deterministic test before committing; regressions are real
- [[jarvis]] — JARVIS prompt templates (loop promptTemplates, agent instructions) are candidates for APO; the discriminative result means testing matters
- [[automatic-prompt-optimization]] — founding source for this concept page
- [[agentic-evaluation]] — D94; adds APO benchmarking methodology as a new evaluation axis
