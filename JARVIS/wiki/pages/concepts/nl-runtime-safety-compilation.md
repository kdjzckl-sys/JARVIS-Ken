---
title: NL Runtime Safety Compilation
type: concept
created: 2026-08-04
last_updated: 2026-08-04
sources: [2026-08-04-labguard-grounding-natural-language-laboratory-rules-into-ru]
tags: [ai-safety, runtime-monitoring, natural-language-compilation, embodied-agents]
status: stub
---

# NL Runtime Safety Compilation

The practice of compiling natural-language safety rules, manuals, SOPs, and protocols into typed executable representations that are then deployed as runtime monitors at an agent's action boundary. Founding source: LabGuard (arXiv:2606.31045, abstract only — treat as preliminary).

## Core idea

Human-authored safety specifications live in natural language. Deployed agentic systems enforce safety in machine-checkable logic. The intermediate compilation step — NL → typed executable representation → runtime monitor — is the gap LabGuard addresses. Three components:

1. **LabGuard-IR**: typed executable intermediate representation for safety rules
2. **LabGuard-Grounder**: NL → IR translator; 79.4 task-scope F1, generalizes to unseen rule sources
3. **LabGuard Pipeline**: compiles IR instances into runtime monitors deployed at the controller boundary

Key results (LabUtopia, ACT controllers): unsafe events 39.5% → 23.8%; interventions < 0.5% (task success preserved). Abstract only.

## Position in the agentic safety stack

This concept fills the **specification input layer** of the wiki's agentic safety architecture:

1. **NL compilation (this concept)** — human-readable rules → typed executable representation → runtime monitors at the controller boundary
2. **[[containment-verification]]** — deductive formal proof that a framework enforces a boundary policy for all possible model actions, independent of alignment
3. **[[conformal-policy-control]]** — deployment-time probabilistic constraint: conformal calibration on reference-policy data converts a declared risk tolerance into a binding behavioral-deviation bound

The three are complementary: NL compilation is the specification input layer; containment verification is the proof layer; conformal policy control is the deviation-constraint layer. Together they define: specify safely (NL compilation) → prove safe at boundary (containment) → bound runtime deviation (CPC).

## Connections

- [[jarvis]] — paper #57 in the JARVIS multi-agent cluster; applies to any JARVIS agent action boundary where safety rules exist in human-readable specifications
- [[auctus-systems-and-ops]] — any Auctus client deliverable where compliance or safety rules exist in human-readable form (SOPs, regulations, manuals) and must be machine-enforced in a deployed agentic system; the compilation pipeline is a delivery design pattern
- [[containment-verification]] — the formal proof layer this feeds
- [[conformal-policy-control]] — the probabilistic deviation-constraint layer in the same stack
