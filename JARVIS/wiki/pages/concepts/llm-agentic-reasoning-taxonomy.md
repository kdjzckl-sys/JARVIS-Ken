---
title: LLM Agentic Reasoning Taxonomy
type: concept
created: 2026-10-02
last_updated: 2026-10-02
sources: [2026-10-02-llm-based-agentic-reasoning-frameworks-a-survey-from-methods]
tags: [multi-agent, taxonomy, agentic-frameworks, reasoning, survey]
status: stub
---

# LLM Agentic Reasoning Taxonomy

A three-level compositional taxonomy for categorizing LLM-based agentic reasoning frameworks, introduced by arXiv:2508.17692 (paper #156 in JARVIS cluster). Unified formal language covering the full design space of current agent architectures.

## The Three Levels

1. **Single-agent methods** — one LLM agent reasoning through a problem; includes chain-of-thought, tree-of-thought, ReAct, reflection, planning-with-tools. Core evaluation axis: reasoning quality, task completion, self-correction.

2. **Tool-based methods** — one or more agents augmented with external tool calls (APIs, code execution, retrieval, databases); includes RAG, code execution agents, MCP-based agents. Core evaluation axis: tool selection quality, execution efficiency, provenance integrity.

3. **Multi-agent methods** — multiple LLM agents interacting via communication protocols; includes debate, role-based decomposition, evolutionary systems, graph-structured coordination. Core evaluation axis: coordination correctness, emergent behavior, stability under joint action.

## Application Scenarios (per survey)

- Scientific discovery
- Healthcare
- Software engineering
- Society / economics
- General-purpose tasks

## Relevance to JARVIS and Auctus

- [[auctus-systems-and-ops]] clients receive deliverables at all three levels; the taxonomy makes the architecture choice explicit and auditable.
- [[jarvis]] fleet agents operate as single-agent (individual seats), tool-based (MCP-wired agents), and multi-agent (Chairman + rolls + maybach + worker layer); the taxonomy applies to fleet design.
- The evaluation-strategy divergence across levels is a direct instance of [[eval-safety-gap]]: single-agent metrics applied to a multi-agent system systematically undercount coordination failure modes.

## Related Concepts

[[agentic-evaluation]] — evaluation axes differ per taxonomy level; D-series entries in [[agentic-evaluation]] map onto the three-level structure.
[[graph-engineering]] — graph-structured multi-agent coordination is a subtype of Level 3.
[[multi-agent-debate]] — debate architectures are a Level 3 pattern.
[[containment-verification]] — safety stack must be applied at the level where failure occurs: tool-boundary failures (Level 2), coordination failures (Level 3).
[[eval-safety-gap]] — evaluation criteria appropriate for Level 1 are inadequate proxies for Level 2–3 system quality.

## TODO: source needed

Full paper text not in raw/; only abstract clipped. Expand this page once full text is available.
