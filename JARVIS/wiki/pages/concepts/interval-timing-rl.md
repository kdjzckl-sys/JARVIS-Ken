---
title: Interval Timing in RL Agents
type: concept
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-chronocooked-a-benchmark-for-interval-timing-in-reinforcemen]
tags: [reinforcement-learning, interval-timing, time-perception, cognitive-science, recurrent-models]
status: stub
---

# Interval Timing in RL Agents

**Interval timing** is the ability to measure and respond to durations on the scale of seconds to minutes — a recognized component of human cognition and a prerequisite for natural human-robot coordination. The study of this ability in RL agents is nascent and previously scattered; the [[chronocooked]] benchmark (arXiv:2608.16666) provides the first systematic evaluation framework.

## Core finding (founding source)

**load-bearing**: Recurrent architectures (LSTM, CTRNN) with sufficient memory are necessary and sufficient for basic interval timing in RL; non-recurrent architectures (CNN) fail on basic timing tasks. Neither recurrent model achieves *quantitative* human-like timing behavior, though both reproduce psychometric curve shapes qualitatively (Temporal Bisection task).

## Design implication

Agents operating in human-coordination contexts (HRI, paced workflows, response-window-sensitive processes) require recurrent memory for timing. Feedforward-only architectures structurally cannot integrate temporal evidence across the intervals relevant to human interaction.

## Connections

- [[chronocooked]] — founding benchmark; establishes the evaluation tasks (Fixed Interval, Temporal Bisection) and baselines (CNN, LSTM, CTRNN)
- [[agentic-evaluation]] — D134; this concept adds a time-perception axis to the RL evaluation cluster
- [[auctus-systems-and-ops]] — Auctus delivery surface #148; design constraint for human-coordination agent builds
- [[jarvis]] — paper #223 in JARVIS cluster
