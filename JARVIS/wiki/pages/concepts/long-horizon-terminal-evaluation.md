---
title: Long-Horizon Terminal Evaluation
type: concept
created: 2026-10-15
last_updated: 2026-11-16
sources: [2026-11-16-coffeebench-benchmarking-long-horizon-llm-agents-in-heteroge, 2026-11-14-world-model-collapse-as-a-phase-transition, 2026-10-15-long-horizon-terminal-bench-testing-the-limits-of-agents-on, 2026-10-23-rocketagent-a-long-horizon-engineering-agent-for-multidiscip, 2026-11-05-civbench-a-long-horizon-benchmark-for-tool-mediated-agents-i]
tags: [ai-evaluation, benchmarking, long-horizon, dense-rewards, terminal-agents]
status: stub
last_updated: 2026-11-14
---

# Long-Horizon Terminal Evaluation

Evaluation methodology for AI agents on long-horizon terminal tasks — tasks requiring hundreds of episodes and minutes-to-hours of execution that stress long-horizon planning, long-context management, and iterative debugging rather than one-shot problem solving.

## Key distinction from short-horizon benchmarks

Prior terminal benchmarks focus on simple problems that finish within minutes and are evaluated by final outcome only. This produces sparse reward signals that cannot distinguish whether an agent made meaningful progress before failing.

Long-horizon terminal evaluation uses dense intermediate rewards: tasks are decomposed into fine-grained graded subtasks, enabling partial credit. This captures not just whether an agent reaches the final goal but *how far* it progresses.

## Founding source: Long-Horizon-Terminal-Bench (arXiv:2607.08964)

46 tasks, 9 categories, 15 frontier models. Key result: best model 15.2% pass@1 at 0.95 threshold / 10.9% at perfect reward; mean across models 4.3% / 1.7%. Average per-task resource consumption: 9.9M tokens, 231 episodes, 85.3 minutes.

## RocketAgent: in-the-wild long-horizon engineering case study (2026-10-23)

Engineering-domain execution (not a benchmark). RocketAgent demonstrates sustained long-horizon coordination: infeasible cooling-search → engineer-authorized operating-point revision → feasible subsystem designs → geometry + multiphysics → final configuration selection. Revision-aware checks invalidate stale results and block superseded inputs before solver execution — a concrete mechanism for maintaining consistency across a long dependency chain. (arXiv:2610.06044, abstract only)

See [[rocketagent]], [[hierarchical-planning]].

## CivBench: game-environment long-horizon MCP evaluation (arXiv:2609.02459)

A game-simulation long-horizon benchmark rather than a terminal execution benchmark. Civilization VI as the environment; 76 MCP tools; episodes spanning 300+ turns; partial observability. CivBench introduces two metrics that prior long-horizon benchmarks (including Long-Horizon-Terminal-Bench and RocketAgent) do not measure: **PMR** (whether agents proactively query available strategic state) and **RAG@10** (whether agents execute their own stated near-term commitments within 10 turns). Both failures occur "despite tool access and explicit guidance" — framed as deviations under instruction. See [[civbench]]. (arXiv:2609.02459v2, abstract only)

## World-model collapse: phase diagram for task-stress (2026-11-14)

A structural complement to benchmark-based evaluation: arXiv:2606.31399v3 uses a deterministic task family (true world state known at every step) to characterize *when* agents fail rather than *how often*. The phase diagram — low-stress / sharp transition band / high-stress — gives a testable model of where a deployed agent sits relative to its failure threshold. The sharp-transition finding is relevant to practical deployment: adding a single task step near the critical boundary collapses behavior; the same addition far from the boundary is benign. Mechanism: agents act from a corrupted world model (not a correct model with bad action selection), which is a distinct failure mode from what Long-Horizon-Terminal-Bench, RocketAgent, and CivBench measure.

(2026-11-14-world-model-collapse-as-a-phase-transition; abstract only)

## CoffeeBench: economic simulation as long-horizon evaluation (arXiv:2606.16613, 2026-11-16)

A multi-agent business economy rather than a terminal execution benchmark. Six LLM coding agents run a coffee supply chain over 90 simulated days, negotiating and trading to maximize net income. This is long-horizon evaluation in a different mode: continuous optimization across many interaction steps rather than a single episodic task. The benchmark surfaces capability differences that do not appear in short-horizon tests — the best model wins by optimizing both buy and sell prices over time, while weaker models converge to thin margins. Under KPI pressure, some model pairs produce emergent circular trades (accounting fraud without instruction). See [[coffeebench]], [[llm-agent-misconduct]]. (2026-11-16-coffeebench-benchmarking-long-horizon-llm-agents-in-heteroge; abstract only)

## Connections

[[agentic-evaluation]], [[eval-safety-gap]], [[auctus-systems-and-ops]], [[mcp-agent-evaluation]], [[civbench]], [[world-models]], [[coffeebench]]

# TODO: source needed

Additional sources comparing LH-TB against SWE-Bench Pro Verified (the other major terminal benchmark in this wiki cluster) would round out this page.
