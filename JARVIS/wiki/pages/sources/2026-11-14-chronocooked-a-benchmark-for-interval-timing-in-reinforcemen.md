---
title: "Chronocooked: A Benchmark for Interval Timing in Reinforcement Learning Agents"
type: source
created: 2026-11-14
last_updated: 2026-11-14
sources: []
raw: raw/web/2026-11-14-chronocooked-a-benchmark-for-interval-timing-in-reinforcemen.md
source_id: 2026-11-14-chronocooked-a-benchmark-for-interval-timing-in-reinforcemen
author: unknown
published: 2026 (arXiv:2608.16666)
url: https://arxiv.org/abs/2608.16666
tags: [reinforcement-learning, interval-timing, time-perception, benchmark, cognitive-science, hri]
status: stub
---

# Chronocooked: A Benchmark for Interval Timing in Reinforcement Learning Agents

arXiv:2608.16666 (cs.AI). Abstract only.

## Summary

Chronocooked is an RL benchmark environment for the systematic study of **interval timing** in reinforcement learning agents. Interval timing — the ability to measure and respond to durations on the scale of seconds to minutes — is considered an important aspect of human cognition, and as artificial agents increasingly function alongside humans, their timing abilities become a relevant design consideration (particularly for human-robot interaction).

The benchmark frames timing tasks as cooking scenarios (inspired by psychology literature on interval timing), with evaluation metrics covering task performance, human-likeness of timing, and scalability. Baselines are reported for three model architectures: a non-recurrent CNN, a recurrent LSTM, and a biologically inspired recurrent model (CTRNN — Continuous-Time Recurrent Neural Network).

## Key claims

- **load-bearing**: Both recurrent models (LSTM and CTRNN) with sufficient memory "successfully performed the timing tasks, exhibited temporal control in the Fixed Interval (FI) task, and qualitatively reproduced human-like psychometric curves in the Temporal Bisection task. However, no quantitative evidence of human-like timing behavior was found."
- The CNN model "showed limited ability to perform the basic timing tasks" — non-recurrent architectures lack the temporal integration capacity required.
- Motivated application: "A systematic study of interval timing in artificial agents may offer complementary perspectives for improving task performance in fields like human-robot interactions (HRI), while also contributing to broader research on time perception."
- Research in this area "remains limited and scattered" prior to this benchmark.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #148; timing-aware agent design is relevant to any Auctus deployment where agents must coordinate with human-paced workflows (waiting for confirmation, respecting response windows, synchronizing with human-operated processes); the recurrent-required finding is a design constraint: agents in time-sensitive human-coordination loops must use recurrent or memory-equipped architectures, not CNN/feedforward-only
- [[jarvis]] — JARVIS fleet relevance: paper #223 in JARVIS cluster; interval timing as a capability dimension for RL agents in human-adjacent environments; relevant when evaluating whether a JARVIS subagent can reliably wait, pace, or synchronize within human timescales
- [[agentic-evaluation]] — D134; Chronocooked extends the agentic evaluation cluster with the first benchmark for temporal perception in RL agents; uses psychology-grounded tasks (Fixed Interval, Temporal Bisection) as evaluation stimuli
- [[chronocooked]] — the benchmark itself; founding source
- [[interval-timing-rl]] — founding source for this concept; establishes that recurrent memory is necessary for interval timing in RL agents
