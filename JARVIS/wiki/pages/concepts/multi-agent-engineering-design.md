---
title: Multi-Agent Engineering Design
type: concept
created: 2026-09-12
last_updated: 2026-09-12
sources: [2026-09-12-a-lightweight-multi-agent-framework-for-automated-concrete-b, 2026-11-14-agentroom-concurrent-multi-agent-coding-in-a-crdt-backed-sha]
tags: [multi-agent, engineering-design, physics-constrained, regulatory-compliance, autogen]
status: stub
---

# Multi-Agent Engineering Design

Multi-agent LLM frameworks applied to physics-constrained engineering design tasks where standalone LLMs fail due to hallucination, numerical reasoning errors, and absence of domain physics integration.

## Core pattern: generation-validation-modification

Closed-loop architecture with specialized agents:
1. **Parameter generation** — propose design configuration
2. **Mechanics-based calculation** — compute physical properties (not delegated to the LLM)
3. **Target-interval evaluation** — check compliance against regulatory specification
4. **Deviation diagnosis** — identify which constraints are violated and why
5. **Rule-based modification** — adjust parameters per domain rules

The loop runs until compliance is achieved. The LLM orchestrates; domain physics is computed deterministically.

## Key empirical result

Founding source arXiv:2606.12040 (RC highway barrier design, AASHTO LRFD §13): MAF-DS-8B achieves 98.3% target-interval compliance vs. 11.7% for best standalone LLM (DS-32B). **load-bearing**: 8.4× compliance gap; smaller model in the MAF outperforms larger standalone model — architecture dominates scale.

## Why architecture dominates scale here

Regulatory engineering design has three properties that break standalone LLMs:
- Hard numerical constraints (not soft correctness)
- Physics that must be computed, not recalled
- Iterative correction requires diagnosing the specific failing constraint

A closed-loop framework with deterministic physics in the middle loop solves all three. The LLM handles language (parameter parsing, rule lookup, deviation narration); physics is not delegated.

## Auctus relevance

The generation-validation-modification pattern applies to any Auctus deliverable with explicit compliance requirements — not just structural engineering. Healthcare prior authorization (clinical criteria), RE compliance workflows (code sections), financial reporting (regulatory formulas) all have the same structure: LLM proposes, deterministic check validates, LLM modifies on failure.

## Axis 2: Concurrent coordination (AgentRoom)

Source: (2026-11-14-agentroom-concurrent-multi-agent-coding-in-a-crdt-backed-sha) arXiv:2608.23740v2.

Where the generation-validation-modification pattern is about *sequential specialization*, AgentRoom addresses *concurrent parallelism*. The key finding: **coordination, not parallelism or CRDT-merge, is the design choice that matters**. File-level claim/status/broadcast via MCP tools reduces task abandonment and run-to-run variance vs. a single agent; raw parallelism without coordination does not.

Existing multi-agent coding approaches fail because they either serialize agents through phase handoffs (losing parallelism) or pool independent samples without coordination (gaining parallelism but not reducing abandonment). AgentRoom's insight is that the coordination runtime — not the merge algorithm — is the differentiator.

## See also

- [[auctus-systems-and-ops]] — delivery context
- [[agentic-evaluation]] D59 — evaluation dimension
- [[code-based-world-models]] — adjacent paradigm (physics via executable code rather than calculation agents)
- [[uncertainty-aware-hybrid-evaluation]] — related pattern (AI surrogate + oracle hybrid for engineering)
- [[agentroom]] — the entity implementing the concurrent coordination axis
- [[mcp-agent-evaluation]] — MCP as the coordination medium
- [[repository-level-code-generation]] — test domain for concurrent coding agents
