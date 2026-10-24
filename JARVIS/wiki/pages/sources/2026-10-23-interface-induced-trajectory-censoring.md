---
title: "Interface-Induced Trajectory Censoring"
type: source
created: 2026-10-23
last_updated: 2026-10-23
raw: raw/web/2026-10-23-interface-induced-trajectory-censoring.md
source_id: 2026-10-23-interface-induced-trajectory-censoring
author: unknown
published: 2026-10-23
url: https://arxiv.org/abs/2609.03966
sources: []
tags: [tool-use, agentic-evaluation, serving-stack, bfcl, function-calling, harness]
status: stub
---

# Interface-Induced Trajectory Censoring

arXiv:2609.03966v3 (cs.AI). Abstract only.

## Summary

This paper studies **interface-induced trajectory censoring**: the phenomenon where a serving adapter or parser silently drops model tool-call emissions even when the model is producing valid call-shaped payloads. The evaluation stack reports zero tool calls; the model was never broken.

Tested on selected BFCL v4 subsets, across Qwen2.5-Coder checkpoints (0.5B–72B), a Qwen3 scaling ladder, and 115 tau-bench retail tasks. A preregistered 150-step 7B LoRA experiment in verl changes only the registered parser, bringing tool executions from 10 to 16,844.

The core experiment is a **template-parser factorial**: four conditions (original template + original parser, original + fixed parser, fixed template + original parser, fixed + fixed). Result: 196/200 first-request parses recovered only under the joint replacement — neither component replacement alone restores parsing from the baseline. This establishes strong complementarity between the two layers.

## Key claims

- **load-bearing**: "Changing only the serving adapter while holding model weights and other evaluation settings fixed moves scores under the official scorer from 0.00 to 0.96 on simple_python and from 0.00 to 0.19 on multi_turn_base" on BFCL v4 subsets.
- Template and parser are complementary: neither replacement alone recovers first-request parsing; joint replacement recovers 196/200.
- Across five Qwen2.5-Coder checkpoints, classifier-positive emissions increase with model size — larger models produce more valid calls — while the mismatched interface reports zero for all sizes.
- A matched-interface Qwen3 ladder shows very few silent emissions through 8B, confirming the mismatch is interface-specific not model-inherent.
- Interface repair restores tool-mediated experience (10 → 16,844 executions in 150 steps) but neither a programmatic-feedback evaluation nor a common native function-calling evaluation detects a held-out success gain from repair in this preregistered experiment. Rescue counts do not increase.

## Quotes worth preserving

> "Tool-use evaluations typically measure calls through a serving stack, which can report zero calls even when model outputs contain call-shaped payloads."

> "These findings show that tool-use measurements depend on the model-interface configuration and motivate layer-wise observability and conformance checks before attributing evaluation or training outcomes to the model alone."

## Calibration note

The preregistered experiment does not find a held-out task-success improvement from interface repair in this specific setting, even though tool executions increased ~1,700×. This is an important boundary: interface repair is necessary for accurate measurement, but fixing the interface does not automatically improve the metric the interface was obscuring. The causal path from interface conformance to task success may require additional intervention.

## Connections

- [[interface-induced-trajectory-censoring]] — founding source for this concept
- [[bfcl-benchmark]] — primary evaluation surface (BFCL v4 subsets)
- [[agentic-evaluation]] — D99
- [[mcp-agent-evaluation]] — third structural axis (serving-layer censoring) orthogonal to effect-checkpoint scoring and distractor discrimination
- [[harness-induced-belief-divergence]] — sibling harness-layer failure; belief divergence is invisible to terminal metrics; censoring is invisible to call-count metrics
- [[eval-safety-gap]] — serving-layer censoring is a proxy-target divergence instance: call-count score (proxy) vs. actual model emission (target)
- [[jarvis]] — JARVIS agent fleet operates through serving stacks; this finding motivates layer-wise observability in any JARVIS dispatch that relies on tool-call counts or BFCL-style evaluation
- [[auctus-systems-and-ops]] — Auctus delivery surface #107
