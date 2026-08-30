---
title: "From Accuracy to Auditability: A Survey of Determinism in Financial AI Systems"
source: "https://arxiv.org/abs/2605.23955"
author:
published:
created: 2026-08-29
description:
tags:
  - "clippings"
  - "auto-feed"
---

## From Accuracy to Auditability: A Survey of Determinism in Financial AI Systems

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2605.23955_

arXiv:2605.23955v4 Announce Type: replace 
Abstract: Deploying machine learning in regulated financial environments -- credit risk, fraud detection, and anti-money laundering -- exposes critical vulnerabilities in algorithmic reproducibility. While early financial ML addressed statistical challenges such as backtest overfitting, deep neural networks and Generative AI have introduced mechanical nondeterminism rooted in hardware and architecture. This survey provides a systems perspective on reproducibility failures across three modalities now dominant in financial AI: tabular models (post-hoc explanation variance), graph networks (stochastic sampling and temporal asynchrony), and LLM-based agentic workflows (batch-dependent divergence and trajectory drift). We supplement the literature analysis with first-party experiments on public financial datasets -- quantifying explanation rank instability in credit scoring, prediction flip rates in GNN-based fraud detection, and tensor-parallel-induced output divergence in LLM entity extraction. We propose a layered evaluation framework linking modality-specific metrics (RBO, D_cos, TDI, PSD) to audit readiness, and report where these measures overlap rather than complement one another.
