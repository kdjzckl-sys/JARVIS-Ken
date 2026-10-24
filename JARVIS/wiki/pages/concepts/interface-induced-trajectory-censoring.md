---
title: Interface-Induced Trajectory Censoring
type: concept
created: 2026-10-23
last_updated: 2026-10-23
sources: [2026-10-23-interface-induced-trajectory-censoring]
tags: [tool-use, agentic-evaluation, serving-stack, function-calling, harness, bfcl]
status: stub
---

# Interface-Induced Trajectory Censoring

The phenomenon where a tool-use serving stack reports zero (or severely reduced) tool calls even though the model is producing valid call-shaped payloads. The model is not broken; the serving adapter or parser silently drops the emissions. Named and studied in arXiv:2609.03966 ([[2026-10-23-interface-induced-trajectory-censoring]]).

Distinct from:
- **[[harness-induced-belief-divergence]]** (the harness shapes what the agent *believes* about world state) — censoring is about what the *evaluation stack registers*, not the agent's internal model.
- **[[execution-alignment-failure]]** (reasoning decoupled from tool feedback) — censoring is a measurement-layer failure, not a reasoning-layer failure.

## Core mechanism

Two serving-stack components can each censor call emissions independently:
1. **Template** — the prompt format that shapes how the model encodes a tool call.
2. **Parser** — the component that extracts tool calls from the model's output.

A **template-parser factorial experiment** (arXiv:2609.03966) shows strong complementarity: neither component replacement alone recovers first-request parsing from a mismatch baseline; their joint replacement recovers 196/200 first-request parses. This means censoring diagnoses that fix only one layer are incomplete.

## Scaling behavior

Across five Qwen2.5-Coder checkpoints, **classifier-positive emissions increase with model size** — larger models produce *more* valid tool-call payloads — while a mismatched interface reports zero for all sizes. Interface-induced censoring gets worse as models improve: more capability is hidden, not revealed. A matched-interface Qwen3 scaling ladder shows few silent emissions through 8B, confirming the effect is interface-specific.

## Critical calibration: repair ≠ performance gain

In a preregistered, single-seed, 150-step 7B LoRA experiment, changing only the registered parser in verl increased tool executions from 10 to 16,844. But neither a programmatic-feedback evaluation nor a native function-calling evaluation detected a held-out task-success improvement from repair, and rescue counts did not increase. **Interface repair restores tool-mediated experience without a detected performance gain in this setting.** The causal path from conformance to task success requires investigation beyond interface repair alone.

## JARVIS / Auctus application

- Any JARVIS dispatch or Auctus client build that infers agent capability from tool-call counts is measuring through a serving stack. A low call count is not evidence of low model capability — it is first evidence of interface mismatch until ruled out.
- Layer-wise observability is the mitigation: log model emissions (raw output) separately from registered calls, and compare. A gap between the two is direct evidence of censoring.
- Benchmark scores from external evaluations (e.g., BFCL-style leaderboards) should always carry the model-interface configuration as metadata — the score is a property of the configuration, not the model alone.
- Auctus delivery surface #107: when scoping or QAing an Auctus client deployment that relies on tool-use agents, include a serving-conformance check (template + parser jointly) before attributing capability gaps to the model.

## Related

- [[harness-induced-belief-divergence]] — sibling harness-layer failure mode; the trio with [[execution-alignment-failure]] covers: what the agent *does* (execution-alignment), what it *anticipates* (belief-divergence), and what the *evaluation stack registers* (censoring)
- [[execution-alignment-failure]] — reasoning decoupled from tool feedback; complementary axis
- [[mcp-agent-evaluation]] — MCP-specific evaluation; censoring applies to any serving stack including MCP adapters
- [[eval-safety-gap]] — proxy-target divergence: call-count score (proxy) vs. model emission (target); censoring is a new instance
- [[agentic-evaluation]] — D99 in the evaluation dimensions catalog
- [[bfcl-benchmark]] — primary evaluation surface for this paper (BFCL v4)
- [[jarvis]] — JARVIS tool-use stack subject to this failure mode
- [[auctus-systems-and-ops]] — Auctus delivery surface #107; serving-conformance check required at QA
