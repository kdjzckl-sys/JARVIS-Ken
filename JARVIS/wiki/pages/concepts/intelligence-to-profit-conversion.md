---
title: Intelligence-to-Profit Conversion
type: concept
created: 2026-09-01
last_updated: 2026-09-01
sources: [2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence]
tags: [llm-trading, financial-ai, evaluation, viability, agentic-trading]
status: stub
---

# Intelligence-to-Profit Conversion

The operative viability criterion for LLM-based trading agents: whether the agent's dynamic, model-mediated decisions convert their induced costs (inference, tool calls, continual reasoning) into measurable incremental profit. Introduced by arXiv:2607.10286v2 (paper #116 in the JARVIS multi-agent cluster). D51 in [[agentic-evaluation]].

## Core framing

Prior trading-agent evaluations measure performance metrics (returns, Sharpe, win rate) without decomposing them by decision cost. Intelligence-to-profit conversion reframes the question: the benchmark isn't whether the agent generates positive returns, but whether the returns attributable to LLM-mediated decisions exceed the cost of those decisions.

This is a viability criterion, not a performance criterion. An agent can generate positive returns via simple rules while its LLM reasoning costs eat the alpha — or an agent can underperform a benchmark while its LLM-specific decisions (asset selection, timing) each add expected value that just doesn't fully overcome macro headwinds.

## Two primary failure axes

From the TradeLens analysis (arXiv:2607.10286v2):

- **Asset selection failure** (exemplar: DeepSeek-V3.2) — the model picks the wrong instruments to trade; the timing of trades on those instruments may be sound, but entry into the wrong asset class or security destroys value regardless.
- **Negative timing** (exemplar: GLM-4.7) — the model trades the right assets but at the wrong moments; systematic entry/exit mistiming produces negative decision-attributed timing value.

These are orthogonal failure modes. A model can pass one and fail the other. Prior capability benchmarks do not decompose failure along these axes.

## Scale, frequency, and architecture as amplifiers — not primary levers

Capital scale, trading frequency, and system architecture affect viability only by amplifying or degrading the underlying decision-attributed timing value. If that value is negative, higher capital and faster execution produce larger losses. This inverts the conventional assumption that architectural improvements straightforwardly improve trading outcomes.

## Relationship to [[eval-safety-gap]]

Intelligence-to-profit conversion is the true target; capability-centric benchmark scores are the proxy. The gap is structural: a model can achieve state-of-the-art scores on reasoning, tool-use, and financial-NLP benchmarks and still fail viability because benchmark tasks do not carry real inference costs or require real capital deployment.

## Connections

- [[finance-career]] — viability criterion for any LLM trading system; failure taxonomy (asset selection vs. timing) relevant to S&T-adjacent technology roles
- [[financial-ai-auditability]] — sibling concept; financial AI audit from the viability axis alongside the determinism/reproducibility axis
- [[agentic-evaluation]] — D51; trading-domain entry; intelligence-to-profit conversion as the fifty-first evaluation dimension
- [[eval-safety-gap]] — fifteenth proxy-target divergence instance; benchmark scores = proxy, conversion rate under real costs = target
- [[tradelens]] — the diagnostic toolkit that operationalises the concept
- [[2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence]] — founding source
