---
title: Execute-Ask-Refuse Routing
type: concept
created: 2026-10-09
last_updated: 2026-10-09
sources: [2026-10-09-safety-sentry-context-aware-human-intervention-via-execute-a]
tags: [ai-safety, llm-agents, human-oversight, guard-models]
status: stub
---

# Execute-Ask-Refuse Routing

Three-way routing decision for LLM agent action oversight. Founding source: Safety Sentry (arXiv:2607.13594v2, paper #159 in JARVIS multi-agent cluster).

## Core idea

Binary safe/unsafe guard models collapse two distinct decisions into one label: (1) is this action harmful in itself, and (2) is this action appropriate given the user's specific context. Operating at action-category granularity rather than per-instance, binary guards generate routine false-positive interruptions. Over time this produces **alert fatigue**: users learn to approve alerts reflexively, including the most consequential ones. Human oversight degrades not because it was removed but because the guard trained it out of the users.

The three-way formulation introduces the missing intermediate path:

- **EXECUTE** — proceed autonomously; action is appropriate in this specific instance-level context
- **ASK** — escalate to human; action warrants context judgment the model should not make unilaterally
- **REFUSE** — block; action is harmful regardless of context

The ASK path is the human-in-the-loop gate that binary models structurally eliminate by forcing every case into either EXECUTE or REFUSE.

## Design properties (Safety Sentry instantiation, arXiv:2607.13594)

- Single-decoding-call inference — guard overhead is one forward pass
- Deployment-time scalar threshold — repositions EXECUTE/ASK/REFUSE boundaries across risk-tolerance profiles without model retraining
- Controls both directional error rates simultaneously: false execution (EXECUTE when should ASK/REFUSE) and false refusal (REFUSE when should EXECUTE)
- Outperforms open-weight and closed-source frontier baselines on accuracy and safety-related recall

## Connections

- [[auctus-systems-and-ops]] — any Auctus multi-agent deliverable with human oversight should implement three-way routing to avoid alert fatigue; binary guard on a workflow trains the operator to approve every alert
- [[containment-verification]] — EXECUTE-ASK-REFUSE routing is the twelfth layer in the wiki safety stack; addresses the oversight routing failure mode: binary guards → alert fatigue → effective bypass of human control
- [[jarvis]] — design pattern for JARVIS's human-in-the-loop oversight boundary over MCP tool calls
- [[2026-10-09-safety-sentry-context-aware-human-intervention-via-execute-a]] — founding source; arXiv:2607.13594v2; paper #159 in JARVIS cluster; Auctus delivery surface #85
