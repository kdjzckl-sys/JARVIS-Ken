---
title: LLM emotion vectors
type: concept
created: 2026-06-26
last_updated: 2026-06-26
sources: [2026-06-26-where-do-models-find-happiness-emotion-vectors-in-open-sourc]
tags: [llm-internals, interpretability, emotion, ai-research]
status: stub
---

# LLM emotion vectors

Internal representations inside large language models that encode emotion concepts, causally influence model behavior, and exhibit geometry mirroring human psychological structure (valence / arousal circumplex).

First documented in Claude Sonnet 4.5. Replicated in open-weight models (Apertus-8B, Gemma-4-E4B) by arXiv:2606.26987, confirming the phenomenon is **architecture-general**, not a Claude artifact.

## What is known (one source, abstract only — treat as preliminary)

- **Valence** (positive–negative affect) encodes robustly: peak PC1–valence correlations r=0.76 (Apertus-8B), r=0.83 (Gemma-4-E4B), r=0.81 (Claude Sonnet 4.5).
- **Where valence lives varies**: Gemma encodes valence in early layers, collapsing late. Apertus is inverted — absent early, emerges at mid-depth.
- **Arousal** (activation level) is corpus-sensitive: r up to 0.45 with Gemma-generated corpora, r ≤ 0.21 with Apertus-generated corpora. Arousal is not as cleanly architecture-general as valence.
- **Causal influence on behavior**: established for Claude Sonnet 4.5 in prior work (not yet tested for Apertus/Gemma in this paper).

## Open questions

- Do the emotion vectors causally influence behavior in Apertus and Gemma (as they do in Claude)?
- Is arousal corpus-sensitivity a property of the extraction method or of the model's internal representation?
- Can valence/arousal vectors be steered? (Not addressed in this paper.)

## Relevance to Kenneth's stack

[[jarvis]] runs on Claude — the model confirmed to have causally influential emotion vectors. Understanding that the emotional geometry exists is relevant context for interpreting JARVIS behavior and for any Alt. Ego emotion-aware features built on Claude.

[[alt-ego]] (Astra / Know Yourself world) targets identity + emotional self-awareness. The underlying LLM substrate has documented emotion geometry — a real mechanistic basis for emotion-sensitive features, not a speculation.

# TODO: source needed
Add the original Claude Sonnet 4.5 emotion-vector paper when available (cited but not clipped in arXiv:2606.26987).

## Sources

- [[2026-06-26-where-do-models-find-happiness-emotion-vectors-in-open-sourc]] — founding source; replication in open-weight models

## Related

- [[jarvis]] — runs on Claude (emotion vectors confirmed causal in Sonnet 4.5)
- [[alt-ego]] — identity-intelligence platform; emotion geometry in the LLM substrate is a design-relevant fact
- [[psychology]] — Russell circumplex (valence × arousal) is the psychological structure these vectors mirror
