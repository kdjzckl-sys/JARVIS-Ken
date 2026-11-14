---
title: Chronocooked
type: entity
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-chronocooked-a-benchmark-for-interval-timing-in-reinforcemen]
tags: [benchmark, reinforcement-learning, interval-timing, cognitive-science]
status: stub
---

# Chronocooked

RL benchmark environment for the systematic study of interval timing abilities in reinforcement learning agents (arXiv:2608.16666). Uses cooking scenarios inspired by psychology literature to operationalize timing tasks; two core tasks: **Fixed Interval (FI)** (temporal control) and **Temporal Bisection** (psychometric timing curves). Evaluation covers task performance, human-likeness of timing, and scalability.

Founding source: [[2026-11-14-chronocooked-a-benchmark-for-interval-timing-in-reinforcemen]]. D134 in [[agentic-evaluation]]. Auctus delivery surface #148. Paper #223 in JARVIS cluster.

## Key finding from baseline study

Recurrent models (LSTM, CTRNN) succeed on basic timing tasks and qualitatively reproduce human-like psychometric curves; CNN fails on basic tasks. No quantitative evidence of human-like timing behavior found in any model. See [[interval-timing-rl]].

## Connections

- [[agentic-evaluation]] — D134 in the benchmark cluster
- [[interval-timing-rl]] — the concept this benchmark operationalizes
- [[auctus-systems-and-ops]] — Auctus delivery surface #148
- [[jarvis]] — paper #223 in JARVIS cluster
