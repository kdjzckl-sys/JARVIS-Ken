---
title: Persona-Execution Separation
type: concept
created: 2026-08-28
last_updated: 2026-08-28
sources: [2026-08-28-persona-execution-separation-an-architecture-pattern-for-evo]
tags: [ai-safety, agentic-frameworks, governance, persona, execution-audit]
status: stub
---

# Persona-Execution Separation

An agentic architecture pattern for governed LLM deployments where the *persona* (instructions, tone, self-presentation, role definition) and the *execution* (stateful, audited, real-world actions) reside in **different trust domains** connected by a governed contract bridge.

## Core mechanism

- **Persona domain**: singly-homed, low-trust, free to drift. Updates here do not automatically propagate to the execution surface.
- **Execution domain**: faceless, restrictive, audited. Data bodies stay here by default; only status summaries may cross the bridge except via a graded DLP exception.
- **Contract bridge**: governed by an approval matrix, DLP controls, and an audit log. The crossing is a controlled event, not an implicit pass-through.
- **Identity stays continuous** across both domains — the agent is coherent to external observers even as its persona evolves.

## Why separation is necessary (necessity result)

Under LLM representational indistinguishability, any single-domain mechanism that tries to satisfy all three goals (free persona drift, execution traceability, structural decoupling) must re-introduce typed change objects + an external gate + a stable audit anchor — i.e., PES rebuilt at higher coupling cost. Separation is the minimal solution.

## Failure mode without PES

Isolation by omission, not by construction: the governed execution path appears decoupled from the persona but any routine wiring change could reverse that isolation. PES makes the isolation an audited architectural rule rather than an emergent property of current code.

## When it applies

Multi-user deployment + execution audit requirement + expected persona churn must all hold jointly.

## Relationship to the JARVIS safety stack

PES is architecturally upstream of [[containment-verification]] (which proves safety at the framework boundary, not across trust domains), [[dynamic-safety-shielding]] (runtime enforcement of evolving specs), and [[nl-runtime-safety-compilation]] (compiling NL rules to runtime monitors). Those three operate *within* the execution domain; PES decides *what enters* it.

## Applies to

- [[jarvis]] — agent .md files define the persona; tool calls and file writes are execution. Currently co-located in one trust domain.
- [[auctus-systems-and-ops]] — client builds in regulated sectors (healthcare, financial services) where persona updates must not contaminate audited outputs.
- [[agent-config-governance]] — PES is the structural complement to supply-chain governance of agent configs: governance controls the persona update process; PES ensures execution isolation survives it.

## Founding source

(2026-08-28-persona-execution-separation-an-architecture-pattern-for-evo)
