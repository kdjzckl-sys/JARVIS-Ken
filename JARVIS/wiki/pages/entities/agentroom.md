---
title: AgentRoom
type: entity
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-agentroom-concurrent-multi-agent-coding-in-a-crdt-backed-sha]
tags: [multi-agent, coding-agents, crdt, mcp, coordination, research]
status: stub
---

# AgentRoom

Research system (arXiv:2608.23740) that implements a realtime collaborative editing protocol for concurrent LLM coding agents. Runtime exposes file-level **claim**, **status**, and **broadcast** as MCP tools on a CRDT-merged shared filesystem.

## What it is

A protocol + runtime for letting multiple coding agents work concurrently on a shared codebase without stepping on each other. Solves the coordination problem that existing multi-agent coding systems fail to address — they either serialize agents through phase handoffs or pool independent samples without coordination.

## Key result

2-agent AgentRoom abandons fewer hard tasks and has lower run-to-run variance than Solo baseline. The key design choice is coordination (claim/status/broadcast via MCP), not parallelism or CRDT-merge.

## TODO: source needed

Stub created from abstract only. Full paper would add: quantitative abandonment rates, judge scores vs. parallel-merge, failure mode taxonomy.

## Sources

- (2026-11-14-agentroom-concurrent-multi-agent-coding-in-a-crdt-backed-sha)

## See also

- [[jarvis]] — JARVIS fleet is the operational analog (concurrent agents on MCP)
- [[multi-agent-engineering-design]] — domain context
- [[mcp-agent-evaluation]] — MCP as coordination medium
- [[repository-level-code-generation]] — test domain used in the paper
