---
title: Agent Drift
type: concept
created: 2026-11-11
last_updated: 2026-11-14
sources: [2026-11-14-world-model-collapse-as-a-phase-transition, 2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents]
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

## Relationship to world-model collapse (2026-11-14)

Agent drift (this page, TACT) and world-model collapse (arXiv:2606.31399v3) are both long-horizon failure modes but are mechanistically distinct:

- Drift is **gradual** — overthinking/overacting accumulates incrementally across a trajectory. It is **steerable**: the failure signal lives as a linear direction in the residual stream (AUC ≈ 0.9), and TACT's activation steering can pull activations back toward the calibrated region without retraining.
- Collapse is **sharp** — behavior is nearly unchanged up to a critical task-parameter threshold, then collapses suddenly. It is **structural**: stronger models push the threshold later but do not eliminate the sharp transition. No steerable direction is identified.

Engineering implication: drift is a recoverable runtime failure; collapse is a deployment boundary problem — the fix is to stay below the critical threshold, not to correct during execution.

(2026-11-14-world-model-collapse-as-a-phase-transition)

## Connections

- [[auctus-systems-and-ops]] — Auctus multi-agent coding deliverables are exposed to this failure mode over long client workflows.
- [[jarvis]] — JARVIS fleet agents operate over long trajectories; drift is a live risk.
- [[activation-steering]] — the mechanism TACT uses to correct drift; founding axis for agent-trajectory calibration.
- [[world-models]] — world-model collapse is the sharp-transition counterpart to drift's gradual degradation.
- [[2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents]] — founding source.
- [[2026-11-14-world-model-collapse-as-a-phase-transition]] — structural counterpart; collapse mechanism.
- [[agentic-evaluation]] — D132 in evaluation dimension hierarchy.
