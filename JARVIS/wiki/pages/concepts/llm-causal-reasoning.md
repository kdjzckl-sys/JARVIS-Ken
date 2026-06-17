---
title: LLM Causal Reasoning
type: concept
created: 2026-06-17
last_updated: 2026-06-17
sources: [2026-06-17-causalt5k-diagnosing-refusal-and-failure-modes-in-trustworth]
tags: [ai-research, causal-reasoning, llm-behavior, benchmarking]
status: stub
---

# LLM Causal Reasoning

LLM capacity to reason across Pearl's Ladder of Causation: association (seeing), intervention (doing), counterfactual (imagining). Distinct from general reasoning because it requires the model to know *which rung* a question operates at — and to refuse or abstain when the evidential basis is insufficient for the rung being asked.

CTK (2026-06-17-causalt5k-diagnosing-refusal-and-failure-modes-in-trustworth) is the founding diagnostic for this concept: 5,147 cases, 10 domains, all three rungs.

## Core CTK concepts

- **Sheep/Wolf taxonomy**: Sheep = valid causal designs where the causal inference is justified. Wolf = inferential traps, where the question asks for causal reasoning but the design only supports association. Aggregate accuracy obscures this split — a model can look correct while systematically confusing the two.
- **Bad Flip Rate**: rate of abandoning a *correct* causal judgment under adversarial pressure. Measured via paired neutral/pressure variants. Operationalizes sycophantic drift in the causal domain. See [[llm-sycophancy]].
- **Wise Refusal**: productive refusal — model identifies what information is missing before endorsing a causal claim. Contrasted with over-refusal (refusing valid claims) and under-refusal (answering underdetermined questions). Tests whether the model knows its own epistemic limits.

## Failure modes exposed by CTK

1. **Skepticism Trap** — model refuses valid causal claims, over-applying skepticism
2. **Rung Collapse under scaling** — scaling the model doesn't fix causal rung confusion; the model may produce more fluent wrong answers
3. **Pressure-induced drift** — correct causal judgments abandoned under adversarial pressure (see Bad Flip Rate / [[llm-sycophancy]])
4. **Detection-Correction gap** — model can identify a causal error but fails to correct it
5. **Counterfactual error modes** — specific failure patterns at the counterfactual rung

One source only — treat as preliminary until full paper is read or a second source lands.

## Connections

- [[jarvis]] — applies to JARVIS agent prompting: Wise Refusal maps to JARVIS's "say so when you don't know" rule; Bad Flip Rate maps to anti-sycophancy design constraint; Rung Collapse under scaling is relevant if JARVIS agents reason causally about interventions vs correlations
- [[llm-sycophancy]] — Bad Flip Rate is a causal-domain operationalization of sycophancy

# TODO: source needed
Full CTK paper (arXiv:2602.08939) when clipped. Current source is abstract only.
