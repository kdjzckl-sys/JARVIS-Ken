---
title: "Palmyra x6 Technical Report: An Agentic, Tool-Use Model Post-Trained via Anchored Supervised Fine-Tuning"
type: source
created: 2026-08-18
last_updated: 2026-08-18
sources: []
tags: [llm, enterprise-ai, tool-use, fine-tuning, agentic, benchmarks]
status: stub
raw: raw/web/2026-08-18-palmyra-x6-technical-report-an-agentic-tool-use-model-post-t.md
source_id: 2026-08-18-palmyra-x6-technical-report-an-agentic-tool-use-model-post-t
author: unknown
published: 2026-08-18
url: https://arxiv.org/abs/2608.16620
---

# Palmyra x6 Technical Report

arXiv:2608.16620v1 (cs.AI). Technical report for [[palmyra-x6]], [[writer]]'s enterprise agentic LLM. Paper #82 in the JARVIS multi-agent cluster. Abstract only.

## Summary

Palmyra x6 is a Mixture-of-Experts LLM post-trained for enterprise agentic tool use via [[anchored-supervised-fine-tuning]] (ASFT). Recipe: 626 verified synthetic tool-use trajectories, single epoch, low learning rate, and a KL divergence anchor to the frozen base model. Optimized with a Muon + Adam hybrid. Claims the highest BFCL Core score (0.785) and highest six-benchmark mean among a named cohort of recent models. Shows substantial gains over the prior default model for Writer Agent. Competitive or leading on bias and safety evaluations among the cohort.

## Key claims

- **load-bearing**: ASFT with 626 verified synthetic trajectories, one epoch, KL-anchored to the frozen base achieves the highest BFCL Core score (0.785) and the highest six-benchmark mean in the cohort — showing that conservative, data-minimal SFT can match or exceed models trained on far larger datasets.
- Post-trained on a MoE base; optimizer is Muon + Adam hybrid.
- Substantial gains over the previous default model for Writer Agent.
- Competitive or leading on bias and safety evaluations among the cohort.
- Abstract only — all claims are self-reported by Writer; no independent replication available.

## Quotes

> "The recipe is deliberately conservative and deliberately controlled: 626 trajectories, a single epoch, a low learning rate, and a KL anchor to the frozen base." (abstract)

> "scoring the highest on BFCL Core at $0.785$ and posts the highest six-benchmark mean of the cohort." (abstract)

## Connections

- [[writer]] — entity; Palmyra x6 is Writer's enterprise LLM product
- [[palmyra-x6]] — entity; the specific model documented here
- [[auctus-systems-and-ops]] — enterprise AI deployment context; ASFT recipe is a model-selection and capability-scoping reference for Auctus client builds
- [[jarvis]] — JARVIS dispatches LLMs for agentic tool use; BFCL Core result and ASFT recipe are evaluation/training reference points
- [[anchored-supervised-fine-tuning]] — concept; the core training method documented in this paper
- [[agentic-rl-training]] — SFT contrast; ASFT is a non-RL post-training paradigm that achieves SOTA tool-use with far fewer trajectories than RL-based approaches
- [[agentic-evaluation]] — BFCL Core as an enterprise tool-use benchmark surface
