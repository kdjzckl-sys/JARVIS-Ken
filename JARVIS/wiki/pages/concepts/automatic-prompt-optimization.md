---
title: Automatic Prompt Optimization
type: concept
created: 2026-10-19
last_updated: 2026-10-19
sources: [2026-10-19-benchmarking-prompt-optimization-of-large-language-models-wi]
tags: [prompt-engineering, optimization, frozen-llm, benchmarking]
status: stub
---

# Automatic Prompt Optimization

# TODO: source needed — expand when a primary methods paper (e.g. APO algorithm design) lands.

Automatic Prompt Optimization (APO) refers to algorithmic search over prompt space to improve LLM task performance without updating model weights ("frozen LLMs"). The objective is to find prompts that maximize a task-specific metric, evaluated over a held-out problem set.

## Founding source

(2026-10-19-benchmarking-prompt-optimization-of-large-language-models-wi) introduces a chess-puzzle benchmark for APO evaluation: 1,118 Lichess puzzles, 6 algorithms × 8 models, exact-match scoring, engine-evaluation of alternatives. Key discriminative finding: APO algorithms produce gains, unchanged performance, AND regressions depending on model–method pairing. "Optimized" does not mean "improved" without empirical verification.

## Practical constraints

- Prompt transfer across models is not guaranteed — must be verified per target model.
- Benchmark contamination is a real risk; renewable puzzle sources address it.
- ~$800 for a complete 6-algorithm × 8-model study at this scale.

## Connections

- [[auctus-systems-and-ops]] — prompt optimization is directly applicable to Auctus client LLM builds
- [[jarvis]] — JARVIS loop promptTemplates are APO candidates
- [[agentic-evaluation]] — APO benchmarking methodology is D94 in the eval cluster
