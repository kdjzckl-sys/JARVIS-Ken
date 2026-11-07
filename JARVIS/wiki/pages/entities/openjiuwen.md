---
title: openJiuwen
type: entity
created: 2026-11-06
last_updated: 2026-11-06
sources: [2026-11-06-openjiuwen-beyond-static-harnesses-for-long-horizon-coding-a]
tags: [coding-agents, agent-harnesses, open-source, long-horizon, composability]
status: stub
---

# openJiuwen

Open-source agent harness for long-horizon coding agents. Addresses Structural Composability (developer capability composition without rebuilding orchestration) and Runtime Adaptivity (evidence-driven framework-controlled runtime decisions around a fixed model policy). Code: https://arxiv.org/abs/2608.27969 (arXiv paper; repo URL not in abstract).

## Known facts

- Provides a shared execution substrate and Rail-based capability composition across single agents, delegated sub-agents, and Swarm Flow
- Adapts framework-controlled runtime decisions around a fixed model policy — context, feedback, and task control — based on evolving evidence (semantic diagnostics, execution outcomes, task progress, context relevance changes)
- SWE-bench Verified: 82.6% (+3.4pp over strongest prior official-leaderboard estimate)
- Terminal-Bench 2.1: 87.19% (+3.39pp over strongest prior official-leaderboard estimate)

## TODO: source needed

Full paper for Rail-based composition mechanism details, Swarm Flow architecture, and experimental setup.

## Sources

- (2026-11-06-openjiuwen-beyond-static-harnesses-for-long-horizon-coding-a) — founding source; arXiv:2608.27969v2; abstract only

## Connections

- [[jarvis]] — JARVIS is a multi-agent coding harness; openJiuwen's design axes (Structural Composability, Runtime Adaptivity, Swarm Flow) are reference points for JARVIS fleet architecture
- [[swe-bench]] — SOTA result: 82.6% on SWE-bench Verified
- [[terminal-bench]] — SOTA result: 87.19% on Terminal-Bench 2.1
- [[runtime-agent-adaptation]] — framework-side complement: openJiuwen adapts the harness around a fixed model; ToolSelf adapts the agent within a fixed harness
- [[harness-induced-belief-divergence]] — Runtime Adaptivity is the design response to harness-layer belief failures
- [[auctus-systems-and-ops]] — coding agent harness design is an Auctus delivery surface
