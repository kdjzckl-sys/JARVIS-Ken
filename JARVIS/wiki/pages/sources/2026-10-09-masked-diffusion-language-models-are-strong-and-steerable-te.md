---
title: "Masked Diffusion Language Models are Strong and Steerable Text-Based World Models for Agentic RL"
type: source
created: 2026-10-09
last_updated: 2026-10-09
raw: raw/web/2026-10-09-masked-diffusion-language-models-are-strong-and-steerable-te.md
source_id: 2026-10-09-masked-diffusion-language-models-are-strong-and-steerable-te
author: unknown
published: unknown
url: https://arxiv.org/abs/2607.16204
sources: []
tags: [agentic-rl, world-models, masked-diffusion, reinforcement-learning, llm-agents]
status: draft
---

# Masked Diffusion Language Models are Strong and Steerable Text-Based World Models for Agentic RL

arXiv:2607.16204v2 (cs.AI). Abstract only. Auctus delivery surface #84. Paper #158 in JARVIS multi-agent cluster. D77 in [[agentic-evaluation]]. 12th axis in [[agentic-rl-training]].

## Summary

This paper makes two core contributions: (i) a formalization of text-based world modeling as a steerable transition-dynamics problem decomposed into five components (initial state, task context, tool schemas, domain rules, and steering directives), and (ii) an empirical comparison showing that Masked Diffusion Language Models (MDLMs) outperform autoregressive LMs on this task. The authors curate 239,403 grounded state-action trajectories spanning nine open-source environments and twelve frontier model families. The core architectural argument: AR LMs suffer from a left-to-right generation bias that prevents conditioning on globally interdependent state anchors — tool schemas, prior conversation turns, and expected outcomes all violate the left-to-right generation assumption. MDLMs use bidirectional anchor-aware denoising, which handles these dependencies naturally. Results: MDLMs outperform AR LMs 4× their parameter size on coherence, groundedness, and rollout diversity, at comparable inference latency. A plug-and-play GRPO training framework with deterministic state checks is introduced, enabling zero-shot transfer: up to 47% absolute gains over baselines on three OOD environments (ScienceWorld, ALFWorld, AppWorld) across three 1.2B–7B agent backbones (LFM2.5, Qwen3, Mistral) — without environment-specific fine-tuning.

## Key claims

- **`load-bearing`** MDLMs outperform AR LMs over 4× their parameter size on text-based world modeling coherence, groundedness, and rollout diversity at comparable inference latency — specifically because bidirectional denoising handles globally interdependent state anchors that AR left-to-right bias structurally cannot condition on.
- Text-based world modeling formalized as a steerable transition-dynamics problem decomposed into: initial state, task context, tool schemas, domain rules, and steering directives. This decomposition makes the steering surface explicit, which is what "steerability" means operationally.
- Sparse rewards over long horizons induce mode collapse on specific workflows or tool structures — the motivation for world model diversity.
- GRPO training with deterministic state checks: zero-shot transfer up to 47% absolute gains on three OOD environments without environment-specific fine-tuning.
- Behavioral analysis of failure modes under adversarial scenarios; human evaluation on realism, outcome correctness, and training utility.
- Open-sourced: 239,403 grounded state-action trajectories, nine environments, twelve frontier model families.

## Quotes worth preserving

> "autoregressive (AR) world models suffer from a left-to-right bias preventing conditioning on globally interdependent state anchors such as tool schemas, prior turns, and expected outcomes"

> "MDLMs, via bidirectional anchor-aware denoising, achieve better coherence, groundedness, and empirically validated rollout diversity than LLMs over 4x their parameter size, at comparable inference latency"

> "achieving up to 47% absolute gains over baselines without environment-specific fine-tuning"

## Connections

- [[auctus-systems-and-ops]] — Auctus builds multi-agent systems over tool-using LLMs; world-model quality determines training signal diversity for any RL-trained agent in the stack
- [[jarvis]] — JARVIS fleet runs agentic workloads across structured environments; MDLM world models as training substrate is directly relevant to capability trajectory
- [[agentic-rl-training]] — 12th axis: MDLM as the world-model architecture for text-based RL training environments; first paper in this cluster to argue that world model architecture (not reward design, curriculum, or sampling) is the bottleneck
- [[agentic-evaluation]] — D77; comparative evaluation of AR vs. MDLM world models across nine environments, OOD transfer on three held-out benchmarks
- [[masked-diffusion-language-models]] — the model class that achieves the strong world-model result; founding source
- [[text-based-world-modeling]] — the paradigm formalized by this paper; founding source
- [[code-based-world-models]] — contrasting paradigm (ChronoAgentic: physics simulation via executable PyChrono code); this paper's approach is analogous but in the text/language domain
