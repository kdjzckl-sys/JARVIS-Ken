---
title: "A Causal Model of Theory of Mind in Conflict for Artificial Intelligence"
type: source
created: 2026-07-16
last_updated: 2026-07-16
source_id: 2026-07-16-a-causal-model-of-theory-of-mind-in-conflict-for-artificial
raw: raw/web/2026-07-16-a-causal-model-of-theory-of-mind-in-conflict-for-artificial.md
author: unknown
published: 2026-07-16
url: https://arxiv.org/abs/2606.16944
sources: []
tags: [theory-of-mind, social-reasoning, ai, multi-agent, identity-intelligence]
status: draft
---

# A Causal Model of Theory of Mind in Conflict for Artificial Intelligence

arXiv:2606.16944v2 (cs.AI). Abstract only — full paper not clipped. Auto-clipped from arXiv cs.AI feed 2026-07-16.

Theory of Mind (ToM) — the capacity to ascribe mental states to others and use those ascriptions for prediction and inference — is widely assumed essential for effective human-machine integration. This paper argues the field has solved the *how* of mentalizing but left the *when* question unaddressed. The contribution is a structural causal model formalized as a DAG that treats ToM engagement as a mechanism activated by situational and agent-level conditions, not an always-on capacity.

## Key claims

- The prior literature addresses *how* to mentalize but not *when*. ToM engagement should be a gated, resource-rational decision, not a default computation.
- Four exogenous variables capture situational + agent-level conditions — causal inputs to the ToM node. (Abstract does not name them; treat as unspecified until full paper reviewed.)
- Five endogenous mediators route between the exogenous inputs and the ToM node. (Same caveat — abstract only.)
- Three causal pathways to ToM engagement: a **tractability pathway**, a **reasoning-depth pathway**, and an **enabling-cause pathway**. Each is a distinct causal route — the model does not collapse them.
- **load-bearing**: Primary outcome is **epistemic accuracy**, not behavioral policy. This decoupling is the key theoretical move: social reasoning (understanding others' mental states) is separated from behavioral decision-making (what to do with that understanding). The framework generalizes across social phenomena beyond adversarial conflict.
- Resource-rational decision procedure: AI systems get a principled cost-benefit gate on mentalizing — engage ToM only when the conditions warrant it.
- Implications stated: efficiency, trust, and the development of robust artificial social intelligence. Simulation validation, empirical human-machine teaming studies, and ethics of conflict-optimized mentalizing are discussed (full paper only).

## Quotes worth preserving

> "Theory of mind (ToM), the capacity to ascribe mental states to others and use those ascriptions for prediction and inference, is widely assumed to be essential for effective human-machine integration."

> "Existing AI-ToM models address *how* to mentalize, but leave the question of *when* largely unaddressed."

> "The primary outcome is epistemic accuracy, which decouples social reasoning from behavioral policy and generalizes across social phenomena beyond conflict."

## Connections

- [[jarvis]] — JARVIS coordinator-worker dispatch requires intent modeling (predicting what subagents or the user are "about to do") and trust calibration. The ToM engagement criterion applies directly: when should a JARVIS coordinator engage full-depth social reasoning about a subagent's internal state vs. treat outputs as a black box? The tractability pathway is especially relevant — mentalizing is expensive; the gating criterion prevents unnecessary inference cost on every dispatch.
- [[alt-ego]] — Alt. Ego's Brotherhood world (social-intelligence backbone) builds Houses/Circles/Council structures requiring users to model others' commitments, capacities, and intentions. A principled ToM engagement criterion answers when the platform should invoke social-reasoning features vs. simpler interaction patterns. The epistemic-accuracy-as-primary-outcome framing is architecturally significant: Alt. Ego's Social Graph should compute understanding first, behavioral guidance second.
- [[theory-of-mind-ai]] — founding source for this concept stub
- [[value-alignment-multi-agent]] — adjacent positive-design axis in the JARVIS cluster; this paper complements it by specifying *when* to engage social reasoning, whereas value-alignment addresses *what values* to optimize
- [[bystander-disempowerment]] — a system that never engages ToM (treating all actions as value-neutral) structurally erodes bystander agency; this paper's causal model is part of the solution path for building systems that understand the social context of their actions
