---
title: LLM Serving Simulation
type: concept
created: 2026-08-26
last_updated: 2026-08-26
sources: [2026-08-26-simthesizer-an-agent-driven-simulation-framework-for-llm-ser]
tags: [llm-serving, simulation, infrastructure, agent-driven-development]
status: stub
---

# LLM Serving Simulation

System-level simulation of LLM serving systems (GPU scheduling, prefill/decode disaggregation, KV-cache management, batching, agentic workflow routing). Used to explore the design space of serving systems where real deployments are costly or infeasible.

## The development-gap problem

Modern LLM serving mechanisms evolve faster than human-driven simulator development can track. Each new mechanism (disaggregated serving, agentic workflows, speculative decoding) currently requires an invasive rewrite of the monolithic simulation pipeline existing simulators assume — leaving a widening gap between deployed serving systems and the simulators that model them.

## Agent-driven development (Borg approach)

Founding source arXiv:2608.24650 proposes closing this gap via *agent-driven simulator development*: a composable infrastructure expressing the full serving workflow as a dynamic graph, plus a harnessed Synthesizer coding agent that takes natural-language feature requests and evolves the shared simulator rather than building a new one per feature.

Result: 2.51% throughput error (vs. 6.03% for prior-simulator extensions), up to 284.96× faster simulation.

## Relevance to JARVIS / Auctus

The agent-driven development methodology is a generalizable pattern: a harnessed coding agent + formal composable abstraction + guardrails + fidelity validation → one evolving artifact instead of per-feature rewrites. The same loop could apply to other rapidly evolving simulation or tooling domains Auctus clients operate in.

# TODO: source needed for broader LLM serving literature beyond Borg abstract

## Connections

- [[jarvis]] — infrastructure context; JARVIS depends on LLM serving
- [[auctus-systems-and-ops]] — AI infrastructure consulting
- [[borg-simulator]] — primary implementation of this domain

## Sources

- [[2026-08-26-simthesizer-an-agent-driven-simulation-framework-for-llm-ser]] — founding source (abstract only)
