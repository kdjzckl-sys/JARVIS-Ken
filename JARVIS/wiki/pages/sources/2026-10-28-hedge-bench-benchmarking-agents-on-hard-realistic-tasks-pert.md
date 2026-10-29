---
title: "Hedge-Bench: Benchmarking Agents on Hard, Realistic Tasks Pertaining to Financial Reasoning"
type: source
created: 2026-10-28
last_updated: 2026-10-28
raw: raw/web/2026-10-28-hedge-bench-benchmarking-agents-on-hard-realistic-tasks-pert.md
source_id: 2026-10-28-hedge-bench-benchmarking-agents-on-hard-realistic-tasks-pert
author: unknown (Trata Inc.)
published: unknown
url: https://arxiv.org/abs/2606.03918
tags: [ai-evaluation, benchmarking, financial-ai, agentic-evaluation, hedge-fund]
status: draft
---

# Hedge-Bench: Benchmarking Agents on Hard, Realistic Tasks Pertaining to Financial Reasoning

Abstract-only ingest. arXiv:2606.03918v2 (cs.AI). Trata Inc.

## Summary

Hedge-Bench is a benchmark of 92 real-world environments derived from hedge fund analysts' reasoning traces, each paired with a subsequently resolved prediction question. Agents reason from **frozen information snapshots** — no look-ahead, no live data — and their forecasts are graded against actual outcomes. Evaluation combines two components into a joint success metric: correct forecast AND >60% research coverage. Both must be satisfied; most frontier models fail at least one.

Across 11 frontier models and three trials per environment, joint success rates range from **2.54% to 31.52%**. This is a hard regime: even the strongest frontier model succeeds on fewer than a third of environments when judged jointly.

The paper also trains **Muse-Glimmer** via GRPO with turn-level credit assignment on 165 training environments:

| Condition | Base model | Muse-Glimmer |
|---|---|---|
| Coverage, low effort | 17.17% | 33.36% |
| Coverage, extra-high effort | 30.19% | 47.02% |

Efficiency result: trained model at **low effort** exceeds base model's **extra-high effort** coverage while using **47.9% fewer tokens** — training substitutes for inference-time compute scaling in this domain.

OOD generalization (held-out forecasting accuracy at high effort improves 10.06 pp): GDPval +3.94, GDP.pdf +2.29, Harvey LAB +7.07, Frontier Finance +4.96.

## Key claims

- **load-bearing**: Best joint success rate (correct forecast + >60% coverage) across 11 frontier models is 31.52%; worst is 2.54%. Hard, realistic financial forecasting is a regime where frontier models fail the joint criterion most of the time.
- GRPO with turn-level credit assignment produces measurable gains on both coverage and held-out forecasting accuracy.
- Efficiency finding: low-effort trained model exceeds base model's extra-high-effort coverage at 47.9% fewer tokens.
- Positive OOD transfer: Hedge-Bench training generalizes to GDPval, Harvey LAB, and Frontier Finance benchmarks.

## Quotes

"joint success rates, which require both a correct forecast and over 60% research coverage, range from 2.54 to 31.52%" (abstract)

"The trained model at low effort also exceeds the base model's extra-high-effort coverage while using 47.9% fewer tokens" (abstract)

## Connections

- [[finance-career]] — primary entity; hedge fund forecasting benchmark directly relevant to understanding AI capability limits in S&T-adjacent analysis tasks
- [[agentic-evaluation]] — D109; 92-task financial forecasting environments; joint success metric (forecast accuracy + research coverage)
- [[hedge-bench]] — entity stub for the benchmark itself (founding source)
- [[gdpval-benchmark]] — OOD evaluation target; Hedge-Bench training improves GDPval scores by +3.94
- [[agentic-rl-training]] — GRPO with turn-level credit assignment; Muse-Glimmer trained model
- [[supervised-financial-nlp]] — adjacent domain; complements measurement-risk cluster with a real-world task benchmark
