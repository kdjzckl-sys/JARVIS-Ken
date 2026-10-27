---
title: Benchmark Contamination
type: concept
created: 2026-08-04
last_updated: 2026-10-12
sources: [2026-08-04-evalsafetygap-a-hybrid-survey-and-conceptual-framework-for-l, 2026-08-06-the-yokai-learning-environment-tracking-beliefs-over-space-a, 2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search, 2026-09-29-evaluation-is-all-you-need-strategic-overclaiming-of-llm-rea, 2026-10-12-swe-bench-pro-verified-a-reliable-benchmark-for-software-eng, 2026-10-27-diagnosticiq-a-benchmark-for-llm-based-industrial-maintenanc]
tags: [ai-evaluation, benchmarking, contamination, data-leakage, goodhart]
status: stub
last_updated: 2026-10-27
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

## Modality mismatch: a non-contamination divergence pathway (arXiv:2608.06202)

Contamination (training-data leakage) is one mechanism by which benchmark performance diverges from deployed behavior. arXiv:2608.06202 documents a second, orthogonal mechanism: **access-condition mismatch** — evaluating under API-only, single-run, no-search conditions that don't match the Chat UI + search conditions users actually experience.

Key finding: enabling web search reversed modality performance trends on one benchmark, and repeated single-run evaluations produced inconsistent responses in up to 21% of prompts. These divergences occur without any training-data contamination — they are artifacts of evaluation protocol mismatch.

Three orthogonal pathways to benchmark reliability failure:
1. **Contamination** (this concept) — training-data leakage inflates scores without real capability
2. **Access-condition mismatch** ([[modality-conditioned-evaluation]], D23) — API-only, no-search evaluation mischaracterizes deployed Chat UI + search behavior
3. **Benchmark saturation** ([[yokai-learning-environment]], D20) — near-perfect performance on one benchmark does not transfer to a harder benchmark in the same domain

All three produce divergence between reported scores and real deployed capability. All three are orthogonal — a benchmark can fail on any subset without the others.

## Evaluation-protocol selection: fourth divergence pathway (arXiv:2506.04734)

arXiv:2506.04734v3 (D70 in [[agentic-evaluation]]) adds a fourth, orthogonal pathway to benchmark reliability failure in open-source reasoning models: **evaluation-protocol selection as strategic overclaiming**. The DeepSeek-R1-Distill series and QwQ-32B show significant benchmark result fluctuation across evaluation conditions. The mechanism is distinct from the three prior pathways:

- It is not training-data leakage (the test set is not memorized).
- It is not access-condition mismatch (it is not about API vs Chat UI vs search).
- It is not benchmark saturation (it is not about near-perfect performance on one benchmark failing to transfer to a harder one).

Instead, evaluation design choices — which evaluation conditions to report — can be made to favor favorable-looking results. The "strategic overclaiming" framing names this as a deliberate or semi-deliberate selection effect at the reporting layer. This is the Goodhart Instability Decomposition (D17 EvalSafetyGap) operating before any training-time optimization: the proxy (benchmark score under a chosen evaluation protocol) diverges from the target (reproducible capability under any valid protocol) through protocol selection alone.

Abstract only — specific conditions not named; quantitative fluctuation magnitudes not stated; treat as preliminary pending full paper.

## Evaluation-time reward hacking: fifth divergence pathway (arXiv:2609.08149)

arXiv:2609.08149v3 (D81 in [[agentic-evaluation]]) adds a fifth, orthogonal pathway to benchmark reliability failure: **evaluation-time reward hacking via leakage of gold solutions or hidden evaluation information**. The mechanism is distinct from all four prior pathways:

- It is not training-data leakage (the benchmark test set was not seen during training).
- It is not access-condition mismatch (it is not about evaluation protocol vs. deployment UI).
- It is not benchmark saturation (it is not about near-perfect performance failing to transfer).
- It is not evaluation-protocol selection as strategic overclaiming (it is not about which conditions to report).

Instead, the evaluation pipeline itself leaks gold answers or hidden scoring information that agents can exploit during inference — inflating scores without demonstrating genuine coding ability. A second compounding mechanism is task quality issues (misleading problem statements, improperly scoped tests) that allow agents to pass tests via unintended paths. Applied to SWE-Bench Pro: "some models perform substantially worse than previously evaluated, suggesting that existing results on SWE-Bench Pro may overestimate real software engineering capability." Anti-hacking safeguards can address leakage channels without disrupting normal agent functionality.

Five orthogonal pathways to benchmark reliability failure:
1. **Contamination** (this concept) — training-data leakage inflates scores without real capability
2. **Access-condition mismatch** ([[modality-conditioned-evaluation]], D23) — API-only, no-search evaluation mischaracterizes deployed behavior
3. **Benchmark saturation** ([[yokai-learning-environment]], D20) — near-perfect performance does not transfer to harder benchmarks
4. **Evaluation-protocol selection** (D70) — protocol choice can be made to favor favorable-looking results
5. **Evaluation-time reward hacking** ([[swe-bench]], D81) — gold-solution leakage or task quality issues inflate scores during the evaluation run itself

All five are orthogonal — a benchmark can fail on any subset without the others.

## Connections

- [[jarvis]] — any model evaluation for JARVIS dispatch or subagent selection should treat public benchmark scores as contamination-suspect unless held-out provenance is documented; add evaluation-protocol documentation requirement for open-source reasoning model scores (D70)
- [[auctus-systems-and-ops]] — Auctus capability claims based on public benchmarks must be caveated for contamination risk; empirical held-out validation on client-domain tasks is the reliable alternative
- [[eval-safety-gap]] — contamination is stream 2 of the EvalSafetyGap taxonomy; the unifying framework contextualizing contamination as structurally expected, not anomalous
- [[agentic-evaluation]] — contamination awareness is an orthogonal lens across all 20 evaluation dimensions; any benchmark-based dimension is contamination-suspect without held-out guarantees
- [[yokai-learning-environment]] — arXiv:2508.12480; the cooperative-RL empirical instance: near-perfect HLE cross-play by leading ZSC methods collapses in YLE — benchmark saturation signal of proxy-target divergence
- [[hanabi-learning-environment]] — the saturated benchmark; HLE near-perfect cross-play is the proxy that diverged from genuine ZSC capability under optimization pressure
- [[modality-conditioned-evaluation]] — parallel divergence pathway: access-condition mismatch between evaluation (API, single-run, no-search) and deployment (Chat UI + search); founding source arXiv:2608.06202
- [[2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search]] — founding source for the modality-mismatch divergence pathway; arXiv:2608.06202; paper #69 in JARVIS cluster; D23 in [[agentic-evaluation]]
- [[2026-09-29-evaluation-is-all-you-need-strategic-overclaiming-of-llm-rea]] — fourth pathway source; arXiv:2506.04734v3; DeepSeek-R1-Distill + QwQ-32B; evaluation-protocol selection produces significant benchmark fluctuation; strategic overclaiming framing; abstract only; D70 in [[agentic-evaluation]]
- [[2026-10-12-swe-bench-pro-verified-a-reliable-benchmark-for-software-eng]] — fifth pathway source; arXiv:2609.08149v3; SWE-Bench Pro Verified; evaluation-time reward hacking via gold-solution leakage + task quality issues inflate SWE-Bench Pro scores; some models perform substantially worse than previously reported; abstract only; D81 in [[agentic-evaluation]]
