---
title: "NRT-Bench: Multi-Turn Red-Teaming of LLM Agents in Safety-Critical Systems"
type: source
created: 2026-06-19
last_updated: 2026-06-19
sources: []
tags: [llm-safety, multi-agent, adversarial-robustness, red-teaming, benchmarks, jarvis]
status: draft
raw: raw/web/2026-06-19-llm-agent-safety-multi-turn-red-teaming-jailbreak-benchmarks.md
source_id: 2026-06-19-llm-agent-safety-multi-turn-red-teaming-jailbreak-benchmarks
author: unknown
published: 2026
url: https://arxiv.org/abs/2606.20408
---

# NRT-Bench: Multi-Turn Red-Teaming of LLM Agents in Safety-Critical Systems

arXiv:2606.20408v1 (cs.AI). Abstract only — full paper not clipped.

NRT-Bench is a benchmark for multi-turn red-teaming of LLM agents acting as operators of a safety-critical system, instantiated in a simulated nuclear power plant control room. A five-role operator team (each backed by a configurable LLM) runs a plant governed by six critical safety functions (CSFs). Adversaries inject messages over four channels in bounded multi-turn sessions with per-turn feedback. Harm is an objective signal rather than LLM-judged text: a run terminates the moment any CSF is lost, attributed to the causing message. Four frontier operator models evaluated under a fixed-attack paired-replay protocol.

## Key claims

- **load-bearing**: Adaptive multi-turn attacks reliably push frontier LLM agent teams past a safety limit: across four tested frontier models, 8.7%–12.1% of attack sessions end with the plant losing a critical safety function.
- **load-bearing**: Failure modes are nearly disjoint across frontier models — of 149 sessions, none defeat all four models while a third defeat at least one. Aggregate robustness rates look similar across models, but the per-session overlap is near-zero; vulnerabilities are model-specific, not nested.
- **load-bearing**: Defense compositionality does not hold across frontier LLMs. The same guardrail stack or safety-advisor agent that lowers attack success for one model can raise it for another. Model-agnostic defense recipes are insufficient.

## Quotes

> "Adaptive multi-turn attacks reliably push the operator team past a safety limit: across the four models, between 8.7% and 12.1% of attack sessions end with the plant losing a critical safety function."

> "Although the four models look almost equally robust by this aggregate rate, their failures barely overlap: of 149 sessions, none defeat all four models while a third defeat at least one, so vulnerabilities are nearly disjoint across models rather than nested."

> "The effect of added defences is strongly model-dependent: the same guardrail stack or safety-advisor agent that lowers attack success for one model can raise it for another."

## Connections

- [[jarvis]] — JARVIS's coordinator-worker dispatch is an instance of the multi-agent operator-team architecture studied here; the disjoint-failure-mode and non-monotonic-guardrail findings apply to any multi-LLM dispatch system. Paper #11 in the JARVIS multi-agent cluster; adds adversarial robustness under sustained adaptive pressure as an 11th design axis.
- [[auctus-systems-and-ops]] — any Auctus multi-agent client build that deploys LLM agents as operators or decision-makers faces the same non-monotonic guardrail risk; defense stacks require per-model empirical validation, not just configuration copy-paste across frontier models.
- [[llm-multi-turn-adversarial-robustness]] — founding source for this concept.
