---
title: "TIER: Threat Implicitness Benchmark for Evaluating LLM Safety Behaviors"
type: source
created: 2026-09-07
last_updated: 2026-09-07
source_id: 2026-09-07-tier-threat-implicitness-benchmark-for-evaluating-llm-safety
raw: raw/web/2026-09-07-tier-threat-implicitness-benchmark-for-evaluating-llm-safety.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2609.05117
sources: []
tags: [llm-safety, benchmarking, jailbreaking, threat-implicitness, eval]
status: draft
---

# TIER: Threat Implicitness Benchmark for Evaluating LLM Safety Behaviors

arXiv:2609.05117v1 (cs.AI). Auto-clipped 2026-09-07.

## Summary

TIER (Threat Implicitness Evaluation of Responses) is a safety benchmark that replaces binary pass/fail Attack Success Rate (ASR) metrics with a six-label behavior scale applied across four threat-implicitness levels — from explicit harmful requests to sophisticated jailbreaks. Tested on six open-weight LLMs across four risk domains using two independent LLM judges.

Two structural claims: (1) safety behavior does not flip discretely from refusal to compliance as threat implicitness increases — it evolves gradually; (2) models with similar aggregate ASR can exhibit completely different response distributions, meaning ASR is an insufficient proxy for actual safety behavior.

## Key claims

- **Current LLM safety benchmarks rely on binary metrics** (complied/refused), overlooking the behavioral space between outright refusal and full compliance.
- Safety behaviors evolve **gradually** across threat levels — a four-tier implicitness spectrum produces intermediate response distributions, not a clean binary.
- **Contextual prompts** (threat level 3) yield the most diverse behaviors across models.
- **Jailbreaks** (threat level 4) reveal the largest robustness gaps.
- **`**load-bearing**`**: "Models with similar Attack Success Rates can exhibit distinct response distributions" — binary ASR is an insufficient proxy for behavioral alignment; a six-label distribution is the target measure.

## Quotes worth preserving

> "Current LLM safety benchmarks largely rely on binary metrics, overlooking how models respond to harmful prompts with varying threat implicitness."

> "Experiments on six open-weight LLMs show that safety behaviors evolve gradually across threat levels rather than shifting directly from refusal to compliance."

> "Models with similar Attack Success Rates can exhibit distinct response distributions, highlighting the need for behavior-aware LLM safety evaluation."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #55: any Auctus client build with an LLM-powered input layer should be evaluated across all four threat-implicitness levels with a multi-label behavior scale, not a binary safe/unsafe gate; similar ASR between evaluation runs does not mean similar safety behavior — distribution-level audits are required. Paper #129 in JARVIS cluster. D58 in [[agentic-evaluation]].
- [[jarvis]] — JARVIS multi-agent fleet has heterogeneous input surfaces (dispatch prompts, user voice, subagent-to-subagent communication); threat-implicitness evaluation is the correct safety paradigm for input validation design
- [[eval-safety-gap]] — 19th proxy-target divergence instance: binary ASR (proxy) masks behavioral distribution heterogeneity across threat-implicitness levels (target); two models with identical ASR can have structurally different safety profiles
- [[threat-implicitness-safety-evaluation]] — founding source for the concept; four-level taxonomy + six-label behavior scale + dual-judge methodology
- [[agentic-evaluation]] — D58 in the evaluation dimension hierarchy; adds threat-implicitness-aware behavior-distribution evaluation as a new dimension to the safety evaluation stack
- [[multimodal-jailbreaking]] — TIER's threat level 4 (sophisticated jailbreaks) is the same attack surface MemJack targets; TIER's finding is that even models with similar ASR against jailbreaks have different behavior distributions — distribution measurement is needed on top of ASR
- [[agentic-red-teaming]] — RedEvoAgent generates evolving attack skills; TIER provides the evaluation framework (six-label scale) for measuring what those attacks actually elicit, not just whether they "succeed"
