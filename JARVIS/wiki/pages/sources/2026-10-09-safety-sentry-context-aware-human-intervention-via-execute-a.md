---
title: "Safety Sentry: Context-Aware Human Intervention via EXECUTE-ASK-REFUSE Routing"
type: source
created: 2026-10-09
last_updated: 2026-10-09
sources: []
tags: [ai-safety, llm-agents, human-oversight, guard-models, containment]
status: stub
raw: raw/web/2026-10-09-safety-sentry-context-aware-human-intervention-via-execute-a.md
source_id: 2026-10-09-safety-sentry-context-aware-human-intervention-via-execute-a
author: unknown
published: unknown
url: https://arxiv.org/abs/2607.13594
---

# Safety Sentry: Context-Aware Human Intervention via EXECUTE-ASK-REFUSE Routing

arXiv:2607.13594v2 (cs.AI). Abstract only. Paper #159 in JARVIS multi-agent cluster. Auctus delivery surface #85.

## Summary

Current LLM agent guard models label each proposed action as safe or unsafe — a binary view that conflates two distinct decisions: whether an action is harmful in itself, and whether it is appropriate given the user's context. These models also operate at action-category granularity rather than per-instance, generating routine false-positive interruptions. The consequence is alert fatigue: users learn to approve alerts without scrutiny, including the most consequential ones. Human oversight degrades not because the mechanism is absent but because it has been trained out of the users.

Safety Sentry reframes the problem as a per-instance three-way routing decision {EXECUTE, ASK, REFUSE}. Implemented as a lightweight guard model whose inference reduces to a single decoding call. A single deployment-time threshold repositions the EXECUTE/ASK/REFUSE boundary across risk-tolerance profiles without retraining. Outperforms open-weight and closed-source frontier baselines on overall accuracy and safety-related recall while controlling both directional error rates (false execution and false refusal) simultaneously.

## Key Claims

- **load-bearing**: Binary safe/unsafe guard models conflate two decisions — whether an action is harmful and whether it is appropriate for the user's context — producing category-level interruptions regardless of instance-level risk, which trains users to bypass oversight.
- Per-instance three-way routing is the correct formulation; the ASK path captures the intermediate case (context requires human judgment) that binary models force into either EXECUTE or REFUSE.
- Single-decoding-call inference keeps the guard lightweight enough for production deployment overhead.
- Deployment-time threshold adjustment repositions risk-tolerance without retraining — one fixed checkpoint serves multiple deployment contexts.

## Quotes

> "a single misjudged action can cause irreversible harm"

> "binary view conflates two distinct decisions: whether the action is harmful in itself, and whether it is appropriate given the user's context"

> "producing routine interruptions that erode autonomy and train users to wave through the most consequential alerts"

## Connections

[[auctus-systems-and-ops]] — Any Auctus multi-agent client deliverable with a human oversight layer over tool calls should use EXECUTE-ASK-REFUSE routing rather than binary safe/unsafe classification. A binary guard on an automation workflow trains operators to approve every alert, defeating the oversight goal. Auctus delivery surface #85.

[[jarvis]] — JARVIS dispatches tool calls through 20+ MCP servers. The EXECUTE-ASK-REFUSE formulation is the correct design for JARVIS's human-in-the-loop oversight boundary; a binary guard on those calls would produce exactly the alert-fatigue failure mode documented here. Paper #159 in JARVIS multi-agent cluster.

[[containment-verification]] — Twelfth source. Addresses the oversight routing failure mode: the human oversight mechanism itself becomes unreliable when binary categorization generates false-positive alerts that train users to bypass. The EXECUTE-ASK-REFUSE formulation is the safety-stack fix.

[[execute-ask-refuse-routing]] — Founding source. Three-way routing replaces binary guard classification for LLM agent action oversight.

[[agentic-evaluation]] — D78. Per-instance context-aware guard routing accuracy vs. category-level binary guard accuracy introduces a new evaluation axis: how well a guard model discriminates the ASK path from both EXECUTE and REFUSE.

[[eval-safety-gap]] — 36th instance. Binary category-level guard model accuracy (proxy) vs. per-instance context-aware EXECUTE-ASK-REFUSE routing accuracy (target).
