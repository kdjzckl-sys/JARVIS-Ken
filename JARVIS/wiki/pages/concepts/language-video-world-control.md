---
title: Language-Video World Control
type: concept
created: 2026-09-02
last_updated: 2026-09-02
sources: [2026-09-02-h3-world-turning-language-understanding-into-world-control]
tags: [world-models, video-generation, language-control, lora, temporal-attention]
status: stub
---

# Language-Video World Control

Paradigm of turning large pretrained video generators into interactive world models through language control — without dedicated action modules. Founding source: H3-World (arXiv:2609.01560, paper #121 in JARVIS multi-agent cluster).

**Core thesis**: as large video generators scale, language emerges as a natural control interface. Zero-shot language control (character behavior + camera motion) is already present in MiniMax-H3 at 33B parameters. H3-World converts this coarse language interface into temporally precise world control via temporal attention routing.

**Key mechanism — temporal attention routing**: each action is represented as a structured combination of character and camera instructions, aligned with corresponding temporal video latents. Attention routing restricts each instruction to its intended time interval, eliminating cross-action control leakage. No dedicated action modules required.

**Adaptation cost**: 0.199% trainable parameters (LoRA), 8,000 gameplay samples, 10,000 optimization steps. Directly reuses semantic representations from large-scale video pretraining. Generalizes to unseen scenarios.

## Contrast with [[code-based-world-models]]

| Axis | Code-Based (ChronoAgentic) | Language-Video (H3-World) |
|---|---|---|
| Representation | Executable PyChrono simulation | Latent video rollouts |
| Control mechanism | Natural language → code generation | Temporal attention routing |
| Physical correctness | 82.5% joint semantic+physical (deterministic constraint satisfaction) | Not the primary criterion |
| Verification | Formal physics oracle | No formal oracle |
| Adaptation cost | N/A (code generation at inference) | 0.199% trainable params, 8K samples |
| Generalization | Depends on code generation quality | Demonstrated on unseen scenarios |

The two paradigms serve different priorities: code-based models target physical correctness with formal verifiability; language-video models target generalization, interaction expressivity, and visual quality.

## Connections

- [[auctus-systems-and-ops]] — paper #121 in JARVIS multi-agent cluster; Auctus delivery surface #47; language-control of video generators is relevant for client content-generation and simulation pipelines
- [[jarvis]] — LoRA-based adaptation pattern; temporal attention routing as agentic control mechanism
- [[minimax]] — MiniMax-H3 (33B) is the founding base model demonstrating emergent language control
- [[code-based-world-models]] — contrasting paradigm (see table above); founding source arXiv:2605.14398
- [[agentic-rl-training]] — LoRA parameter-efficient adaptation is an orthogonal axis to RL-based training documented there
