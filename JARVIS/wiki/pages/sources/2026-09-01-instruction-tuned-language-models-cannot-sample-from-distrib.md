---
title: "Instruction-Tuned Language Models Cannot Sample from Distributions They Can Describe"
type: source
created: 2026-09-01
last_updated: 2026-09-01
source_id: 2026-09-01-instruction-tuned-language-models-cannot-sample-from-distrib
raw: raw/web/2026-09-01-instruction-tuned-language-models-cannot-sample-from-distrib.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2607.25292
sources: []
tags: [llm-evaluation, instruction-tuning, silicon-sampling, survey-methodology, knows-does-split, proxy-target-divergence]
status: stub
---

# Instruction-Tuned Language Models Cannot Sample from Distributions They Can Describe

arXiv:2607.25292v2 (cs.AI). Abstract only.

## Summary

Silicon sampling — using instruction-tuned LLMs as proxies for human survey respondents by treating each model call as an independent draw from a persona's response distribution — is structurally broken. The draw does not exist: instruction-tuned models do not sample from distributions; they collapse to a single output.

On a public-opinion benchmark, the same persona + same question returns the same answer on more than half of all items, and internal probabilities concentrate on a single option. The failure is causal: it correlates with, and is amplified by, instruction-targeted post-training. Instruction-tuned models are worse than their own base models at this task; the gap widens at each successive post-training stage and with the size of the tuning update; and continued pretraining on non-instruction tokens leaves it unchanged.

The knowledge survives intact: the same model that cannot sample from a distribution can describe it accurately in a single call.

## Key claims

- **load-bearing**: "The same persona on the same question returns the same answer on more than half of items in a public-opinion benchmark, and the model's internal probabilities concentrate on a single option."
- Instruction-tuned models are worse at distribution sampling than their own base models — every family tested confirms this.
- The gap widens monotonically with post-training intensity (each successive stage) and with the size of the tuning update.
- Continued pretraining on non-instruction tokens does not recover sampling ability.
- The KNOWS/DOES split: the same model that collapses on sampling can describe the distribution accurately in one call.
- Single-call "describe the distribution" prompting more than halves error against human survey data compared to persona aggregation.
- Prompt-Perturbed Argyle (PPA) reduces per-persona aggregation error by 21% by spreading each persona's answers to mirror real population differences at no added cost.

## Connections

- [[auctus-systems-and-ops]] — Auctus builds LLM research and persona-simulation pipelines; KNOWS/DOES split is a design constraint: any pipeline that treats persona-level LLM calls as distribution samples is using a broken estimator; distribution-description prompting or PPA is the fix; Auctus delivery checklist surface #43; paper #117 in JARVIS multi-agent cluster
- [[jarvis]] — JARVIS subagents (Mercedes, BMW, Aston) produce research outputs; personas used in Auctus client-facing content simulation are subject to KNOWS/DOES collapse
- [[eval-safety-gap]] — sixteenth proxy-target divergence instance: persona-level LLM call (proxy) ≠ draw from persona's response distribution (target); the gap is structural and post-training-induced, not an artifact of optimization pressure on a proxy metric
- [[knows-does-split]] — founding source; the concept of a systematic gap between knowing a distribution (DESCRIBES accurately) and sampling from it (returns constant output)
- [[agentic-evaluation]] — D52: distribution-sampling collapse as an evaluation dimension; instruction-tuned models fail at draw-from-distribution tasks while passing describe-distribution tasks
