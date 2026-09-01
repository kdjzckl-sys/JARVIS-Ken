---
title: MCP Agent Evaluation
type: concept
created: 2026-09-01
last_updated: 2026-09-01
sources: [2026-09-01-dynamicmcpbench-a-trace-grounded-effect-scored-benchmark-for]
tags: [mcp, agentic-evaluation, benchmarking, tool-use]
status: stub
---

# MCP Agent Evaluation

Evaluation methodology for LLM agents operating over Model Context Protocol (MCP) servers. The core problem: standard benchmarks score final answers or fixed ground-truth tool lists, both of which are unreliable once the underlying MCP server data is live and stateful — a correct answer can be reached via a wrong state change, and a ground-truth tool list can become obsolete as servers update.

## Effect-checkpoint scoring (DynamicMCPBench)

The alternative proposed in arXiv:2607.20531: capture a successful trajectory, distill it into **path-agnostic effect checkpoints** (assertions about real-world state after the action sequence), and score agents on whether they reproduce those effects — not on the final answer or the specific tool sequence used.

Key empirical findings from a 24-model / 121-server / 750-task scale run:

- Strongest agents solve only ~50% of tasks under pass³ scoring (all three independent attempts must pass).
- 31% of tasks are solved by no model — a hard-floor capability gap, not a distribution issue.
- **Tool-chain-length collapse**: accuracy drops from 39% (shortest chains) to 13% (longest chains). Length is the primary difficulty driver.
- Human validation: chance-corrected agreement κ = 0.76, confirming the automatic scoring is reliable.

## Applied constraints for JARVIS and Auctus

- Any JARVIS dispatch requiring 4+ sequential MCP tool calls operates in the regime where no current model exceeds 13% success without error. Human-in-loop checkpointing or chain-shortening (breaking into sub-tasks) is a design requirement, not an optimization.
- For Auctus client builds deploying MCP-grounded agents, tool-chain depth is a deliverable-risk variable that must be measured at scope definition — not at QA time. See [[auctus-systems-and-ops]] Auctus delivery checklist surface #41.

## Related

- [[agentic-evaluation]] — D50 in the evaluation hierarchy; founding source arXiv:2607.20531
- [[eval-safety-gap]] — fixed-tool-list scoring / final-answer scoring = proxy; effect reproduction = target; fourteenth proxy-target divergence instance
- [[jarvis]] — JARVIS MCP stack is directly subject to the tool-chain-length collapse finding
- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #41
