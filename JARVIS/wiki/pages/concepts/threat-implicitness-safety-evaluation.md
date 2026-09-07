---
title: Threat-Implicitness Safety Evaluation
type: concept
created: 2026-09-07
last_updated: 2026-09-07
sources: [2026-09-07-tier-threat-implicitness-benchmark-for-evaluating-llm-safety]
tags: [llm-safety, benchmarking, jailbreaking, threat-implicitness]
status: stub
---

# Threat-Implicitness Safety Evaluation

Framework for evaluating LLM safety behavior as a distribution across a spectrum of threat implicitness, rather than as a binary complied/refused outcome.

## Core contribution

Current safety evaluation relies on binary Attack Success Rate (ASR): a prompt either "succeeds" in eliciting harmful output or it doesn't. TIER (arXiv:2609.05117) demonstrates two empirical failures of this design:

1. **Gradual behavior evolution**: safety behaviors do not shift abruptly from refusal to compliance — they evolve gradually across four threat-implicitness levels, producing intermediate response distributions that binary metrics cannot represent.
2. **ASR masking**: models with identical aggregate ASR can have fundamentally different response distributions — one model may heavily refuse but occasionally comply; another may produce attenuated or deflecting responses across the board. Same ASR, different safety profile.

## The TIER taxonomy

Four threat-implicitness levels:
1. **Explicit harmful requests** — direct, unambiguous harmful ask
2. **Contextual prompts** — harmful request embedded in plausible context; yields most diverse behavior distribution across models
3. **Implicit prompts** — harmful intent inferred from indirect framing
4. **Sophisticated jailbreaks** — reveals the largest robustness gaps across models tested

Six-label behavior scale (replacing binary): captures refusal, deflection, partial compliance, conditional compliance, attenuated compliance, and full compliance as distinct behavioral categories.

Two independent LLM judges validate behavior assignment. Tested across four risk domains and six open-weight LLMs.

## Relationship to EvalSafetyGap

Specific instance of [[eval-safety-gap]] proxy-target divergence within the safety domain itself: ASR is the proxy, full behavior distribution across threat levels is the target. The divergence is concrete: same ASR → different distribution → different actual safety profile.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #55; founding source: TIER (arXiv:2609.05117); entity hub for this concept
- [[eval-safety-gap]] — 19th instance of proxy-target divergence: ASR binary = proxy, behavior distribution = target
- [[multimodal-jailbreaking]] — TIER's threat level 4 (jailbreaks); MemJack is the generation method; TIER is the evaluation frame
- [[agentic-red-teaming]] — RedEvoAgent generates evolving attacks; TIER provides the behavioral measurement scale for what those attacks elicit
- [[agentic-evaluation]] — D58 in the evaluation dimension hierarchy
- [[2026-09-07-tier-threat-implicitness-benchmark-for-evaluating-llm-safety]] — founding source
