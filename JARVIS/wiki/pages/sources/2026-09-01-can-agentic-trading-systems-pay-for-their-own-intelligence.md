---
title: "Can Agentic Trading Systems Pay for Their Own Intelligence?"
type: source
created: 2026-09-01
last_updated: 2026-09-01
raw: raw/web/2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence.md
source_id: 2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence
author: unknown
published: 2026-07 (arXiv:2607.10286v2)
url: https://arxiv.org/abs/2607.10286
sources: []
tags: [llm-trading, agentic-trading, financial-ai, evaluation, intelligence-to-profit, viability, trace-grounded]
status: stub
---

# Can Agentic Trading Systems Pay for Their Own Intelligence?

arXiv:2607.10286v2. Auto-clipped 2026-09-01. Paper #116 in the JARVIS multi-agent cluster. D51 in [[agentic-evaluation]]. Auctus delivery checklist surface #42.

## Summary

LLM-based trading agents incur real costs (model inference, tool calls, continual decisions) and are evaluated almost exclusively on performance metrics. This paper asks a structurally different question: **does the agent's intelligence-to-profit conversion justify its operating cost?** The authors introduce [[tradelens]], a trace-grounded diagnostic toolkit that reconstructs trading trajectories from records, runtime traces, and deployment configurations, attributes profit and cost to specific decisions, and diagnoses whether — and why — an agent pays for its own intelligence.

## Key claims

- **load-bearing**: "Viability hinges on intelligence-to-profit conversion: models exhibit different failure patterns, such as poor asset selection in DeepSeek-V3.2 and negative timing in GLM-4.7, while capital scale, trading frequency, and architecture matter only by amplifying or degrading decision-attributed timing value."
- Existing evaluations report performance metrics but "rarely examine agentic viability: whether dynamic LLM-mediated decisions convert their induced costs into measurable incremental profit."
- Capital scale, trading frequency, and system architecture are not primary viability determinants — they amplify or degrade decision-attributed timing value, which is the primary lever.
- The paper reframes the evaluation paradigm: "from capability-centric performance ranking to trace-grounded diagnosis of intelligence-to-profit conversion."
- Model failure modes are heterogeneous: asset selection (which instruments to trade) and timing (when to trade) are separate failure axes, and different models fail on different axes.

## Methodology

TradeLens reconstructs per-agent trading trajectories from trading records, runtime traces, and deployment configurations. It then attributes profit/cost to "interpretable evidence" — specific decisions in the trace — and diagnoses whether the intelligence invested in that decision paid off. Evaluated across backbone models (including DeepSeek-V3.2, GLM-4.7), capital scales, trading frequencies, and system architectures. Abstract only — detailed methodology pending full paper.

## Connections

- [[finance-career]] — S&T-track relevance: intelligence-to-profit conversion is the operative viability criterion for any LLM trading system; failure taxonomy (asset selection vs. timing) is foundational for positioning/hedging-adjacent roles
- [[agentic-evaluation]] — D51; trading-domain viability as a new evaluation dimension distinct from all prior 50 (capability, safety, reasoning quality, retrieval, etc.); founding source for the intelligence-to-profit conversion framing
- [[eval-safety-gap]] — fifteenth proxy-target divergence instance: capability-centric benchmark scores are the proxy; intelligence-to-profit conversion under real costs is the true target; the gap is structural — a model can outperform on every benchmark and fail viability
- [[financial-ai-auditability]] — second source; TradeLens adds a cost-viability audit axis alongside the existing determinism/reproducibility axis; trace-grounded diagnosis as a shared audit pattern
- [[intelligence-to-profit-conversion]] — new concept; the core evaluation criterion introduced; hub for trading-system viability analysis
- [[tradelens]] — new entity; the diagnostic toolkit introduced in this paper
- [[2026-08-29-from-accuracy-to-auditability-a-survey-of-determinism-in-fin]] — sibling source; financial AI auditability from the determinism axis; together they frame two orthogonal audit requirements for LLM-based financial AI
