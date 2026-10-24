---
title: Graph Engineering
type: concept
created: 2026-08-24
last_updated: 2026-08-24
sources: [2026-08-24-graph-engineering-in-the-era-of-llm-agents-from-individual-i, 2026-10-23-rocketagent-a-long-horizon-engineering-agent-for-multidiscip]
tags: [multi-agent, graph, system-design, orchestration]
status: stub
last_updated: 2026-10-23
---

# Graph Engineering

Emerging paradigm for next-generation LLM agent systems. Proposes explicit, dynamic, evolving graph structures as the organizing primitive for complex multi-agent work — representing tasks, agents, and system states in a unified graph substrate.

## What it is

The fifth engineering paradigm for LLM agents, following:
1. **Prompt Engineering** — elicit model capabilities
2. **Context Engineering** — manage information access
3. **Harness Engineering** — organize external tools and resources
4. **Loop Engineering** — continual reflection and self-improvement

Graph Engineering differs from all four predecessors: they optimize individual interactions or agent-level behavior. Graph Engineering operates at the **system level** — constructing explicit, dynamic, evolving graph structures that represent tasks, agents, and system states. These abstractions provide a unified foundation for organizing complex objectives, orchestrating heterogeneous agents, modeling system dynamics, and enabling scalable agent evolution.

## The architectural argument

Individual agents, no matter how capable, face a fundamental limit when tasks require: heterogeneous expertise, interdependent subtasks, parallel execution, independent verification, and persistent state. Augmenting one agent's capabilities or context cannot resolve this architectural mismatch — the problem is structural, not capacity-related. The fix is to distribute intelligence across specialized agents and coordinate them at the system level ([[system-intelligence]]).

## Why graphs

Graph topology captures the relational structure that flat orchestration lists miss: task dependencies, agent specialization roles, data flow constraints, verification chains, and system state transitions are all naturally graph-structured. An explicit graph representation makes these relations inspectable, dynamically updatable, and formally manipulable.

## RocketAgent: provenance-aware KG in engineering domain (2026-10-23)

Concrete instantiation of a graph substrate in a non-LLM-agent domain. RocketAgent's provenance-aware knowledge graph tracks which analysis outputs depended on which design parameters, enabling the system to invalidate stale results when an upstream parameter is revised. This is a narrower use than the Graph Engineering paradigm's full proposal (the KG here handles method selection + dependency tracking, not full task/agent/state unification), but it validates the core claim: explicit relational structure enables inspectable, formally manipulable coordination at the system level. (arXiv:2610.06044, abstract only)

See [[rocketagent]], [[hierarchical-planning]].

## Connections

- [[jarvis]] — founding entity; the four prior paradigms describe JARVIS's current dispatch model; Graph Engineering is the system-level upgrade thesis
- [[auctus-systems-and-ops]] — Auctus multi-agent client deliverables approaching the complexity threshold (heterogeneous expertise + parallel execution + verification chains) are the natural application domain
- [[system-intelligence]] — the capability Graph Engineering is designed to achieve
- [[dual-helix-governance]] — 3-track Knowledge/Behavior/Skills is an instance of System Intelligence without the explicit graph primitive; Graph Engineering generalizes it
- [[agentic-evaluation]] — four-paradigm taxonomy contextualizes the evaluation cluster; the architectural limit claim grounds why system-level evaluation dimensions matter
