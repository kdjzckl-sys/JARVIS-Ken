---
title: Hesitation Signal Probing
type: concept
created: 2026-10-01
last_updated: 2026-10-01
sources: [2026-10-01-d-2-monitor-dynamic-safety-monitoring-for-diffusion-llms-via]
tags: [ai-safety, diffusion-llms, probe-based-monitoring, trajectory-signals]
status: stub
---

# Hesitation Signal Probing

Trajectory-level signal used in safety monitoring for Diffusion LLMs (D-LLMs). A hesitation step occurs when a D-LLM's intermediate hidden state at a denoising step falls within a small margin of a safety probe's decision boundary. The count of hesitation steps in a trajectory predicts whether the probe will fail on that sample — it serves as an endogenous sample-difficulty proxy.

## Definition

**Hesitation step**: a denoising step at which the intermediate hidden state falls within a small margin of the probe's decision boundary.

**Hesitation count**: the number of hesitation steps in the full denoising trajectory. High hesitation count → probe is likely to fail on this sample → escalate to a more expressive probe.

The key property: the hesitation estimate is computable from the same lightweight probe run, at no additional forward-pass cost. It is the probe's own uncertainty signal read from trajectory geometry rather than output probabilities.

## Role in D²-Monitor

arXiv:2605.25893v2 (paper #154 in JARVIS cluster). D²-Monitor uses hesitation count to gate escalation:
- Low hesitation: lightweight probe prediction is trusted.
- High hesitation: sample escalated to an expressive probe trained specifically on hesitating trajectories; that probe reads only the hesitation steps (the minimal informative span).

This design means the expensive second probe runs only on hard cases, not the full input stream — making always-on monitoring practical at ≤0.93M total parameters.

## Connection to eval-safety-gap

Hesitation probing makes the proxy-target divergence in D-LLM safety monitoring **endogenous**: the proxy (lightweight probe) carries its own failure signal in the trajectory geometry. This is unusual in the [[eval-safety-gap]] cluster — most instances require an external evaluator to detect the gap. Here the probe's own hesitation count is the detection mechanism.

## TODO: source needed

Stub from abstract only. Missing: the specific margin definition for "small margin", the threshold calibration procedure, and quantitative hesitation-count distributions across the three test datasets.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #80; hesitation probing is the lightweight gate for always-on D-LLM safety monitoring.
- [[jarvis]] — trajectory-level safety signal applicable to JARVIS fleet D-LLM surfaces.
- [[diffusion-llm-safety-monitoring]] — hesitation is the key signal in the D-LLM safety monitoring paradigm.
- [[eval-safety-gap]] — 33rd instance; hesitation count makes the proxy-target divergence endogenously detectable.
- [[2026-10-01-d-2-monitor-dynamic-safety-monitoring-for-diffusion-llms-via]] — founding source.
