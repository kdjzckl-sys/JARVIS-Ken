---
title: Deliberative Polling Diagnostic Framework
type: concept
created: 2026-09-15
last_updated: 2026-09-15
sources: [2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor]
tags: [silicon-sampling, public-opinion, deliberative-polling, eval-safety-gap, proxy-target-divergence]
status: stub
---

# Deliberative Polling Diagnostic Framework

Evaluation protocol for assessing whether LLM personas exhibit **dynamic fidelity** — the ability to update beliefs in response to new arguments, as humans do during deliberative polling. Founding source: arXiv:2609.15849v1.

## What it tests

Existing silicon-sampling evaluations test only *static* opinion fidelity: does the LLM persona hold the same opinions as the human demographic it simulates? The deliberative polling diagnostic tests the *dynamic* dimension: after identical balanced informational interventions, does the persona shift beliefs in the same direction and at the same magnitude as real humans?

Grounded in **deliberative polling** methodology: human participants receive balanced information on contested issues, then discuss in facilitated groups. The key measured variable is the *shift* in belief distributions, not the baseline beliefs.

## The five-model finding

Applied using America in One Room data (526 personas, 72 questions, five frontier models):

| Model | Failure mode | Description |
|---|---|---|
| GPT-5.1 | Reversal | Personas become *more* hostile toward opposing party after balanced info; humans become *less* hostile. 80% on outgroup questions, 26% on policy. Symmetric across partisan identities. |
| Gemini 2.0 Flash | Overshoot | Shifts in correct direction at 5–7× human magnitude |
| Claude Sonnet 4.5 | Overshoot | Shifts in correct direction at 5–7× human magnitude |
| Llama 3.3 70B | Overshoot | Shifts in correct direction at 5–7× human magnitude |
| DeepSeek V3 | Rigidity | Near-zero belief change |

Identity-specific interactions: GPT-5.1 reverses on outgroup questions but overshoots on ingroup; Gemini shows the inverse.

## Protocol

Run the deliberative diagnostic before trusting LLM personas to simulate revised beliefs. Ablation points: policy content specifically triggers failures; trigger pattern is identity-specific.

## Connections

- [[auctus-systems-and-ops]] — gate for any Auctus pipeline using LLM personas in survey or opinion-research contexts
- [[eval-safety-gap]] — 20th instance; static-snapshot evaluation = proxy; dynamic-fidelity evaluation = target
- [[knows-does-split]] — sibling failure mode (static sampling collapse vs. dynamic update failure)
- [[signature-self-sycophancy]] — the named mechanism underlying dynamic-fidelity failures
- [[2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor]] — founding source
