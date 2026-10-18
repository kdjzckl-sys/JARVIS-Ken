---
title: "Adapting the Interface, Not the Model: Runtime Harness Adaptation for Deterministic LLM Agents"
type: source
created: 2026-10-16
last_updated: 2026-10-16
sources: []
tags: [llm-agents, harness-adaptation, agentic-evaluation]
status: draft
raw: raw/web/2026-10-16-adapting-the-interface-not-the-model-runtime-harness-adaptat.md
source_id: 2026-10-16-adapting-the-interface-not-the-model-runtime-harness-adaptat
author: unknown
published: 2026-05-27
url: https://arxiv.org/abs/2605.22166
---

# Adapting the Interface, Not the Model: Runtime Harness Adaptation for Deterministic LLM Agents

arXiv:2605.22166v3. Auto-clipped from arXiv cs.AI, 2026-10-16.

## Summary

Life-Harness is a lifecycle-aware runtime harness that improves frozen LLM agents in deterministic, rule-governed domains without changing model weights or evaluation environments. The central argument: agent failures in these domains often originate at the model–environment interface (mismatched observation schemas, action formats, feedback interpretation, trajectory control) rather than from model incapability. Adapting the harness is cheaper and more generalizable than fine-tuning.

Life-Harness evolves from training trajectories, converting recurring interaction failures into reusable interventions across four surfaces: (1) environment contracts, (2) procedural skills, (3) action realization, (4) trajectory regulation. The evolved harness is fixed at evaluation time and generalizes to unseen tasks — the same training-time adaptation / evaluation-time fixity pattern as model fine-tuning, applied to the harness layer.

Evaluated on 8 environments (AgentBench, τ-bench, τ²-bench, AppWorld), 18 open-weight backbones. With Qwen3-4B-Instruct: +28.7 pp over Meta-Harness, +7.5 pp over AHE, at 8.5% and 68.4% fewer optimization tokens respectively. Frontier models (GPT 5.5, Opus 4.8, Gemini 3.1 Pro) also benefit: average +3.5 pp. Code: https://github.com/Tianshi-Xu/Life-Harness.

## Key claims

- **load-bearing**: "many failures in deterministic, rule-governed domains stem from mismatches at the model--environment interface" — the harness layer, not model weights, is the primary improvement lever for frozen agents in rule-governed environments.
- Four harness intervention surfaces: environment contracts (observation schema), procedural skills (action templates), action realization (format translation), trajectory regulation (episode-level control).
- Sample efficiency: Life-Harness outperforms Meta-Harness by +28.7 pp at 8.5% of its optimization tokens; outperforms AHE by +7.5 pp at 68.4% of its optimization tokens.
- Harness mismatch is architecturally general: frontier models (GPT 5.5, Opus 4.8, Gemini 3.1 Pro) gain +3.5 pp average, confirming the interface gap is not a small-model pathology.
- Training-time adaptation, evaluation-time fixity: harness evolves during training, freezes for deployment — generalizes to unseen tasks.

## Connections

- [[jarvis]] — JARVIS runs frozen Claude API models; harness-layer engineering is the principal adaptation mechanism. The four Life-Harness surfaces (environment contracts, procedural skills, action realization, trajectory regulation) map directly to JARVIS harness design: agent skill files, tool schemas, action wrappers, loop control. D88 in [[agentic-evaluation]]. Paper #169 in JARVIS multi-agent cluster.
- [[agentic-evaluation]] — D88 in JARVIS cluster; complements D49 (harness evolution evaluation methodology, arXiv:2607.12227), D72 (runtime contract transfer), and D73 (scaffold architecture evaluation) with a concrete harness system outperforming baselines at lower token cost.
