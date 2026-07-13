---
title: LLM Web Agents
type: concept
created: 2026-06-17
last_updated: 2026-07-10
sources: [2026-06-17-branch-and-browse-efficient-and-controllable-web-exploration, 2026-07-10-webswarm-recursive-multi-agent-orchestration-for-deep-and-wi]
tags: [llm, ai-agents, web-agent, multi-agent]
status: stub
---

# LLM Web Agents

LLM-powered autonomous agents that navigate open web environments to complete goal-oriented tasks — information retrieval, report generation, online transactions. Distinct from conversational agents: web agents must handle multi-step reasoning, backtracking, and state management across a live, changing environment.

Current SOTA failure modes (per Branch-and-Browse, one source only):
- Vanilla linear methods fail at multi-step reasoning and cannot backtrack.
- Coarser search strategies (e.g., flat BFS) are computationally expensive and imprecise.

Branch-and-Browse's answer: tree-structured exploration (fine-grained multi-branch controllable reasoning), page action memory (reuse explored actions within and across sessions), web state replay with background reasoning (efficient bootstrapping).

WebArena result: 35.8% task success rate, 40.4% execution time reduction vs SOTA (one source — treat as preliminary).

## JARVIS relevance

Not a current JARVIS deployment pattern — subagents receive structured tool calls, not open browser sessions. But as the fleet expands into web-retrieval tasks, tree-structured exploration + action memory is the architecture to evaluate. Page action memory across sessions maps naturally to the recall system's cross-session verbatim store ([[conversational-memory]]).

## WebSwarm: recursive multi-agent delegation for deep-and-wide search (arXiv:2607.08662)

Where Branch-and-Browse addresses single-agent depth via tree-structured exploration + backtracking, WebSwarm addresses the joint depth-and-width challenge via recursive multi-agent delegation — a structurally distinct approach.

**Core mechanism**: WebSwarm dynamically instantiates agentic search nodes at inference time. Each node is assigned a local objective + a search mode (how to organize search and collaboration). A node can either solve its objective itself or delegate to child nodes. After solving, it returns evidence upward; parent nodes can further expand, revise, or aggregate. The system pre-probes how task-relevant information is organized on the web before spawning nodes, and reuses process-level experience across homogeneous sibling nodes to avoid redundant work.

**Why existing systems fail here**:
- Single-agent (ReAct-style): constrained by one long trajectory + limited context → can go deep or wide, not both.
- Flat multi-agent (parallel + aggregation): improves coverage but lacks recursive depth, collaboration adaptability, and evidence-grounded expansion.

**Results**: consistently outperforms single-agent and multi-agent baselines on BrowseComp-Plus (deep retrieval), WideSearch (broad coverage), DeepWideSearch (both simultaneously), and GISA benchmarks. Abstract only — quantitative margins not in clipping; treat as preliminary. (2026-07-10-webswarm-recursive-multi-agent-orchestration-for-deep-and-wi)

**Architecture contrast with Branch-and-Browse**:

| Axis | Branch-and-Browse | WebSwarm |
|---|---|---|
| Agent count | Single | Multi (recursive delegation) |
| Depth mechanism | Tree-structured backtracking + subtask management | Recursive child-node delegation + upward evidence return |
| Width mechanism | Parallel branches within one agent | Independent child nodes spawned dynamically |
| Experience reuse | Page action memory across sessions | Process-level experience across sibling nodes |
| Pre-task grounding | None | Web probe (how information is organized) |

**JARVIS relevance**: current JARVIS dispatch is flat fan-out (parallel subagent calls, chief-of-staff aggregation). WebSwarm's recursive delegation pattern is the architecture to evaluate for research tasks requiring both deep vertical drilling and broad horizontal coverage in a single dispatch. The web probe mechanism maps to the "scope before you dig" practice already used informally in research workflows.

## Related

- [[jarvis]] — entity that would deploy this pattern in web-retrieval dispatch
- [[auctus-systems-and-ops]] — research-agent deliverables (mercedes/bmw/ford) face the depth-vs-width tradeoff this concept addresses
- [[runtime-agent-adaptation]] — sister axis (mid-run config reconfiguration vs mid-run exploration strategy)
- [[conversational-memory]] — sister axis (memory representation; page action memory is a domain-specific instantiation)
- [[2026-06-17-branch-and-browse-efficient-and-controllable-web-exploration]] — founding source (single-agent tree-structured exploration)
- [[2026-07-10-webswarm-recursive-multi-agent-orchestration-for-deep-and-wi]] — second source (recursive multi-agent delegation)
