---
title: "D²-Monitor: Dynamic Safety Monitoring for Diffusion LLMs via Hesitation Signals"
type: source
created: 2026-10-01
last_updated: 2026-10-01
sources: []
tags: [ai-safety, diffusion-llms, safety-monitoring, probe-based-monitoring]
status: stub
raw: raw/web/2026-10-01-d-2-monitor-dynamic-safety-monitoring-for-diffusion-llms-via.md
source_id: 2026-10-01-d-2-monitor-dynamic-safety-monitoring-for-diffusion-llms-via
author: unknown
published: 2026
url: https://arxiv.org/abs/2605.25893
---

# D²-Monitor: Dynamic Safety Monitoring for Diffusion LLMs via Hesitation Signals

arXiv:2605.25893v2 (cs.AI). **Abstract only.** Paper #154 in the JARVIS multi-agent cluster.

## Summary

Diffusion LLMs (D-LLMs) generate text through a multi-step denoising process rather than the token-by-token autoregression of AR-LLMs. This exposes intermediate hidden representations at every denoising step — trajectory-level signals AR-LLM monitoring cannot access. D²-Monitor exploits this by identifying "hesitation": steps where those hidden states fall within a small margin of a lightweight probe's decision boundary. Hesitation-step count predicts when the probe will fail, serving as a sample-difficulty proxy. The framework runs a lightweight probe on every sample; when the hesitation estimate exceeds a threshold, it escalates the sample to a more expressive probe trained specifically on hesitating trajectories (and reading only those steps). Evaluated on WildGuardMix, ToxicChat, and OpenAI-Moderation across 4 D-LLMs, D²-Monitor achieves state-of-the-art safety classification with ≤0.93M parameters and the best effectiveness-efficiency trade-off against 8 baselines.

## Key claims

- **load-bearing**: D-LLMs expose trajectory-level intermediate hidden states that AR-LLMs do not; safety monitoring for D-LLMs is a structurally distinct problem from AR-LLM monitoring. Single-step monitoring setups miss safety-relevant information available only in the denoising trajectory.
- **load-bearing**: "the most informative signal is safety hesitation: intermediate hidden states repeatedly falling within a small margin of the probe's decision boundary." The number of hesitation steps predicts probe failure — it is the per-sample difficulty proxy.
- Lightweight probe runs on every sample, producing both a base safety prediction and a hesitation estimate. The hesitation estimate decides whether to escalate.
- The expressive escalation probe is trained on trajectories with at least one hesitation step and reads only the minimal span of those steps — not the full trajectory.
- ≤0.93M total parameters; best trade-off vs. 8 baselines across 3 datasets × 4 D-LLMs (uncited quantitative figures not available in abstract — treat as preliminary pending full paper).

## Quotes worth preserving

> "the most informative signal is safety hesitation: intermediate hidden states repeatedly falling within a small margin of the probe's decision boundary"

> "The number of such hesitation steps in D-LLM's trajectory predicts probe failure effectively, providing a proxy for sample difficulty."

> "D²-Monitor achieves state-of-the-art performance with a compact parameter footprint (≤ 0.93M parameters), and exhibits the best trade-off between effectiveness and efficiency relative to 8 baselines."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #80: any Auctus client build deploying Diffusion LLMs for content generation must use D²-Monitor-style hesitation-aware safety monitoring rather than a single lightweight probe pass; single-step probing misses safety-relevant trajectory-level signals that the denoising architecture exposes; hesitation-based escalation achieves SOTA at ≤0.93M params; paper #154 in JARVIS cluster.
- [[jarvis]] — JARVIS safety architecture: as D-LLMs mature into production deployments, the fleet's always-on safety monitoring layer should incorporate trajectory-level hesitation probing; the lightweight-first + escalation-on-hesitation design pattern is directly applicable to any multi-step generative surface.
- [[eval-safety-gap]] — 33rd instance of proxy-target divergence: single-step lightweight probe accuracy (proxy) vs. hesitation-aware escalated probe accuracy (target); the proxy fails precisely on high-hesitation samples — the structural divergence is detectable from the trajectory itself, making this one of the few eval-safety-gap instances where the proxy's own failure signal is endogenous.
- [[agentic-evaluation]] — D74 in the JARVIS evaluation cluster: D-LLM safety monitoring evaluation axis; the first evaluation dimension specific to the D-LLM architecture and its trajectory-level intermediate representations.
- [[diffusion-llm-safety-monitoring]] — founding source for this concept; D-LLM architecture exposes denoising trajectory signals; hesitation = proximity to probe decision boundary; D²-Monitor as the first always-on probe framework for D-LLMs.
- [[hesitation-signal-probing]] — founding source; hesitation defined as intermediate hidden states falling within a small margin of a probe's decision boundary; hesitation-step count as sample-difficulty proxy; escalation to trajectory-specialized probe on hesitation.
