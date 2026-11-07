---
title: "openJiuwen: Beyond Static Harnesses for Long-Horizon Coding Agents"
type: source
created: 2026-11-06
last_updated: 2026-11-06
source_id: 2026-11-06-openjiuwen-beyond-static-harnesses-for-long-horizon-coding-a
raw: raw/web/2026-11-06-openjiuwen-beyond-static-harnesses-for-long-horizon-coding-a.md
author: unknown (openJiuwen team)
published: unknown
url: https://arxiv.org/abs/2608.27969
sources: []
tags: [coding-agents, agent-harnesses, long-horizon, composability, runtime-adaptation, swe-bench, terminal-bench]
status: draft
---

# openJiuwen: Beyond Static Harnesses for Long-Horizon Coding Agents

arXiv:2608.27969v2 (cs.AI). Open-source harness for long-horizon coding agents addressing two orthogonal challenges: Structural Composability (developer-side capability composition and reconfiguration without rebuilding orchestration) and Runtime Adaptivity (evidence-driven dynamic adjustment of framework-controlled runtime decisions around a fixed model policy). Mechanism: a shared execution substrate and Rail-based capability composition across single agents, delegated sub-agents, and Swarm Flow. D127 in [[agentic-evaluation]]. Abstract only. Paper #215 in JARVIS cluster. Auctus delivery surface #140.

## Key claims

- **Structural Composability**: openJiuwen provides a shared execution substrate and Rail-based capability composition enabling developers to construct sophisticated agent harnesses spanning single agents, delegated sub-agents, and Swarm Flow under common execution semantics — without repeatedly rebuilding orchestration from scratch.
- **Runtime Adaptivity**: the framework adapts framework-controlled runtime decisions (context, feedback, task control) around a fixed model policy based on evolving evidence (semantic diagnostics, execution outcomes, task progress, changing context relevance).
- **load-bearing** — SWE-bench Verified: 82.6%, exceeding the strongest official-leaderboard point estimate by 3.4 percentage points.
- **load-bearing** — Terminal-Bench 2.1: 87.19%, exceeding the strongest official-leaderboard point estimate by 3.39 percentage points.
- These two challenges (Structural Composability + Runtime Adaptivity) are framed as "two complementary challenges for the agent harness" — not orthogonal axes of a unified theory, but complementary design requirements that static harnesses fail on simultaneously.

## Quotes

> "Long-horizon coding agents operate over evolving repository states while increasingly relying on heterogeneous capabilities, delegated agents, and multi-agent coordination."

> "openJiuwen adapts framework-controlled runtime decisions around a fixed model policy, allowing evolving evidence to dynamically affect context, feedback, and task control toward successful completion."

## JARVIS relevance

Runtime Adaptivity is the framework-side analog of [[runtime-agent-adaptation]] (ToolSelf's agent-side reconfiguration). openJiuwen fixes the model policy and lets the harness adapt — the complement to ToolSelf, which fixes the harness contract and lets the agent reconfigure itself. Together they define the two adaptation axes: framework-controlled (openJiuwen) vs. agent-controlled (ToolSelf). JARVIS's subagent fleet uses both: static agent configs (agent-side is frozen) and a static dispatch harness (framework-side is also frozen). Both openJiuwen's framework-adaptation axis and ToolSelf's agent-adaptation axis point toward where JARVIS's current static design has headroom. Not a near-term JARVIS roadmap item (abstract only), but the design direction is clear.

The Swarm Flow component (multi-agent coordination under common execution semantics) is the most directly applicable concept for JARVIS overnight loop chains, where multiple subagents operate over shared repository state without a unifying execution contract.

## Connections

- [[jarvis]] — JARVIS is a multi-agent coding harness; openJiuwen's Structural Composability + Runtime Adaptivity are the two design axes JARVIS's harness needs; Swarm Flow maps to JARVIS's multi-subagent dispatch chains
- [[auctus-systems-and-ops]] — Auctus coding agent deliverables and harness-design consulting; openJiuwen's composable Rail architecture is a reference design for client coding-agent infrastructure
- [[openjiuwen]] — entity page for this open-source harness system
- [[swe-bench]] — SOTA result: 82.6% on SWE-bench Verified (+3.4pp over prior leaderboard leader)
- [[terminal-bench]] — SOTA result: 87.19% on Terminal-Bench 2.1 (+3.39pp over prior leaderboard leader)
- [[runtime-agent-adaptation]] — Runtime Adaptivity is the framework-side complement to ToolSelf's agent-side adaptation; the two form a complete adaptation axis (framework-controlled vs. agent-controlled)
- [[harness-induced-belief-divergence]] — sibling concept; openJiuwen's Runtime Adaptivity (evidence-driven framework control) is the design response to harness-induced belief divergence (harness-layer failures that standard benchmarks miss)
- [[agentic-evaluation]] — D127; SWE-bench Verified + Terminal-Bench 2.1 benchmark results; paper #215 in JARVIS cluster
