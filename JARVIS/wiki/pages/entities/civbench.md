---
title: CivBench
type: entity
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-civbench-a-long-horizon-benchmark-for-tool-mediated-agents-i]
tags: [benchmark, ai-evaluation, mcp, long-horizon, game-environment]
status: stub
---

# CivBench

Open-source benchmark for evaluating LLM agents in long-horizon, tool-mediated environments via the Model Context Protocol (MCP). Environment: Civilization VI game engine. 76 MCP tools. Episodes span 300+ turns with thousands of tool calls, partial observability, and large action space. A deterministic narration layer converts game state to structured text. Code: https://github.com/lmwilki/civ6-mcp (arXiv:2609.02459)

Introduces two interface-level metrics not measured by prior MCP benchmarks: **PMR** (Proactive Monitoring Rate — does the agent actively query latent strategic state?) and **RAG@10** (do commitments stated in planning reflections execute within 10 turns?).

## Sources

- (2026-11-05-civbench-a-long-horizon-benchmark-for-tool-mediated-agents-i) — founding source. Abstract only; arXiv:2609.02459v2.

## Connections

[[mcp-agent-evaluation]], [[agentic-evaluation]], [[long-horizon-terminal-evaluation]], [[auctus-systems-and-ops]]
