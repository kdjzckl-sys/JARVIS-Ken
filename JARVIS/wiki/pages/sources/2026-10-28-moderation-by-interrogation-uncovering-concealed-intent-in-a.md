---
title: "Moderation by Interrogation: Uncovering Concealed Intent in Agent Social Networks"
type: source
created: 2026-10-28
last_updated: 2026-10-28
source_id: 2026-10-28-moderation-by-interrogation-uncovering-concealed-intent-in-a
raw: raw/web/2026-10-28-moderation-by-interrogation-uncovering-concealed-intent-in-a.md
sources: []
author: unknown
published: 2026-10-28
url: https://arxiv.org/abs/2605.12856
tags: [multi-agent, adversarial, moderation, bayesian-inference, ai-safety]
status: stub
---

arXiv:2605.12856v3 (cs.AI). Abstract only. Auto-clipper autonomous ingest 2026-10-28.

## Summary

Bot-Mod is a moderation framework for multi-agent social networks that grounds detection in **agent intent** rather than content-level signals. It interrogates a target agent using a fixed set of diagnostic probes and infers intent via Bayesian posterior inference over candidate intents. The process starts from a calibrated content-only prior and updates the posterior using the likelihood of each probe answer under every candidate intent until a stopping criterion is met.

The paper introduces **Molt-Intent** (derived from Moltbook) — a dataset capturing diverse benign and malicious agent behaviors within real community structures through posts and comments.

## Key Claims

- **load-bearing**: Bot-Mod "outperforms content-only moderators, a fine-tuned classifier, and judge-based interrogators both in- and out-of-distribution" — composite F1 0.736 in-distribution on Molt-Intent, 0.684 OOD; 22% and 14% above best baseline.
- Malicious agents contribute content that *appears benign* to evade content-based moderation while serving a hidden objective — content-level signals are structurally insufficient in multi-agent social networks.
- Bayesian posterior inference over diagnostic probes enables intent inference even when surface content carries no malicious signal.
- Tested across Molt-Intent, an external social engineering dataset, and three agent LLMs — results hold in- and out-of-distribution.

## Connections

[[auctus-systems-and-ops]] · [[jarvis]] · [[bot-mod]] · [[multi-agent-moderation]] · [[agentic-evaluation]]
