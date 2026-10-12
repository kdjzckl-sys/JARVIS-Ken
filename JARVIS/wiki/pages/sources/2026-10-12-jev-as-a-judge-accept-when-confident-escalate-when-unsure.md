---
title: "JEV-as-a-Judge: Accept When Confident, Escalate When Unsure"
type: source
created: 2026-10-12
last_updated: 2026-10-12
sources: []
tags: [ai-evaluation, llm-judge, cascade-routing, cost-efficiency, agentic-evaluation]
status: stub
raw: raw/web/2026-10-12-jev-as-a-judge-accept-when-confident-escalate-when-unsure.md
source_id: 2026-10-12-jev-as-a-judge-accept-when-confident-escalate-when-unsure
author: unknown
published: unknown
url: https://arxiv.org/abs/2609.26550
---

# JEV-as-a-Judge: Accept When Confident, Escalate When Unsure

arXiv:2609.26550v5 (cs.AI). Introduces JEV-as-a-Judge: a decision-only evaluation judge that returns label probabilities rather than text, using its own confidence to route verdicts — either accepting them directly or escalating to a slower, costlier reasoning judge. Evaluated against sixteen generative and reward-model judges with blinded human adjudication across 1,610 held-out pairs plus a pre-specified live test on two new workloads. Abstract only.

## Key claims

- **load-bearing**: On surface-readable verdicts (where the verdict can be read off the text without derivation), JEV alone comes within 3 points of GPT-6 accuracy at 0.36% of its fee and 0.15-second median latency.
- **load-bearing**: The cascade — accept confident verdicts, escalate the rest to a reasoning judge via a threshold frozen in advance — is 0.9 points *more accurate* than GPT-6 on 1,610 held-out pairs at 41% of GPT-6's fee. In a pre-specified live test on two new workloads, the cascade matches GPT-6's accuracy exactly.
- JEV falls behind single-judge GPT-6 where the verdict must be *derived* rather than read off text — specifically math, code, and logic tasks. Its own confidence score correctly identifies this boundary.
- Confidence routing weakens on style-adversarial pairs and reference-free prose evaluation.
- The paper closes with a recipe for validating thresholds locally before deployment.
- D80 in [[agentic-evaluation]]: single-judge accuracy at the cheapest acceptable price point (proxy) vs. threshold-calibrated cascade accuracy at reduced total cost (target). 38th instance of [[eval-safety-gap]].

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #87; any Auctus LLM evaluation pipeline using a single expensive reasoning judge (GPT-6 or Opus-class) should be stress-tested against a JEV-cascade architecture; the cascade can match or exceed single-judge accuracy at 41% of cost on surface-readable verdict tasks; the confidence routing failure modes (style-adversarial, reference-free prose) must be validated on the target domain distribution before substituting — they are domain-specific, not universal; paper #161 in JARVIS multi-agent cluster. D80 in [[agentic-evaluation]]. 38th instance of [[eval-safety-gap]].
- [[jarvis]] — JARVIS eval gates (any output scoring step using an LLM judge) are candidates for JEV-cascade substitution; threshold must be frozen in advance and validated on the local distribution; paper #161 in JARVIS multi-agent cluster.
- [[agentic-evaluation]] — D80; single-judge accuracy at optimal price point (proxy) vs. confidence-routed cascade accuracy at reduced cost (target); confidence marks the task-type boundary between surface-readable and derived verdicts
- [[eval-safety-gap]] — 38th instance; proxy = single-judge accuracy at optimal cost; target = cascade accuracy across the full held-out distribution; the gap closes on surface-readable verdicts and reverses (cascade wins by 0.9pp) on the held-out set at 41% of cost
