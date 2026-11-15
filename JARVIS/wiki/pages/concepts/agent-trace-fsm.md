---
title: Agent Trace FSM
type: concept
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-automata-from-agent-traces-failure-and-next-step-prediction]
tags: [llm-agents, runtime-monitoring, fsm, agent-safety, trace-analysis, harness]
status: stub
---

# Agent Trace FSM

The technique of collapsing an entire LLM agent trace corpus into a single compact finite-state machine (FSM) to serve as a structural substrate for runtime monitoring and behavior prediction.

**Founding source**: arXiv:2608.23670v2 (2026-11-14-automata-from-agent-traces-failure-and-next-step-prediction).

## Core properties

Across twelve public datasets:
- FSMs are compact: 7–43 states
- Replay held-out data at ≥0.997 fitness
- Topology is nearly identical across train/test splits
- Build in milliseconds from a trace corpus

## Two prediction applications

1. **Next-step prediction**: FSM-state context outperforms Agent Workflow Memory (AWM) on every ground-truth-matched dataset — the FSM captures behavioral patterns that AWM misses.
2. **Failure prediction**: per-state behavioral features reach AUROC up to 0.94; an online monitor can rank failing runs above passing runs from a partial trace, enabling early stopping before completion.

## Model-agnostic primitive

The founding paper's key finding: behavioral topology is shaped more by the deployment harness than by the LLM. This means:
- FSMs built from one model's traces are valid monitors for a different model running the same harness
- FSM monitors are portable across model upgrades within the same deployment harness
- This is a harness-side artifact, not a model-side artifact — it complements [[harness-induced-belief-divergence]]

## JARVIS relevance

JARVIS overnight loops and subagent dispatch chains produce trace corpora over repeated runs. FSM-based monitoring would:
1. Enable early stopping when a loop enters a known-failing state
2. Enable next-step prediction for dispatch coordination
3. Remain valid across model upgrades (harness-shaped, not model-shaped)

Design rule: build FSMs from trace corpora before deploying any new JARVIS agent workflow to production; the 7–43-state compactness means this is a cheap, interpretable addition to the monitoring stack.

## Related

- [[auctus-systems-and-ops]] — entity; FSM monitors are an Auctus-deliverable safety primitive for client agent deployments
- [[jarvis]] — entity; directly applicable to JARVIS fleet monitoring
- [[harness-induced-belief-divergence]] — concept; harness-shapes-behavior cluster; this FSM result is structural evidence in the same direction
- [[runtime-agent-adaptation]] — concept; FSM monitoring complements runtime adaptation — monitoring detects failures, adaptation responds to them
- [[agentic-evaluation]] — concept hub; D139
