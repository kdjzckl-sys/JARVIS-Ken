---
title: Benchmark Contamination
type: concept
created: 2026-08-04
last_updated: 2026-08-07
sources: [2026-08-04-evalsafetygap-a-hybrid-survey-and-conceptual-framework-for-l, 2026-08-06-the-yokai-learning-environment-tracking-beliefs-over-space-a, 2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search]
tags: [ai-evaluation, benchmarking, contamination, data-leakage, goodhart]
status: stub
---

# Benchmark Contamination

A proxy-target divergence failure mode in LLM evaluation: when training data includes benchmark evaluation examples (intentionally or via web-scraped contamination), performance on that benchmark diverges from genuine capability — the model has memorized the answers, not learned the skill. Optimizing for benchmark scores under contamination is a textbook instance of the [[eval-safety-gap]] proxy-target divergence problem.

## Contamination as Goodhart failure

The EvalSafetyGap framework (arXiv:2606.30219, founding source) classifies contamination as stream 2 of its eight-stream taxonomy. Contamination is the clearest case of why benchmark validity and alignment failure share a common measurement problem: optimizing the measurable proxy (benchmark score) diverges from the true target (capability) — and the divergence grows as optimization pressure (training compute, RLHF intensity) increases.

## Practical implications

- Benchmark scores from public evaluations are contamination-suspect by default unless held-out data provenance is documented.
- Dynamic benchmarks (new instances generated per evaluation) or strictly held-out pools are the countermeasure.
- Version-locked evaluation and transparent source reporting are the governance controls (per the EvalSafetyGap research agenda).
- Any JARVIS or Auctus model selection decision that cites public benchmark scores should treat those scores as upper bounds on real capability, not ground truth.

## Cooperative RL instantiation: YLE (arXiv:2508.12480)

The Yokai Learning Environment paper (paper #64 in the JARVIS multi-agent cluster) provides a cooperative-RL empirical case of the same proxy-target divergence: methods achieving near-perfect inter-seed cross-play in the Hanabi Learning Environment (the dominant ZSC benchmark) show persistent SP-XP gaps, degraded early-ending calibration, and weaker cross-play belief representations in YLE. Load-bearing conclusion: "progress measured on a single benchmark may not generalise." Benchmark saturation signals proxy-target divergence, not that the target capability has been achieved. See [[yokai-learning-environment]], [[hanabi-learning-environment]], and [[agentic-evaluation]] (D20: ZSC benchmark generalizability).

## Connections

- [[jarvis]] — any model evaluation for JARVIS dispatch or subagent selection should treat public benchmark scores as contamination-suspect unless held-out provenance is documented
- [[auctus-systems-and-ops]] — Auctus capability claims based on public benchmarks must be caveated for contamination risk; empirical held-out validation on client-domain tasks is the reliable alternative
- [[eval-safety-gap]] — contamination is stream 2 of the EvalSafetyGap taxonomy; the unifying framework contextualizing contamination as structurally expected, not anomalous
- [[agentic-evaluation]] — contamination awareness is an orthogonal lens across all 20 evaluation dimensions; any benchmark-based dimension is contamination-suspect without held-out guarantees
- [[yokai-learning-environment]] — arXiv:2508.12480; the cooperative-RL empirical instance: near-perfect HLE cross-play by leading ZSC methods collapses in YLE — benchmark saturation signal of proxy-target divergence
- [[hanabi-learning-environment]] — the saturated benchmark; HLE near-perfect cross-play is the proxy that diverged from genuine ZSC capability under optimization pressure
