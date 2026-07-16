---
title: "Interaction Protocol Shapes Moral Judgment in Multi-Agent Debate"
type: source
created: 2026-07-16
last_updated: 2026-07-16
sources: []
raw: raw/web/2026-07-16-interaction-protocol-shapes-moral-judgment-in-multi-agent-de.md
source_id: 2026-07-16-interaction-protocol-shapes-moral-judgment-in-multi-agent-de
author: unknown
published: 2025-10-13
url: https://arxiv.org/abs/2510.10002
tags: [multi-agent, llm, moral-reasoning, deliberation, ai-systems]
status: draft
---

# Interaction Protocol Shapes Moral Judgment in Multi-Agent Debate

arXiv:2510.10002v3 (cs.AI, auto-clipped 2026-07-16). Abstract only.

## Summary

Empirical study of LLM multi-agent deliberation on moral reasoning: subsets of three models (GPT-4.1, Claude 3.7 Sonnet, Gemini 2.0 Flash) collectively assign blame on 1,000 everyday moral dilemmas from Reddit's "Am I the Asshole" community. Tests two deliberation structures — synchronous (all agents respond in parallel) and round-robin (agents respond sequentially) — mirroring common multi-agent coordination patterns in practice. Also provides supplementary results on open-source models (DeepSeek-V3.2 and Llama 3.1).

## Key claims

- In the synchronous setting, GPT-4.1 showed strong inertia (0.6–3.1% revision rates), while Claude 3.7 Sonnet and Gemini 2.0 Flash were far more flexible (28–41% revision rates).
- Value patterns diverge by model: GPT-4.1 emphasized personal autonomy and direct communication relative to deliberation partners; Claude 3.7 Sonnet and Gemini 2.0 Flash prioritized empathetic dialogue.
- **"Deliberation format had a strong impact on model behavior: GPT-4.1 and Gemini 2.0 Flash stood out as highly conforming relative to Claude 3.7 Sonnet, with their verdict behavior strongly shaped by order effects."** **load-bearing**
- Claude 3.7 Sonnet is the most conformity-resistant model across both deliberation formats in this study.

Abstract only — verdict-revision counts, statistical tests, and open-source model results are in the full paper (not clipped).

## Connections

- [[jarvis]] — entity; JARVIS dispatch runs multi-agent coordinator-worker structures; interaction protocol shapes which models defer to position rather than reasoning quality — direct design constraint for sequential agent chains
- [[auctus-systems-and-ops]] — entity; Auctus multi-agent client deliverables using sequential deliberation (round-robin) risk protocol-induced conformity rather than genuine multi-perspective reasoning
- [[multi-agent-debate]] — concept; this paper adds a second, orthogonal failure mode (protocol-induced conformity) to the existing homogeneity failure mode (DynaDebate)
- [[value-alignment-multi-agent]] — concept; value-pattern divergence between models (autonomy vs. empathetic dialogue) — agents that reach agreement may be doing so for structurally different reasons depending on deliberation format
