---
title: "Automata from Agent Traces: Failure and Next-Step Prediction"
type: source
created: 2026-11-14
last_updated: 2026-11-14
sources: []
raw: raw/web/2026-11-14-automata-from-agent-traces-failure-and-next-step-prediction.md
source_id: 2026-11-14-automata-from-agent-traces-failure-and-next-step-prediction
author: unknown
published: 2026 (arXiv:2608.23670v2)
url: https://arxiv.org/abs/2608.23670
tags: [ai-research, llm-agents, fsm, runtime-monitoring, agent-safety, harness, trace-analysis]
status: stub
---

# Automata from Agent Traces: Failure and Next-Step Prediction

arXiv:2608.23670v2 (cs.AI). Abstract only.

## Summary

LLM-based agents execute multi-step tasks, but their behavioral structure remains opaque: long unstructured traces resist the safety auditing and runtime monitoring that deployment requires. Existing approaches operate per-trace or success-only, missing the cross-run topology that links next-step and failure prediction.

The paper proposes collapsing an entire trace corpus into a single compact finite-state machine (FSM) as a **structural substrate** for the otherwise unpredictable behavior of LLM agents. Across twelve public datasets, the FSMs are small (7–43 states), replay held-out data at ≥0.997 fitness, build in milliseconds, and produce nearly identical topology across train/test splits.

The FSM substrate supports two prediction goals simultaneously:

1. **Next-step prediction**: FSM-state context outperforms Agent Workflow Memory (AWM) on every ground-truth-matched dataset.
2. **Failure prediction**: per-state behavioral features reach AUROC up to 0.94 on held-out data; an online monitor ranks failing runs above passing runs from a partial trace, enabling early stopping well before completion.

## Key claims

- **load-bearing**: "Behavioral topology thus appears shaped more by the deployment harness than by the LLM, providing a model-agnostic structural primitive for safety auditing and runtime monitoring." — FSM topology is predominantly a property of the harness, not the model, making these monitors portable across LLM upgrades.
- FSMs are compact (7–43 states) and fast to build (milliseconds from a trace corpus), making this a lightweight monitoring architecture.
- FSM-state context outperforms Agent Workflow Memory on every ground-truth-matched next-step prediction dataset.
- Per-state behavioral features enable early stopping from partial traces — a **prospective** failure signal, not just a post-hoc one.
- Twelve-dataset evaluation is unusually broad cross-domain evidence for a single architectural claim.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #153; FSM-based failure prediction is a lightweight, model-agnostic runtime monitor applicable to any Auctus-deployed agent workflow; cheap to deploy (milliseconds to build, 7–43 states, no model-internals access required)
- [[jarvis]] — JARVIS fleet relevance: FSM-based monitoring directly applicable to JARVIS overnight loops and subagent dispatch chains; harness-shaped topology means FSMs built from current traces remain valid across model upgrades; design rule: build FSMs from trace corpora before deploying any new JARVIS agent workflow to production
- [[agentic-evaluation]] — D139; FSM-state context as a next-step prediction primitive; failure prediction via per-state behavioral features; early stopping monitor
- [[agent-trace-fsm]] — founding source for this concept; compact FSM as a structural substrate for LLM agent behavior
- [[harness-induced-belief-divergence]] — adjacent: this paper extends the harness-shapes-behavior finding from belief state to full behavioral topology; FSM compactness is evidence that harness topology is both dominant and learnable
- [[runtime-agent-adaptation]] — adjacent: FSM-based monitoring is a runtime safety layer; together they form the monitoring + adaptation design space for deployed agents
