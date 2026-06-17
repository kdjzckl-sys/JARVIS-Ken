---
title: LLM Web Agents
type: concept
created: 2026-06-17
last_updated: 2026-06-17
sources: [2026-06-17-branch-and-browse-efficient-and-controllable-web-exploration]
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

## Related

- [[jarvis]] — entity that would deploy this pattern in web-retrieval dispatch
- [[runtime-agent-adaptation]] — sister axis (mid-run config reconfiguration vs mid-run exploration strategy)
- [[conversational-memory]] — sister axis (memory representation; page action memory is a domain-specific instantiation)
- [[2026-06-17-branch-and-browse-efficient-and-controllable-web-exploration]] — founding source
