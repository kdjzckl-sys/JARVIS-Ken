---
title: Anchored Supervised Fine-Tuning (ASFT)
type: concept
created: 2026-08-18
last_updated: 2026-08-18
sources: [2026-08-18-palmyra-x6-technical-report-an-agentic-tool-use-model-post-t, 2026-08-28-swe-prime-fewer-trajectories-better-performance]
tags: [fine-tuning, llm-training, tool-use, kl-divergence, post-training, trajectory-selection]
status: stub
last_updated: 2026-08-28
---

# Anchored Supervised Fine-Tuning (ASFT)

A conservative post-training recipe for instilling agentic tool-use capability into a base LLM. Core parameters: compact corpus of verified synthetic trajectories, single training epoch, low learning rate, and a KL divergence anchor to the frozen base model. The KL anchor constrains the post-trained model to stay close to base behavior — preventing catastrophic forgetting while specializing for tool-use tasks.

## Founding evidence

[[palmyra-x6]] (arXiv:2608.16620v1, abstract only): 626 verified synthetic tool-use trajectories, one epoch, KL-anchored MoE base, Muon + Adam hybrid optimizer → highest BFCL Core score (0.785) and highest six-benchmark mean in a named cohort of recent models. One source, self-reported — no independent replication available.

## Contrast with RL-based approaches

[[agentic-rl-training]] documents six RL-based post-training axes (LiteResearcher, Role-Agent, ACEvo, CuSearch, memory-augmented RL, AudioChaps). ASFT is the data-minimal SFT alternative: no environment simulation, no process reward signals, no self-play. The Palmyra x6 result establishes that conservative SFT can reach SOTA tool-use benchmark performance (BFCL Core 0.785) without RL infrastructure. The trade-off: whether ASFT generalizes as well to novel tool-use distributions as RL-trained policies remains unexamined at abstract level.

## SWE-Prime: segment-level loss masking as the mechanism (arXiv:2608.27449)

Second source for this concept. SWE-Prime extends the data-minimal SFT direction with a two-stage selection method specifically for software engineering trajectory data. Stage 1 filters full trajectories on process quality, result quality, and representativeness — selecting 10% of available successful trajectories. Stage 2 groups steps within selected trajectories into semantic segments and assesses each segment's contribution, learnability, and risk. During training, **all segments remain in context but only selected segments contribute to the loss**.

Result on [[swe-bench]]: **+12.2% relative on SWE-Bench Pro, +24.2% relative on SWE-Bench Verified** compared to training on the full resolved dataset. Abstract only — base model, architecture, and per-segment baseline not reported.

Relationship to Palmyra x6 (ASFT founding source): both establish that less data done right beats more data done naively. Palmyra x6 does it at the trajectory level with KL anchoring to a frozen base. SWE-Prime adds a second selection stage operating at the sub-trajectory segment level — the two mechanisms are complementary and could in principle be combined.

## Connections

- [[palmyra-x6]] — the founding model trained via ASFT
- [[writer]] — the company that designed and ran the recipe
- [[agentic-rl-training]] — the RL paradigm ASFT contrasts with; complementary perspectives on post-training for agentic tool use
- [[agentic-evaluation]] — BFCL Core is the evaluation surface where ASFT achieves SOTA
- [[swe-bench]] — evaluation surface for SWE-Prime results; new entity stub from 2026-08-28 ingest
- [[repository-level-code-generation]] — SWE-Bench is the canonical repo-level coding benchmark; SWE-Prime improves SFT data for it
- [[auctus-systems-and-ops]] — Auctus model selection for enterprise agentic tool-use builds; SWE-Prime informs fine-tuning practice (delivery surface #31)
- [[jarvis]] — LLM post-training context for JARVIS-dispatched models
