---
title: "Persona-Execution Separation: An Architecture Pattern for Evolving LLM Agents under Execution Audit"
type: source
created: 2026-08-28
last_updated: 2026-08-28
sources: []
tags: [ai-safety, agentic-frameworks, governance, persona, execution-audit]
status: stub
raw: raw/web/2026-08-28-persona-execution-separation-an-architecture-pattern-for-evo.md
source_id: 2026-08-28-persona-execution-separation-an-architecture-pattern-for-evo
author: unknown
published: 2026-08-28
url: https://arxiv.org/abs/2608.27427
---

# Persona-Execution Separation: An Architecture Pattern for Evolving LLM Agents under Execution Audit

arXiv:2608.27427v1 (cs.AI, 2026-08-28). Abstract only.

## Summary

In governed organizations, LLM agents must satisfy two incompatible demands simultaneously: the *persona* (instructions, tone, self-presentation) must be free to evolve as requirements change; the *execution* (stateful, audited work) must remain traceable and tamper-evident. A single trust domain cannot satisfy both cheaply. PES (Persona-Execution Separation) is the proposed pattern: persona and execution reside in **different trust domains**, connected by a governed contract bridge. The persona is singly-homed and may drift; the execution surface is faceless and audited. Status summaries may cross the bridge; data bodies stay in the restrictive domain except via a graded DLP exception; identity stays continuous. An approval matrix, DLP, and audit enforce the crossing.

The paper proves this pattern is minimal via a necessity argument: "Under LLM representational indistinguishability, any single-domain mechanism that meets all three [goals] must re-introduce typed change objects, an external gate, and a stable audit anchor: PES rebuilt at higher coupling cost." Development/pilot case: five decisions over one month in a regulated digital-employee platform, each with a rejected alternative. Mechanism check on the shipped implementation: no execution-side re-validation under persona perturbation; no persona fingerprint on hard-asserted fields. Pre-separation build probe: the governed execution path was decoupled from the persona *by omission*, not construction — a later wiring change could reverse that isolation; PES makes isolation an audited architectural rule.

## Key claims

- **load-bearing**: Any single-domain implementation meeting free drift + execution traceability + decoupling must re-derive PES's core mechanisms at higher coupling cost — separation is both necessary and minimal.
- Persona is singly-homed (one trust domain) and may drift without audit overhead.
- Execution is faceless and audited in a restrictive trust domain; data bodies do not cross the bridge by default.
- Pre-separation build failure mode: isolation by omission, not by construction — reversible by a routine wiring change.
- Applies when multi-user deployment, execution audit, and expected persona churn hold jointly.

## Quotes worth preserving

> "a later wiring change could reverse that isolation, which PES makes an audited architectural rule"

> "Under LLM representational indistinguishability, any single-domain mechanism that meets all three must re-introduce typed change objects, an external gate, and a stable audit anchor: PES rebuilt at higher coupling cost."

## Connections

[[jarvis]] — JARVIS agents carry both a persona layer (the agent .md definition: voice, system prompt, instructions) and an execution surface (tool calls, file writes, dispatch actions). PES is the formalized pattern for keeping these in separately governed domains; JARVIS currently conflates them in a single trust domain.

[[auctus-systems-and-ops]] — Auctus delivery surface #34. Multi-agent client deliverables in governed/regulated sectors (healthcare, financial services) face exactly this trade-off: client persona updates must not destabilize audited execution outputs. PES is the architecture answer.

[[persona-execution-separation]] — founding source for this concept.

[[containment-verification]] — the framework-layer enforcement paradigm PES operates within. Containment verification proves safety at the boundary; PES proves that boundary must be a trust-domain separation, not just a typed interface.

[[agent-config-governance]] — PES formalizes the gap this concept has been circling: treating agent config (persona) changes as a supply-chain event is necessary but not sufficient; execution must be structurally isolated, not just governance-controlled.

[[dynamic-safety-shielding]] — adjacent runtime safety pattern (runtime enforcement when specs evolve); PES addresses the complementary structural problem (architectural isolation between mutable persona and immutable execution).

Paper #108 in JARVIS multi-agent cluster. Abstract only.
