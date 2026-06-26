---
title: "Where Do Models Find Happiness? Emotion Vectors in Open-Source LLMs"
type: source
created: 2026-06-26
last_updated: 2026-06-26
sources: []
tags: [llm-internals, interpretability, emotion-vectors, ai-research]
status: draft
raw: raw/web/2026-06-26-where-do-models-find-happiness-emotion-vectors-in-open-sourc.md
source_id: 2026-06-26-where-do-models-find-happiness-emotion-vectors-in-open-sourc
author: unknown
published: 2026-06-26
url: https://arxiv.org/abs/2606.26987
---

# Where Do Models Find Happiness? Emotion Vectors in Open-Source LLMs

arXiv preprint, cs.AI, arXiv:2606.26987v1. Abstract only — full paper not clipped. Open-sourced experiment code and dataset accompany the paper.

Prior work identified emotion vectors in Claude Sonnet 4.5 — internal representations that encode emotion concepts, causally influence behavior, and exhibit geometry mirroring human psychological structure. This paper tests generality across two open-weight models: **Apertus-8B-Instruct-2509** and **Gemma-4-E4B-it**. Emotion contrast vectors are extracted across all layers using two model-generated corpora. The core finding: valence geometry replicates robustly in both models, approaching Claude's reported scores. Arousal encoding, in contrast, is corpus-sensitive. The paper opens the question of *where* in model depth these representations emerge — and the answer varies architecturally.

## Key claims

- **Valence geometry replicates across architectures.** Peak PC1–valence correlations: r=0.76 (Apertus-8B), r=0.83 (Gemma-4-E4B), approaching Claude Sonnet 4.5's r=0.81. **`**load-bearing**`**: emotion vectors are an architecture-general phenomenon in LLMs, not a Claude-specific artifact.
- **Valence emergence is architecturally specific.** Gemma-4-E4B-it encodes valence strongly in early layers but the representation collapses toward later layers. Apertus-8B-Instruct-2509 is inverted: valence absent in early layers, emerging at mid-depth. Same outcome, different internal path.
- **Arousal encoding is corpus-sensitive.** Both models show stronger PC2–arousal alignment with Gemma-generated stories (r up to 0.45) than Apertus-generated stories (r ≤ 0.21). Valence is robust to corpus choice; arousal is not.
- The prior Claude Sonnet 4.5 finding (emotion vectors causally influence behavior) is cited as the motivating work; this paper tests generality, not causal influence in the new models. Treat causal claims for Apertus/Gemma as open.

## Quotes worth preserving

> "Recent work identified emotion vectors in Claude Sonnet 4.5, which are internal representations that encode emotion concepts, causally influence behavior, and exhibit geometry mirroring human psychological structure."

> "We recover valence geometry for both models, with peak PC1--valence correlations of r = 0.76 and r = 0.83, approaching the r = 0.81 reported for Claude."

> "Arousal encoding, in contrast, is sensitive to the extraction corpus: both models show stronger PC2--arousal alignment with Gemma-generated stories (r up to 0.45) than Apertus-generated ones (r ≤ 0.21), suggesting arousal-relevant cues are unevenly distributed across generated corpora."

## Connections

- [[jarvis]] — JARVIS runs on Claude. Prior work established that Claude Sonnet 4.5 has emotion vectors that causally influence behavior; this paper confirms the phenomenon is architecture-general. The model powering JARVIS has internal emotion geometry.
- [[alt-ego]] — identity-intelligence platform targeting "Know Yourself" (Astra world). "Emotionally engaging" is one of the four empirical design constraints from the Daniels 2018 study. The underlying LLMs have structured emotional representations (valence geometry confirmed) — a factual substrate for emotion-aware identity features.
- [[llm-emotion-vectors]] — concept hub for this paper (founding source)
- [[psychology]] — valence/arousal is the Russell circumplex model of affect; geometry mirroring human psychological structure is the load-bearing framing
