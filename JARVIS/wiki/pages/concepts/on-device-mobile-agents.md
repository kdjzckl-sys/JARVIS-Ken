---
title: On-Device Mobile Agents
type: concept
created: 2026-07-15
last_updated: 2026-09-03
sources: [2026-07-15-palmclaw-a-native-on-device-agent-framework-for-mobile-phone, 2026-09-03-seerguard-a-safety-framework-for-mobile-gui-agents-via-world]
tags: [mobile, on-device, agent-framework, deployment]
status: stub
---

# On-Device Mobile Agents

LLM agents that run natively on mobile phones — managing sessions, memory, skills, tools, and the agent loop directly on device — rather than offloading to a server or operating via GUI-action chains (tap, swipe, type).

## The two mobile agent paradigms

**GUI-action agents (existing baseline):** operate smartphones by emulating user interface interactions. Consequence: long, interface-dependent sequences; no direct access to device capabilities; execution boundaries are implicit and undefined.

**Native device-tool agents (PalmClaw paradigm):** expose device capabilities as typed tools with explicit arguments, structured results, and clearly defined execution boundaries. Agents call these tools directly; each action is explicit and controlled. Not a GUI emulation layer.

## Founding evidence

PalmClaw (arXiv:2607.13027 — [[2026-07-15-palmclaw-a-native-on-device-agent-framework-for-mobile-phone]]): 11.5% relative improvement in task success and 94.9% reduction in completion time over the strongest GUI-action baseline. Abstract only — task domain, dataset, and baseline not specified; treat as directionally strong.

## Design connection

The execution-boundary construct in PalmClaw (explicit action scope, typed results, no side-effect ambiguity) is a device-layer instantiation of the same principle underlying [[containment-verification]] (arXiv:2605.09045) at the framework layer. The distinction: containment verification enforces boundaries via formal deductive proof (Dafny); PalmClaw enforces them via typed tool signatures. Complementary, not competing.

## Relevance to JARVIS and Auctus

- **JARVIS**: on-device execution is a realistic deployment extension for JARVIS mobile access (currently relying on server-side Claude Code CLI); the native device-tool pattern would move agent capability closer to the user's context and sensors.
- **Auctus**: any client deliverable requiring field-side mobile interaction (property visit assistants, mobile intake workflows, field-sales tools) should evaluate native device-tool APIs over GUI-action chains.

## Safety dimension (second source)

SeerGuard (arXiv:2607.15550v3, paper #125 — [[2026-09-03-seerguard-a-safety-framework-for-mobile-gui-agents-via-world]]) provides the safety complement missing from PalmClaw's execution-boundary model. PalmClaw clarifies *what* an agent can do (typed tool scope); SeerGuard addresses *whether* a proposed action is safe to execute, by predicting anticipated GUI state consequences before execution.

Founding source for [[mobile-gui-agent-safety]]. The key structural insight: mobile GUI actions carry higher irreversibility risk than server-side tool calls (sent messages, purchases, deleted data). SeerGuard's SAWM (Safety-Augmented World Model) runs at the instruction and action-proposal stage — before the framework boundary is reached — making it upstream of all enforcement layers in [[containment-verification]].

## TODO: source needed

Full paper (arXiv:2607.13027v1) — task dataset, baseline names, evaluation methodology, on-device model identity.
Full paper (arXiv:2607.15550v3) — benchmark dataset, task categories, SAWM architecture, ablation breakdown.

## Related

- [[jarvis]] — entity hub; JARVIS agent fleet is the primary reader of this concept
- [[auctus-systems-and-ops]] — venture entity; mobile deployment surface for Auctus client builds
- [[containment-verification]] — formal safety paradigm sharing the execution-boundary construct
- [[gui-agent-domain-bias]] — complementary failure mode for GUI-action-based agents (domain bias from interface unfamiliarity)
- [[mobile-gui-agent-safety]] — the safety concept founded by SeerGuard; pre-execution world-model risk prediction as the upstream prevention layer
