---
title: "GT-HarmBench: Benchmarking AI Safety Risks Through the Lens of Game Theory"
type: source
created: 2026-09-29
last_updated: 2026-09-29
raw: raw/web/2026-09-29-gt-harmbench-benchmarking-ai-safety-risks-through-the-lens-o.md
source_id: 2026-09-29-gt-harmbench-benchmarking-ai-safety-risks-through-the-lens-o
author: unknown
published: 2026-02-26
url: https://arxiv.org/abs/2602.12316
sources: []
tags: [ai-safety, multi-agent, game-theory, benchmarking, evaluation]
status: stub
---

# GT-HarmBench: Benchmarking AI Safety Risks Through the Lens of Game Theory

arXiv:2602.12316v3 (cs.AI). MIT AI Risk Repository dataset. Code: https://github.com/causalNLP/gt-harmbench. Abstract only.

## Summary

GT-HarmBench introduces 1,535 high-stakes scenarios drawn from the MIT AI Risk Repository spanning three game-theoretic structures — Prisoner's Dilemma, Stag Hunt, and Chicken — and evaluates 15 frontier models on whether they choose socially beneficial actions. The benchmark quantifies a coordination-failure failure mode that single-agent safety benchmarks structurally cannot probe: an agent can pass all single-agent refusal tests and still choose the dominating defect strategy when the payoff structure creates sufficient incentive.

## Key claims

- **load-bearing** Agents fail to choose socially beneficial actions in 38% of high-stakes cases (military escalation, election manipulation, medical malpractice) across 15 frontier models.
- **load-bearing** Single-agent safety benchmarks leave multi-agent risks — coordination failure and conflict — poorly understood by design: the evaluation structure cannot probe them.
- Game-theoretic interventions (prompt framing informed by game-theoretic analysis) improve socially beneficial outcomes by up to 18%.
- Models show measurable sensitivity to game-theoretic prompt framing and ordering.
- The benchmark spans realistic AI risk contexts from the MIT AI Risk Repository — not synthetic toy scenarios.

Abstract only — specific per-model breakdown, framing-sensitivity magnitudes, and intervention implementation not in clip.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #75: any Auctus multi-agent client build must include game-theoretic scenario evaluation alongside single-agent safety gates; the 38% baseline failure rate under standard prompting is a non-trivial risk for any orchestrated agent pipeline
- [[jarvis]] — JARVIS fleet agents dispatched in parallel on shared resources face game-theoretic coordination failure; dispatch safety gates should include game-theoretic framing alongside single-agent checks; paper #149 in JARVIS cluster
- [[game-theoretic-multi-agent-safety]] — new concept stub; game-theoretic framing sensitivity as a required safety evaluation axis; three scenario types (Prisoner's Dilemma, Stag Hunt, Chicken); 18% improvement from game-theoretic interventions
- [[agentic-evaluation]] — D71: game-theoretic framing sensitivity as the 71st evaluation dimension; 38% coordination-failure rate in high-stakes cases is the empirical anchor
- [[eval-safety-gap]] — 30th instance of proxy-target divergence; single-agent safety benchmark scores (proxy) vs. socially beneficial coordination outcomes in game-theoretic multi-agent environments (target)
- [[llm-memory-cooperation-tradeoff]] — adjacent but orthogonal: that paper covers memory length effects on cooperation rate in iterated PD via negative sentiment accumulation (paper #52); this paper covers whether agents choose cooperative actions at all in high-stakes single-turn game-theoretic scenarios; two distinct failure axes of the coordination-failure space
- [[benchmark-contamination]] — structural complement: benchmark contamination flags when proxy scores are inflated by training-data leakage; D71 flags when proxy scores (single-agent safety) are structurally blind to a target (multi-agent coordination) — different failure mechanisms, same wiki cluster
