---
title: "SWE-Prime: Fewer Trajectories, Better Performance"
type: source
created: 2026-08-28
last_updated: 2026-08-28
sources: []
raw: raw/web/2026-08-28-swe-prime-fewer-trajectories-better-performance.md
source_id: 2026-08-28-swe-prime-fewer-trajectories-better-performance
author: unknown
published: 2026-08-28
url: https://arxiv.org/abs/2608.27449
tags: [sft, code-agents, trajectory-selection, swe-bench, fine-tuning]
status: stub
---

# SWE-Prime: Fewer Trajectories, Better Performance

arXiv:2608.27449v1 (cs.AI, 2026-08-28). Auto-clipped from arXiv cs.AI feed. Abstract only.

## Summary

SWE-Prime is a multi-granularity, two-stage SFT data selection method for training LLMs to resolve real-world software issues. The core problem it addresses: task success does not guarantee high-quality supervision. Successful agent trajectories may still contain ineffective, redundant, or risky steps. Directly using such trajectories for SFT introduces noisy gradient signal and trains models to imitate undesirable problem-solving behaviors.

**Stage 1 — trajectory-level screening:** Filters the pool of successful trajectories on three axes — process quality, result quality, and data representativeness. Selects a 10% subset that is both high-quality and representative of the broader distribution.

**Stage 2 — segment-level selection:** Groups consecutive steps within each selected trajectory into semantic segments, then assesses each segment on contribution to the final solution, learnability, and potential risks. During SFT, **all segments remain in the sequence** (preserving context for the model) but **only selected segments contribute to the loss computation**.

## Key claims

- **load-bearing**: "Training on the 10% trajectory subset selected by SWE-Prime outperforms training on the full resolved dataset, yielding relative performance gains of up to 12.2% and 24.2% on SWE-Bench Pro and SWE-Bench Verified respectively." Abstract only — specific base model identities, architecture, and baseline comparisons not in clipping.
- Segment-level loss masking is the novel mechanism: context is preserved end-to-end but noisy segments are excluded from gradient updates.
- Training data quality and representativeness outweigh training data volume for SFT on agentic software-engineering tasks.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #31: any custom LLM fine-tuning for client builds should apply SWE-Prime-style trajectory+segment quality filtering rather than raw trajectory count maximization
- [[jarvis]] — SFT methodology relevant to any fine-tuned model in the JARVIS fleet (Stark, Ultron, coding agents)
- [[anchored-supervised-fine-tuning]] — second source; SWE-Prime extends data-minimal SFT with segment-level loss masking as the precise mechanism; confirms the direction of the Palmyra x6 result
- [[repository-level-code-generation]] — third source; SWE-Bench Pro and SWE-Bench Verified are the canonical evaluation surfaces for repository-level coding agents
- [[swe-bench]] — the evaluation benchmark; new entity stub spun from this ingest
