---
title: "Before You Poll with LLMs: A Deliberative Diagnostic Framework"
type: source
created: 2026-09-15
last_updated: 2026-09-15
sources: []
raw: raw/web/2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor.md
source_id: 2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor
author: unknown
published: 2026-09-15
url: https://arxiv.org/abs/2609.15849
tags: [silicon-sampling, public-opinion, deliberative-polling, eval-safety-gap, agentic-evaluation, proxy-target-divergence]
status: draft
---

# Before You Poll with LLMs: A Deliberative Diagnostic Framework

arXiv:2609.15849v1 (cs.AI). Auto-clipped from arXiv 2026-09-15. Abstract only.

## Summary

Introduces the **Deliberative Polling Diagnostic Framework** for evaluating whether LLM personas can simulate *dynamic* public opinion — specifically, whether they update beliefs in response to new arguments the way humans do during deliberative polling. Current silicon-sampling evaluations test only static opinion fidelity (do personas hold the right opinions?). This paper tests *dynamic fidelity* (do personas shift opinions in response to balanced information, as humans do?), a dimension no prior benchmark tests.

Applied to five frontier models using data from America in One Room (526 personas, 72 questions). Every model fails, each distinctly.

## Key claims

- **load-bearing**: "Can LLMs reason through new information like humans, or do they merely retrieve cached opinions?" — the diagnostic separates these for the first time.
- **load-bearing**: Every tested model fails the deliberative diagnostic; failure modes are model-specific and non-uniform.
- GPT-5.1 exhibits **reversal**: after receiving balanced information, its personas become *more* hostile toward the opposing party, while humans become *less* hostile. Selective: 80% reversal on outgroup questions vs. 26% on policy questions. Symmetric across partisan identities.
- Gemini 2.0 Flash, Claude Sonnet 4.5, and Llama 3.3 70B exhibit **overshoot**: they shift in the correct direction but at 5–7× human magnitude.
- DeepSeek V3 exhibits **rigidity**: near-zero belief change regardless of informational intervention.
- Targeted ablations reveal: policy content specifically triggers these failures; failures are identity-specific (GPT-5.1 reverses on outgroup questions but overshoots on ingroup; Gemini shows the inverse pattern).
- **load-bearing**: The paper terms the underlying failure "**signature self-sycophancy**": conformity to the model's internal stereotype of the persona rather than reasoning from the information provided — see [[signature-self-sycophancy]].
- Practical protocol: run the [[deliberative-polling-diagnostic]] before trusting LLM personas to mimic revised beliefs in any survey or opinion-research application.

## Quotes

> "Opinion research increasingly depends on dynamic fidelity: whether personas update beliefs in response to new arguments, as humans do during deliberation. No existing benchmark tests this."

> "every model fails, each in a unique manner"

> "GPT-5.1 exhibits reversal: its personas become more hostile toward the opposing party after balanced information, while humans become less so"

> "We term this signature self-sycophancy: conformity to the model's internal stereotype of the persona rather than reasoning from the information provided."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #59; any Auctus client pipeline using LLM personas for market research, user simulation, or survey analysis must now clear two gates: the KNOWS/DOES static-sampling gate ([[knows-does-split]]) and the dynamic-fidelity gate this paper introduces; opinion validation via LLM personas requires the deliberative diagnostic protocol before the survey is trusted; paper #133 in JARVIS multi-agent cluster
- [[eval-safety-gap]] — 20th instance; the proxy-target divergence is: static opinion evaluation (does the persona hold the right opinions?) = proxy; dynamic deliberative fidelity (does the persona update in the right direction and magnitude after new information?) = target; the two are structurally independent — a model can pass one and fail the other
- [[knows-does-split]] — second source; distinct but related failure axis; KNOWS/DOES is about static sampling collapse (instruction-tuning collapses draws to a mode); this paper's failure is about dynamic-update fidelity (models fail to reason from new information, defaulting instead to stereotyped persona priors); both undermine silicon sampling but via different mechanisms
- [[deliberative-polling-diagnostic]] — founding source; defines the framework and the five-model empirical test
- [[signature-self-sycophancy]] — founding source; names the failure mode: model conforms to its internal stereotype of the persona rather than reasoning from the provided information
- [[agentic-evaluation]] — D60; dynamic belief-update fidelity as a new evaluation dimension orthogonal to all 59 prior axes
