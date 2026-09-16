---
title: KNOWS/DOES Split
type: concept
created: 2026-09-01
last_updated: 2026-09-15
sources: [2026-09-01-instruction-tuned-language-models-cannot-sample-from-distrib, 2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor]
tags: [instruction-tuning, distribution-sampling, silicon-sampling, survey-methodology, proxy-target-divergence]
status: stub
---

# KNOWS/DOES Split

The gap between an instruction-tuned LLM's ability to **describe** a probability distribution (KNOWS) and its ability to **sample** from that distribution (DOES). Founding source: arXiv:2607.25292v2.

## Core claim

Instruction-tuning collapses model output toward a mode — the same persona + same question returns the same answer on >50% of public-opinion benchmark items, and internal probability mass concentrates on a single option. The model cannot serve as a stochastic draw from a persona distribution. Yet the same model can describe the distribution accurately in a single call.

## Mechanism

Post-training is the cause. Instruction-tuned models are worse than their own base models at distribution sampling; the gap widens with each successive post-training stage and with the size of the update; continued pretraining on non-instruction tokens leaves the gap unchanged. The collapse is built in at fine-tuning, not a downstream inference artifact.

## Practical implications

**Don't**: aggregate persona-level LLM calls as if they were independent distribution samples (silicon sampling as traditionally practiced). The draws are not independent — they are near-identical.

**Do**: use single-call distribution-description prompting instead of persona aggregation. This halves error against human survey data.

**For per-persona outputs**: use Prompt-Perturbed Argyle (PPA), which spreads each persona's answers to mirror real population variance at no added cost (−21% error).

## Dynamic failure axis (second source: arXiv:2609.15849)

[[2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor]] adds a distinct but related failure mode: even when the static sampling problem is addressed, LLM personas fail to **update beliefs dynamically** after exposure to new information. The failure mechanisms are separable:

- **KNOWS/DOES (static)**: instruction-tuning collapses output to a mode — the model cannot sample from the distribution it describes. Fix: distribution-description prompting or PPA.
- **Signature self-sycophancy (dynamic)**: the model conforms to its internal stereotype of the persona when processing new information, rather than reasoning from the information. Fix: run the [[deliberative-polling-diagnostic]] before trusting updated-opinion outputs.

Both undermine silicon sampling, but passing one gate does not clear the other.

## Connections

- [[auctus-systems-and-ops]] — any Auctus pipeline using persona-level LLM calls for market research, user simulation, or survey analysis is affected; distribution-description prompting is the fix for the static axis; the deliberative diagnostic is the gate for the dynamic axis; Auctus delivery checklist surface #43 (static) + #59 (dynamic)
- [[eval-safety-gap]] — KNOWS/DOES split is an instance of proxy-target divergence; the proxy (persona LLM call) structurally diverges from the target (distribution sample) as a consequence of instruction fine-tuning, not optimization pressure
- [[agentic-evaluation]] — D52 in the evaluation hierarchy: sampling-collapse is an evaluation axis orthogonal to all 51 prior dimensions; D60 adds the dynamic belief-update axis
- [[deliberative-polling-diagnostic]] — the framework that surfaces the dynamic-fidelity failure axis
- [[signature-self-sycophancy]] — named mechanism for the dynamic failure
- [[2026-09-01-instruction-tuned-language-models-cannot-sample-from-distrib]] — founding source (static axis)
- [[2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor]] — second source (dynamic axis)
