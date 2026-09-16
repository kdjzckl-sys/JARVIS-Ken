---
title: "MCPAgentBench: A Real-world Task Benchmark for Evaluating LLM Agent MCP Tool Use"
type: source
created: 2026-09-15
last_updated: 2026-09-15
source_id: 2026-09-15-mcpagentbench-a-real-world-task-benchmark-for-evaluating-llm
raw: raw/web/2026-09-15-mcpagentbench-a-real-world-task-benchmark-for-evaluating-llm.md
sources: []
author: unknown
published: 2025-12
url: https://arxiv.org/abs/2512.24565
tags: [mcp, agentic-evaluation, tool-use, benchmarking]
status: draft
---

# MCPAgentBench: A Real-world Task Benchmark for Evaluating LLM Agent MCP Tool Use

arXiv:2512.24565 (cs.AI, December 2025). Abstract only. Paper #135 in JARVIS multi-agent cluster. D62 in [[agentic-evaluation]]. Auctus delivery surface #61. Twenty-second instance of [[eval-safety-gap]] proxy-target divergence.

## Summary

Prior MCP evaluation benchmarks have two documented structural weaknesses: (1) reliance on external live MCP services (fragile, non-reproducible, environmental noise contaminates agent scores) and (2) no difficulty-awareness (flat task sets that don't modulate what the agent must discriminate between). MCPAgentBench addresses both.

The benchmark constructs a dataset of authentic task definitions against **simulated** MCP tools (no external service dependency). Evaluation runs in a **dynamic sandbox environment** that presents each agent with a candidate tool list containing **distractors** — tools that are superficially plausible but should not be selected. This directly tests the agent's ability to:

- Select the correct tool from a candidate set that includes misleading alternatives
- Discriminate between similar tools under realistic task conditions

Metrics cover both **task completion rates** (the standard axis) and **execution efficiency** (a second axis DynamicMCPBench does not surface explicitly). Experiments on SoTA LLMs reveal "significant performance differences in handling complex, multi-step tool invocations."

Code: https://github.com/Brunestuker/MCPAgentBench.

## Key claims

- **load-bearing**: Existing MCP evaluation sets suffer from reliance on external MCP services and lack of difficulty awareness — two orthogonal structural weaknesses this benchmark corrects.
- Distractor tool lists operationalize difficulty awareness: the agent must actively discriminate, not merely invoke the first plausible match.
- Simulated tools remove external service noise, making the evaluation reproducible and controlled.
- SOTA LLMs show significant performance differences on complex multi-step tool invocations.
- Task completion rate and execution efficiency are separate evaluation axes; the benchmark measures both.

## Connections

- [[auctus-systems-and-ops]] — any Auctus multi-agent client build using MCP tool orchestration should be evaluated for tool selection quality under distractor conditions; execution efficiency is a cost variable; Auctus delivery surface #61
- [[mcp-agent-evaluation]] — second source; adds distractor-methodology and execution-efficiency axes alongside DynamicMCPBench's effect-checkpoint-scoring axis
- [[agentic-evaluation]] — D62 in the evaluation hierarchy
- [[eval-safety-gap]] — 22nd instance of proxy-target divergence: difficulty-unaware evaluation (proxy) vs. difficulty-calibrated distractor-tested evaluation (target)
- [[jarvis]] — JARVIS MCP stack is directly subject to the tool-selection-under-distractor and execution-efficiency findings
