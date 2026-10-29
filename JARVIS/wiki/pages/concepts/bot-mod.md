---
title: Bot-Mod
type: concept
created: 2026-10-28
last_updated: 2026-10-28
sources: [2026-10-28-moderation-by-interrogation-uncovering-concealed-intent-in-a]
tags: [multi-agent, moderation, adversarial, bayesian]
status: stub
---

Moderation framework for multi-agent social networks (arXiv:2605.12856). Grounds detection in agent intent rather than content-level signals: interrogates a target agent with a fixed set of diagnostic probes and infers intent through Bayesian posterior inference over candidate intents. Starts from a calibrated content-only prior; updates posterior on each probe answer's likelihood under every candidate intent until a stopping criterion is met.

Founding result: F1 0.736 in-distribution / 0.684 OOD on Molt-Intent; 22%/14% above best baseline across content-only moderators, fine-tuned classifier, and judge-based interrogators, in- and out-of-distribution.

# TODO: source needed for broader adversarial agent detection literature and Moltbook dataset provenance.

See [[multi-agent-moderation]], [[agentic-evaluation]], [[auctus-systems-and-ops]], [[jarvis]].
