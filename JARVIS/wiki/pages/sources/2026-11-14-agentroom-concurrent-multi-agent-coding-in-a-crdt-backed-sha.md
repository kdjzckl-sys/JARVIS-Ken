---
title: "AgentRoom: Concurrent Multi-Agent Coding in a CRDT-Backed Shared Workspace"
type: source
created: 2026-11-14
last_updated: 2026-11-14
sources: []
tags: [multi-agent, coding-agents, crdt, mcp, coordination, concurrent-editing]
status: draft
raw: raw/web/2026-11-14-agentroom-concurrent-multi-agent-coding-in-a-crdt-backed-sha.md
source_id: 2026-11-14-agentroom-concurrent-multi-agent-coding-in-a-crdt-backed-sha
author: unknown
published: 2026-11-14
url: https://arxiv.org/abs/2608.23740
---

# AgentRoom: Concurrent Multi-Agent Coding in a CRDT-Backed Shared Workspace

arXiv:2608.23740v2. Abstract-only.

## Summary

AgentRoom is a realtime collaborative editing protocol for concurrent LLM coding agents. Its runtime layer exposes file-level **claim**, **status**, and **broadcast** as MCP tools on a CRDT-merged shared filesystem. Five frontier coding-CLI models ran four backend coding tasks (Python DevBench and Rust+axum cross-language checks). Key result: 2-agent AgentRoom abandons fewer tasks than Solo and has lower run-to-run variance; at matched compute, one LLM-judge contrast puts AgentRoom over parallel-merge baseline.

## Key claims

- **load-bearing**: "Coordination, not parallelism or CRDT-merge, is the key design choice." The coordination runtime (claim/status/broadcast via MCP) is what drives improvement — not raw parallelism and not CRDT merging in isolation.
- A single agent abandons up to half of hard tasks with a one-file stub-and-exit — the abandonment failure mode is a known baseline to beat.
- Existing multi-agent coding systems either sequence agents through phase handoffs or pool independent samples — both lack runtime coordination.
- CRDTs solve the concurrent-edit merge problem for the filesystem layer but are not sufficient alone; the coordination protocol on top is the differentiator.
- AgentRoom uses MCP as the coordination medium: file-level claim (agent declares ownership of a file), status (broadcast state changes), broadcast (share context across agents).

## JARVIS relevance

The claim/status/broadcast MCP pattern is a direct architecture reference for how JARVIS fleet agents could coordinate on shared artifacts (a file being edited by stark and ultron concurrently, a brief being written while another agent reads it). The "coordination over parallelism" finding inverts the naive "just run more agents in parallel" assumption — JARVIS's overnight-loop and dispatch-chain design should model this: more agents without coordination produces more variance, not more throughput.

Design rule: when designing a JARVIS multi-agent workflow where agents touch overlapping files or shared state, the coordination layer (explicit claim/status protocol) is the first architectural decision — before choosing how many agents to run or how to merge their outputs.

## Connections

- [[jarvis]] — JARVIS fleet coordinates concurrent agents via MCP tools; claim/status/broadcast pattern is directly applicable
- [[agentroom]] — the entity this source describes
- [[multi-agent-engineering-design]] — concurrent multi-agent coding extends the design pattern space here
- [[mcp-agent-evaluation]] — MCP is the coordination medium, not just an evaluation surface
- [[repository-level-code-generation]] — multi-file backend tasks (Python DevBench, Rust+axum) are the test domain
