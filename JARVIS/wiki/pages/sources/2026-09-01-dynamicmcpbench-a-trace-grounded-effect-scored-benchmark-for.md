---
title: "DynamicMCPBench: A Trace-Grounded, Effect-Scored Benchmark for LLM Agents over Live MCP Servers"
type: source
created: 2026-09-01
last_updated: 2026-09-01
source_id: 2026-09-01-dynamicmcpbench-a-trace-grounded-effect-scored-benchmark-for
raw: raw/web/2026-09-01-dynamicmcpbench-a-trace-grounded-effect-scored-benchmark-for.md
author: unknown
published: 2026-09-01
url: https://arxiv.org/abs/2607.20531
sources: []
tags: [mcp, agentic-evaluation, benchmarking, tool-use, multi-step-agents]
status: stub
---

# DynamicMCPBench: A Trace-Grounded, Effect-Scored Benchmark for LLM Agents over Live MCP Servers

arXiv:2607.20531v2 (cs.AI). Auto-clipped 2026-09-01. Abstract only — treat as preliminary.

## Summary

DynamicMCPBench is a reusable evaluation framework (not a fixed dataset) for assessing LLM agents operating over live MCP servers. Given any set of servers and models, it: generates realistic goals → pursues each goal live to record a successful trajectory → distills that trajectory into path-agnostic **effect checkpoints** → scores agents on whether they reproduce those effects, never on the final answer. The framework can be run by practitioners on their own MCP servers to test their own models and tasks, or configured to collect servers automatically for a general-purpose measure.

Scale of the benchmark run reported: 24 models, 121 MCP servers, 750 tasks across 15 task categories (50 tasks each), where each category targets a distinct tool-use challenge. Each task requires all three of three independent attempts to succeed (pass³ scoring).

## Key claims

- **load-bearing**: "Even the strongest agents solve only about half of the tasks, 31% of tasks are solved by no model at all, and accuracy collapses as the required tool chain grows longer (from 39% on the shortest chains to 13% on the longest)."
- Human validation study confirms automatic scoring reliability: chance-corrected agreement κ = 0.76.
- Effect-checkpoint scoring is the methodological contribution: it replaces final-answer scoring (brittle once data is live and stateful) and fixed ground-truth tool lists (brittle once servers change) with a path-agnostic verification of whether the real-world state change occurred.
- Pass³ scoring (all three independent attempts must pass) ensures results are not noise-driven.

## Connections

- [[jarvis]] — JARVIS dispatches LLM agents over a live MCP stack (claude.ai MCP, playwright MCP, vercel MCP, calendar MCP, etc.). The tool-chain-length collapse (39%→13%) is a direct performance prediction for any multi-step JARVIS dispatch requiring 4+ sequential MCP calls. The reusable framework design means JARVIS's own MCP servers could theoretically be benchmarked with this tool.
- [[auctus-systems-and-ops]] — any Auctus client deliverable deploying agents over MCP servers should treat tool-chain depth as a primary failure-risk variable; at chain lengths where accuracy drops to 13%, human review or chain-shortening is not optional. Auctus delivery checklist surface #41. D50 in [[agentic-evaluation]]. Paper #115 in the JARVIS multi-agent cluster.
- [[agentic-evaluation]] — D50: effect-scored MCP agent evaluation. New axis: does the evaluation measure whether the agent reproduced the real-world effect (correct) or merely whether it gave the right final answer or used the expected tool list (proxy)? Adds tool-chain-length collapse as a quantified capability boundary.
- [[eval-safety-gap]] — fourteenth proxy-target divergence instance: fixed-tool-list scoring and final-answer scoring are the proxy; effect reproduction (did the intended real-world state change occur?) is the true target. The divergence is severe because live, stateful MCP servers mean the same final answer can result from different state changes.
- [[mcp-agent-evaluation]] — new concept stub; DynamicMCPBench is its founding source.
