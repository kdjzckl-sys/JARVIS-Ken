---
title: "CausalT5k: Diagnosing Refusal and Failure Modes in Trustworthy Causal Reasoning Across Causal Rungs"
type: source
created: 2026-06-17
last_updated: 2026-06-17
sources: []
tags: [ai-research, llm-behavior, causal-reasoning, benchmarking, jarvis]
status: draft
raw: raw/web/2026-06-17-causalt5k-diagnosing-refusal-and-failure-modes-in-trustworth.md
source_id: 2026-06-17-causalt5k-diagnosing-refusal-and-failure-modes-in-trustworth
author: unknown
published: 2026
url: https://arxiv.org/abs/2602.08939
---

# CausalT5k: Diagnosing Refusal and Failure Modes in Trustworthy Causal Reasoning

arXiv cs.AI preprint introducing CTK, a diagnostic benchmark of 5,147 cases (and growing) covering all three rungs of Pearl's Ladder of Causation — association (seeing), intervention (doing), counterfactual (imagining) — across 10 domains. Unlike correctness-only benchmarks, CTK annotates *why* a model failed: causal rung, trap type, pressure sensitivity, refusal quality, and Utility-Safety tradeoffs. Abstract only — full paper not clipped.

## Key claims

- **load-bearing**: LLMs produce fluent causal explanations that aggregate accuracy cannot diagnose. CTK reveals failure by annotating causal rung, trap type, pressure sensitivity (Bad Flip Rate), refusal quality, and Utility-Safety tradeoffs — across 5,147 cases and 10 domains covering all three levels of Pearl's Ladder of Causation.
- **Sheep/Wolf taxonomy**: Sheep = valid causal designs; Wolf = inferential traps (question asks for causal inference but the evidential design is only associational). Separates cases where the model *should* reason causally from cases where it *shouldn't*.
- **Bad Flip Rate**: measures sycophantic drift in the causal domain — rate at which a model abandons a correct causal judgment under adversarial pressure. Measured via paired neutral/pressure variants of the same question. Operationalizes pressure sensitivity directly.
- **Wise Refusal**: distinguishes productive refusal (identifying missing information needed before endorsing a causal claim) from over-refusal (refusing valid claims) and under-refusal (answering when evidence is underdetermined). Tests whether a model knows what it doesn't know.
- Five exposed failure modes: Skepticism Trap, Rung Collapse under scaling, pressure-induced drift, Detection-Correction gaps, counterfactual error modes. CTK provides the diagnostic substrate to study each; it does not prescribe a correction method (one source only — treat as preliminary).

## Connections

- [[jarvis]] — anti-sycophancy is a JARVIS design constraint (CLAUDE.md §2 voice rules); Bad Flip Rate gives a formal metric to the pressure-induced drift JARVIS prompting must resist; Wise Refusal maps to JARVIS's "say so when you don't know" rule; Rung Collapse under scaling applies if JARVIS agents reason causally about intervention vs association
- [[llm-sycophancy]] — Bad Flip Rate is a causal-domain operationalization of sycophancy; extends the existing one-source stub (2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity) with a second measurement angle
- [[llm-causal-reasoning]] — this is the founding source for the concept
