---
title: "TACT: Mitigating Overthinking and Overacting in Coding Agents via Activation Steering"
type: source
created: 2026-11-11
last_updated: 2026-11-11
source_id: 2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents
author: unknown
published: 2026-05
url: https://arxiv.org/abs/2605.05980
raw: raw/web/2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents.md
tags: [coding-agents, activation-steering, agent-drift, swe-bench, terminal-bench, agentic-evaluation]
status: draft
---

# TACT: Mitigating Overthinking and Overacting in Coding Agents via Activation Steering

arXiv:2605.05980v3, cs.AI. Auto-clipped 2026-11-11.

Introduces TACT (Think-Act Calibration via activation Steering), a test-time intervention that detects and corrects agent drift in coding agents by operating on the residual stream before behavioral failure surfaces.

## Summary

Coding agents degrade over long trajectories — the authors call this *agent drift* — manifesting in two recurring failure modes:

- **Overthinking**: the agent repeatedly reasons over information it already has, spinning without new evidence
- **Overacting**: the agent issues tool calls without integrating recent observations or acquiring genuinely new evidence

TACT detects drift by labeling trajectory steps as overthinking, overacting, or calibrated, then examining hidden states. The two failure modes separate linearly from calibrated behavior along **drift axes** in the residual stream (AUC ≈ 0.9). At test time, each step's activation is projected onto these axes; drifted activations are pulled back toward the calibrated region.

## Key claims

- **load-bearing**: Hidden states for overthinking, overacting, and calibrated steps separate linearly along two drift axes in the residual stream (AUC ≈ 0.9) — agent drift has a steerable direction.
- TACT outperforms unsteered baselines on SWE-bench Verified, Terminal-Bench 2.0, and CLAW-Eval.
- Average resolve-rate lift: +5.8pp on Qwen3.5-27B; +4.8pp on Gemma-4-26B-A4B-it.
- Steps-to-resolve cut by up to 26%.
- No retraining required — the intervention is applied at test time only.

## Quotes worth preserving

> "agent drift as a steerable direction in the residual stream" — frames the failure mode as a mechanistic property, not a prompt-engineering target.

> "position TACT as a viable handle for reliable long-horizon agents"

## Connections

- [[auctus-systems-and-ops]] — coding agent reliability is core to Auctus multi-agent deliverables; activation-space drift detection is a deployment-layer tool applicable without touching model weights. Auctus delivery surface #146. Paper #221 in JARVIS cluster. D132 in [[agentic-evaluation]].
- [[jarvis]] — JARVIS fleet agents (Stark, Ultron, coding subagents) operate over long trajectories where drift failure modes are plausible; TACT is a viable deployment-time remedy.
- [[activation-steering]] — TACT extends the activation-steering framework from honesty/refusal steering to agent-trajectory calibration; same residual-stream mechanics, new application domain.
- [[agent-drift]] — founding source for this named failure mode taxonomy (overthinking + overacting).
- [[agentic-evaluation]] — D132 in the evaluation dimension hierarchy.
- [[swe-bench]] — SWE-bench Verified used as evaluation surface; TACT improves resolve rate on it.
- [[terminal-bench]] — Terminal-Bench 2.0 used as evaluation surface.
- [[claw-eval]] — third evaluation surface (new entity stub).
