---
title: BFCL (Berkeley Function Calling Leaderboard)
type: entity
created: 2026-10-23
last_updated: 2026-10-23
sources: [2026-10-23-interface-induced-trajectory-censoring]
tags: [benchmark, function-calling, tool-use, evaluation, leaderboard]
status: stub
---

# BFCL (Berkeley Function Calling Leaderboard)

A benchmark and leaderboard for evaluating LLM function-calling (tool-use) ability, run by UC Berkeley. Tests models' ability to produce correctly formatted tool calls across a range of task types, including simple Python function calls, multi-turn interactions, and complex nested calls. Scores are computed by an official scorer run against a serving stack.

**Version in this wiki**: BFCL v4, used in arXiv:2609.03966 ([[2026-10-23-interface-induced-trajectory-censoring]]).

## Relevance to JARVIS

The [[interface-induced-trajectory-censoring]] finding was demonstrated on BFCL v4 subsets. The paper showed scores could move from 0.00 to 0.96 (simple_python) by changing only the serving adapter — the BFCL score is a property of the model-interface configuration, not the model alone. BFCL scores from external leaderboards should carry the serving-stack configuration as metadata before being treated as model-capability facts.

## Sources

- [[2026-10-23-interface-induced-trajectory-censoring]] — founding source; BFCL v4 subsets used as primary evaluation surface

## Related

- [[interface-induced-trajectory-censoring]] — core concept; BFCL scores as the measurement surface
- [[mcp-agent-evaluation]] — adjacent benchmark work (DynamicMCPBench, MCPAgentBench)
- [[agentic-evaluation]] — broader evaluation dimensions catalog
- [[jarvis]] — JARVIS tool-use stack subject to the same censoring mechanism
