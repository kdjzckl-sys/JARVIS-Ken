---
title: "ChronoAgentic: A Code-based Multi-Agent World Simulator for Physically Grounded Simulation Construction"
type: source
created: 2026-08-21
last_updated: 2026-08-21
sources: []
raw: raw/web/2026-08-21-chronoagentic-a-code-based-multi-agent-world-simulator-for-p.md
source_id: 2026-08-21-chronoagentic-a-code-based-multi-agent-world-simulator-for-p
author: unknown
published: 2025-05
url: https://arxiv.org/abs/2605.14398
tags: [multi-agent, world-models, physics-simulation, agentic-evaluation]
status: draft
---

# ChronoAgentic: A Code-based Multi-Agent World Simulator for Physically Grounded Simulation Construction

arXiv:2605.14398v3 (cs.AI). Auto-clipped 2026-08-21. URL: https://arxiv.org/abs/2605.14398. Abstract only — full paper not clipped.

## Summary

ChronoAgentic is a multi-agent framework that constructs world models as executable simulation code rather than latent video rollouts. The central claim: video-based world models infer dynamics in latent states and enforce no explicit physical constraints — contacts drift, shapes distort, motion loses consistency. Code-based simulation grounds dynamics in a physics engine (PyChrono) with deterministic constraint satisfaction.

Four-agent construction loop:
1. **Plan agent** — converts a natural-language prompt into a structured scene plan (user-inspectable and approvable before execution)
2. **Code agent** — implements the plan as an executable PyChrono program, grounded in a curated skill library, a generative 3D asset pipeline, and retrieval over the simulator source
3. **Visual-analysis agent** — describes the rendered rollout after execution
4. **Review agent** — evaluates execution evidence (visual description + deterministic physics trajectory anomaly checks); the code agent then iteratively repairs the program until it satisfies plan objectives and physical constraints

## Key claims

- **load-bearing**: "ChronoAgentic satisfies the benchmark's full correctness criterion—semantic adherence and physical correctness judged jointly—on 82.5% of demos, against 52.5% for the strongest of ten text-to-video models, scored under the same criterion on their officially released benchmark videos." — 80 demos from [[phyworldbench]], 30 percentage-point advantage.
- The construction loop extends to interactive use, including a live ROS (Robot Operating System) driving environment in a generated city.
- Physics anomaly checks are deterministic, not LLM-judged — trajectory scanning is a hard verification layer that text-to-video models structurally cannot match.

## Connections

- [[auctus-systems-and-ops]] — multi-agent cluster paper #90; D34 in [[agentic-evaluation]]; deterministic physics verification layer as an Auctus delivery checklist pattern (surface #22)
- [[jarvis]] — multi-agent cluster; the plan→code→execute→analyze→review→repair loop is a design pattern for JARVIS iterative agentic workflows with hard verification oracles
- [[agentic-evaluation]] — D34 (physically grounded code-based world model evaluation; joint semantic+physical correctness criterion on [[phyworldbench]])
- [[phyworldbench]] — the benchmark entity; 80 demos; joint correctness criterion (semantic adherence + physical correctness)
- [[code-based-world-models]] — the paradigm this paper instantiates; executable simulation vs. latent video
