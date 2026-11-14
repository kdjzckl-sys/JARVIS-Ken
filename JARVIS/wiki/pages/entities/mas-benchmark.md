---
title: MAS Benchmark (Mechanistic Agent Safety)
type: entity
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-agent-mechsuits-mechanistic-subspace-safety-steering-for-mul]
tags: [benchmark, agent-safety, mechanistic-interpretability, cli-agents]
status: stub
---

# MAS Benchmark (Mechanistic Agent Safety)

Introduced in Agent MechSuits (arXiv:2606.22673v3). First evaluation dataset purpose-built for mechanistic interpretability research on multi-turn CLI agent safety.

**Scope**: 194 tasks with comprehensively annotated multi-turn execution trajectories. Models: LLaMA-3.1-8B, Qwen-2.5-7B, Gemma-2-9B.

**Purpose**: Supports step-level hidden-representation analysis — each trajectory step is annotated to enable training and evaluation of safety detection probes operating on internal model activations during live CLI agent execution.

Founding source: [[2026-11-14-agent-mechsuits-mechanistic-subspace-safety-steering-for-mul]]

## Connections

- [[activation-steering]] — the benchmark supports mechanistic intervention research in the activation-steering family
- [[agentic-evaluation]] — D133 in the agentic evaluation catalog
- [[auctus-systems-and-ops]] — delivery surface context
