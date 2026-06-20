---
title: "CRAX: Fast Safe Reinforcement Learning Benchmarking"
source: "https://arxiv.org/abs/2606.20376"
author:
published:
created: 2026-06-19
description:
tags:
  - "clippings"
  - "auto-feed"
---

## CRAX: Fast Safe Reinforcement Learning Benchmarking

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2606.20376_

arXiv:2606.20376v1 Announce Type: cross 
Abstract: Safety is a core concern for deploying reinforcement learning (RL) agents in real-world domains such as robotics and autonomous driving. While benchmarks have been central to progress in RL, existing safety benchmarks with high-fidelity 3D physics remain computationally slow, limiting large-scale experimentation and rapid prototyping. To address this gap, we propose CRAX (Constrained RL Accelerated with JAX). Built on top of the MuJoCo XLA (MJX) physics engine with realistic 3D dynamics, CRAX leverages vectorized operations and hardware acceleration, yielding up to ~100x speedups over comparable CPU-based safety benchmarks. The benchmark features six environment suites and three agent-specific tasks, each spanning three difficulty levels. Evaluating six popular safe RL methods shows that no single approach dominates across all tasks, and reveals the trade-offs between performance and safety. We find that curriculum learning across difficulty levels and safety transfer can improve performance over direct training in harder settings.
