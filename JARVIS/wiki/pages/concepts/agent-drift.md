---
title: Agent Drift
type: concept
created: 2026-11-11
last_updated: 2026-11-11
sources: [2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents]
tags: [coding-agents, activation-steering, agent-behavior, agentic-evaluation]
status: stub
---

# Agent Drift

Degradation of agent behavior over long trajectories. Coined in TACT (arXiv:2605.05980v3). Two failure modes:

- **Overthinking**: the agent repeatedly reasons over information it already has, without acquiring new evidence.
- **Overacting**: the agent issues tool calls without integrating recent observations — producing actions not grounded in updated state.

Both failure modes have a mechanistic footprint: hidden states for overthinking, overacting, and calibrated steps separate linearly along **drift axes** in the residual stream (AUC ≈ 0.9). This makes agent drift a steerable direction, not merely a behavioral label.

## TACT intervention

TACT (Think-Act Calibration via activation Steering) projects each step's activation onto the drift axes at test time and pulls drifted activations back toward the calibrated region. No retraining required. Improves resolve rate and cuts steps-to-resolve on SWE-bench Verified, Terminal-Bench 2.0, and CLAW-Eval.

## Connections

- [[auctus-systems-and-ops]] — Auctus multi-agent coding deliverables are exposed to this failure mode over long client workflows.
- [[jarvis]] — JARVIS fleet agents operate over long trajectories; drift is a live risk.
- [[activation-steering]] — the mechanism TACT uses to correct drift; founding axis for agent-trajectory calibration.
- [[2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents]] — founding source.
- [[agentic-evaluation]] — D132 in evaluation dimension hierarchy.
