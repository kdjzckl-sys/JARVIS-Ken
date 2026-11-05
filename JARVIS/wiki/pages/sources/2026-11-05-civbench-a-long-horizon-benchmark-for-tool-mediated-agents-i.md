---
title: "CivBench: A Long-Horizon Benchmark for Tool-Mediated Agents in Civilization VI"
type: source
created: 2026-11-05
last_updated: 2026-11-05
sources: []
raw: raw/web/2026-11-05-civbench-a-long-horizon-benchmark-for-tool-mediated-agents-i.md
source_id: 2026-11-05-civbench-a-long-horizon-benchmark-for-tool-mediated-agents-i
author: unknown
published: 2026-11-05
url: https://arxiv.org/abs/2609.02459
tags: [benchmarking, mcp, long-horizon, agentic-evaluation, civilization-vi, tool-use, planning]
status: stub
---

# CivBench: A Long-Horizon Benchmark for Tool-Mediated Agents in Civilization VI

arXiv:2609.02459v2 (cs.AI). Open-source benchmark for evaluating LLM agents in long-horizon, tool-mediated environments via the Model Context Protocol (MCP). Environment: Civilization VI game engine. 76 MCP tools. 23 admissible runs across 4 model families. Abstract only. Code: https://github.com/lmwilki/civ6-mcp

## Summary

CivBench places agents inside Civilization VI and measures two interface-level behaviours that most prior benchmarks cannot capture: whether agents actively query available strategic state (Proactive Monitoring Rate, PMR) and whether agents execute the near-term commitments they stated in their own planning reflections within ten subsequent turns (RAG@10). A single episode spans 300+ turns and produces thousands of tool calls across a large action space with partial observability. The environment uses a deterministic narration layer that converts game state into structured text. The 23-run pilot is explicitly not a model ranking — aggregate outcomes do not reliably discriminate models at this scale.

## Key claims

- **load-bearing**: Agents fail to execute 34–52% of their own stated near-term commitments (RAG@10 ranges 48.2%–65.8% across models). The paper explicitly frames these as "deviations under instruction rather than absences of capability."
- Agents under-monitor strategically available state: despite playbook guidance to query victory progress every 20 turns, agents do so only every 30–75 turns across runs.
- In 8 of 20 detectable defeats, agents failed to query state within the 20-turn warning window before game end — a monitorable failure that did not require new capability to fix.
- 76 MCP tools; episode length up to 300+ turns; thousands of tool calls per episode — the longest publicly benchmarked MCP episode window in this wiki cluster as of 2026-11-05.
- Two new metrics introduced: **Proactive Monitoring Rate (PMR)** — fraction of turns where the agent actively queries latent strategic state that is available but not surfaced by the environment unprompted; **RAG@10** — fraction of commitments stated in structured planning reflections that are executed within the following 10 turns.

## Quotes worth preserving

> "both patterns arise despite tool access and explicit guidance, and we interpret them as deviations under instruction rather than absences of capability" (abstract)

## Connections

[[civbench]], [[mcp-agent-evaluation]], [[agentic-evaluation]], [[long-horizon-terminal-evaluation]], [[auctus-systems-and-ops]], [[jarvis]]
