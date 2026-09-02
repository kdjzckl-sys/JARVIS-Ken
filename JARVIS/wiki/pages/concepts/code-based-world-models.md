---
title: Code-Based World Models
type: concept
created: 2026-08-21
last_updated: 2026-09-02
sources: [2026-08-21-chronoagentic-a-code-based-multi-agent-world-simulator-for-p, 2026-09-02-h3-world-turning-language-understanding-into-world-control]
tags: [world-models, physics-simulation, multi-agent, agentic-evaluation]
status: stub
---

# Code-Based World Models

Paradigm of constructing world models as executable physics simulation code rather than latent video rollouts. Founding source: ChronoAgentic (arXiv:2605.14398, paper #90 in JARVIS multi-agent cluster).

**Core claim**: video-based world models infer dynamics in a latent space and enforce no explicit physical constraints — contacts drift, shapes distort, motion loses consistency under scrutiny. Executable simulation code (ChronoAgentic uses PyChrono) grounds dynamics in deterministic constraint satisfaction.

**Empirical result on [[phyworldbench]]**: 82.5% joint semantic+physical correctness (ChronoAgentic) vs. 52.5% for the strongest of ten text-to-video models — a 30 percentage-point advantage on 80 demos.

**Design pattern**: the construction loop (plan → code → execute → analyze → review → repair) uses deterministic physics trajectory anomaly checks as a hard verification oracle. This is distinct from LLM-judge evaluation: physics constraints are formally checkable, not opinion-rated.

The plan-before-execute structure also makes the world model human-inspectable at the plan stage, before compute is committed to execution.

## Contrasting paradigm: [[language-video-world-control]]

H3-World (arXiv:2609.01560, paper #121, Auctus surface #47) represents the alternative approach: latent-video world models controlled via language through temporal attention routing. The two paradigms serve different priorities:

| Axis | Code-Based | Language-Video |
|---|---|---|
| Representation | Executable physics simulation | Latent video rollouts |
| Correctness | Formal physics oracle, 82.5% joint correctness | No formal oracle |
| Generalization | Depends on code generation quality | Demonstrated on unseen scenarios |
| Adaptation cost | N/A (inference-time generation) | 0.199% trainable params, 8K samples |

## Connections

- [[auctus-systems-and-ops]] — paper #90 in JARVIS multi-agent cluster; D34 in [[agentic-evaluation]]; deterministic verification layer as a delivery-checklist design pattern
- [[jarvis]] — construction-loop architecture (plan→code→execute→analyze→review→repair) as a template for JARVIS iterative agentic workflows with hard verification oracles
- [[phyworldbench]] — the benchmark this approach is evaluated on
- [[agentic-evaluation]] — D34; new evaluation axis (physically grounded code-based world model quality)
- [[neuro-symbolic-planning]] — adjacent: code-based simulation combines a symbolic physics engine with a neural language model; shares the symbol-groundedness thesis but evaluates different capabilities (physical simulation quality vs. constrained route planning)
- [[containment-verification]] — design-pattern neighbor: both rely on formal/deterministic verification layers rather than learned proxies to certify agent output
- [[language-video-world-control]] — contrasting paradigm; H3-World founding source; latent-video vs. executable simulation (2 sources)
