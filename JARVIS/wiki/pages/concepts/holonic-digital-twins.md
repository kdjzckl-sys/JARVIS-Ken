---
title: Holonic Digital Twins
type: concept
created: 2026-08-07
last_updated: 2026-08-07
sources: [2026-08-07-from-passive-mirrors-to-active-agents-holonic-digital-twins]
tags: [physical-ai, digital-twins, active-inference, multi-agent, embodied-ai]
status: stub
---

# Holonic Digital Twins

A holonic digital twin (HDT) is an agentic model of a physical asset — robot, vehicle, building system, sensor node — that *actively reasons* about its environment rather than passively mirroring physical state. HDT-Net is the networked version: a distributed system of cooperating HDTs delivering real-time physical AI inference.

Founding source: arXiv:2608.06227 ([[2026-08-07-from-passive-mirrors-to-active-agents-holonic-digital-twins]]).

## What distinguishes HDT from a passive digital twin

Passive digital twins mirror sensor data from a physical asset for monitoring and simulation. An HDT adds:

1. **Hierarchical autonomy**: spans physical agent + network edge; reasons locally without waiting for a central coordinator.
2. **Active inference loop**: minimizes expected free energy rather than maintaining a replica state — see [[active-inference]].
3. **Causal Markov blanket-scoped coordination**: each HDT coordinates only with neighbors its Markov blanket includes — not the full network.
4. **Category-theoretically sound belief transmission**: transmitted beliefs preserve semantic structure across heterogeneous agent types via category-theory-ensured mapping — makes inter-agent communication coherent even when representations are incompatible.
5. **IIT-grounded collective intelligence**: Integrated Information Theory quantifies when HDT cooperation produces collective intelligence above independent-operation sum.

## Why it enters the JARVIS wiki

The architectural primitives (active inference for perception-action-learning, Markov-blanket-scoped coordination, cognitive-value-gated belief transmission) have software-agent analogs. In a JARVIS dispatch context: active inference replaces reactive tool calls with a loop that decides what to transmit to other agents based on cognitive value to the receiver — not just completion of a subtask. The Markov blanket defines which JARVIS subagents need to share context on a given task, rather than broadcasting everything.

## TODO: source needed

Abstract only; no empirical results or implementation benchmarks in this clip. Full-paper read required before treating the IIT-quantified collective intelligence claim as actionable.

## Connections

- [[jarvis]] — software analog: cognitive-value-gated belief routing between JARVIS subagents
- [[auctus-systems-and-ops]] — physical-AI coordination patterns for sensor-integrated or embodied Auctus client builds
- [[active-inference]] — theoretical engine; HDT-Net is an Active Inference instantiation for physical systems
- [[markov-decision-processes]] — causal Markov blankets are MDP-adjacent; blanket determines coordination scope
- [[agi-architecture-comparison]] — Active Inference is one of the five AGI architecture paradigms; HDT-Net instantiates it in physical systems
