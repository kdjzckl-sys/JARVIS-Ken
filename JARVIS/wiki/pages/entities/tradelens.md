---
title: TradeLens
type: entity
created: 2026-09-01
last_updated: 2026-09-01
sources: [2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence]
tags: [llm-trading, diagnostic-toolkit, financial-ai, agentic-trading, evaluation]
status: stub
---

# TradeLens

Trace-grounded diagnostic toolkit for evaluating agentic LLM-based trading systems. Introduced in arXiv:2607.10286v2 (paper #116 in the JARVIS multi-agent cluster). Founding artifact for the [[intelligence-to-profit-conversion]] evaluation framing.

## What it does

TradeLens reconstructs trading trajectories from three inputs:
- **Trading records** — position changes, fills, P&L time series
- **Runtime traces** — the actual reasoning/tool calls the LLM executed
- **Deployment configurations** — capital allocation, frequency, architecture

From these, it attributes profit and cost to **interpretable evidence** — specific decisions in the trace — and diagnoses whether each LLM-mediated decision converted its cost into incremental profit. The diagnostic output identifies not just overall performance but the specific failure axis (asset selection vs. timing) per model.

## Evaluation scope (from the paper)

Evaluated across backbone models (including DeepSeek-V3.2, GLM-4.7), capital scales, trading frequencies, and system architectures. Abstract only — detailed results pending full paper access.

## Connections

- [[intelligence-to-profit-conversion]] — the evaluation criterion TradeLens operationalises; concept hub
- [[financial-ai-auditability]] — TradeLens is a trace-grounded diagnostic; audit-pattern sibling to the determinism-layer metrics (RBO, D_cos, TDI, PSD)
- [[finance-career]] — S&T-track tool: trace-grounded viability diagnosis for LLM trading agents
- [[agentic-evaluation]] — D51; TradeLens is the founding system for the trading-viability evaluation dimension
- [[2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence]] — founding source
