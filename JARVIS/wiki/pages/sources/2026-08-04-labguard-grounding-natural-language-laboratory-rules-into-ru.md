---
title: "LabGuard: Grounding Natural-Language Laboratory Rules into Runtime Guards for Embodied Laboratory Agents"
type: source
created: 2026-08-04
last_updated: 2026-08-04
sources: []
tags: [ai-safety, runtime-monitoring, embodied-agents, natural-language-compilation, laboratory-agents]
status: draft
raw: raw/web/2026-08-04-labguard-grounding-natural-language-laboratory-rules-into-ru.md
source_id: 2026-08-04-labguard-grounding-natural-language-laboratory-rules-into-ru
author: unknown
published: 2026-06
url: https://arxiv.org/abs/2606.31045
---

# LabGuard: Grounding Natural-Language Laboratory Rules into Runtime Guards for Embodied Laboratory Agents

arXiv:2606.31045v2 (cs.AI, 2026-08-04). Abstract only — full paper not clipped. Auto-clipped from arXiv cs.AI feed. URL: https://arxiv.org/abs/2606.31045.

## Summary

LabGuard is a language-to-execution safety suite for embodied laboratory agents (robots or automation systems operating in physical lab environments). It addresses the gap between human-authored safety specifications — SOPs, manuals, safety rules, standard operating procedures — and machine-enforceable runtime constraints. Three core components: LabGuard-IR (a typed executable intermediate representation for lab rules), LabGuard-Bench (812 supervised annotations expanded from 203 seed rules), and LabGuard-Grounder (NL → LabGuard-IR translator). The resulting IR instances are compiled by the LabGuard Pipeline into runtime monitors deployed at the controller boundary. Instantiated in LabUtopia with ACT (action chunking transformer) controllers.

The domain is physical laboratory automation, but the architectural concept — compile natural-language specifications into typed executable representations, then enforce them as runtime monitors at an action boundary — is domain-general and directly relevant to any agentic system where human-authored safety rules must be machine-checked at deployment time.

## Key claims

- **load-bearing**: Runtime monitors compiled from LabGuard-IR reduce unsafe events from 39.5% to 23.8% — a 15.7 percentage point reduction. Abstract only; baseline environment (LabUtopia) not fully specified in clip.
- LabGuard-Grounder achieves 79.4 task-scope F1 on LabGuard-Bench. Generalizes to unseen laboratory-rule sources.
- In LabUtopia, runtime monitors integrate with ACT controllers while keeping interventions below 0.5% — task success is preserved alongside the safety guarantee.
- Current safety approaches overlook the intermediate NL-to-machine-checkable-constraint compilation step — the gap LabGuard fills.

## Quotes worth preserving

> "Current safety approaches often overlook the intermediate step of transforming laboratory natural language, including safety rules, manuals, protocols, and standard operating procedures, into machine-checkable runtime constraints."

> "LabGuard generalizes to unseen laboratory-rule sources, achieves 79.4 task-scope F1, and reduces unsafe events from 39.5% to 23.8% after monitor compilation."

> "In LabUtopia, its runtime monitors integrate with ACT, keeping interventions below 0.5% while preserving task success."

## Connections

- [[jarvis]] — paper #57 in the JARVIS multi-agent cluster; NL-to-runtime-guard compilation as the specification input layer for agentic safety, upstream of formal verification
- [[auctus-systems-and-ops]] — NL-to-runtime-monitor compilation is a delivery design pattern for any Auctus client build where safety or compliance rules exist in human-readable form (SOPs, regulations, manuals) and need machine enforcement in a deployed agentic system
- [[nl-runtime-safety-compilation]] — the concept this paper founds
- [[containment-verification]] — complementary: containment verification (paper #18) proves safety at the framework level via deductive formal methods; LabGuard is the upstream NL compilation step that converts human-authored rules into the typed representation that such verification or runtime monitoring can enforce
- [[conformal-policy-control]] — third layer: CPC (paper #27) constrains behavioral deviation probabilistically; LabGuard monitors enforce rule compliance at the controller boundary; containment verification proves boundary-policy correctness formally — the three together form a layered deployment-time safety stack
