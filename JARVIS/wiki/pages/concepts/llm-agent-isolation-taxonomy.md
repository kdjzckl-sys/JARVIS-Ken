---
title: LLM-Agent Isolation Taxonomy
type: concept
created: 2026-09-03
last_updated: 2026-09-03
sources: [2026-09-03-isolation-as-a-first-class-principle-for-llm-agent-system-sa]
tags: [ai-safety, isolation, llm-agents, taxonomy, prompt-injection]
status: stub
---

# LLM-Agent Isolation Taxonomy

A boundary-centric organizing framework for LLM-agent system safety. Founding source: arXiv:2607.12406v2 (abstract only).

## Core idea

**Isolation** — the separation of user inputs, tool access, execution channels, inter-agent communication, and environment-originated context — is proposed as a first-class design principle for LLM-agent system safety. The key insight: prompt injection, tool misuse, and memory poisoning are not distinct failure classes. They are instances of the same structural failure — isolation loss at a specific boundary — and they propagate by crossing subsequent boundaries.

## The five boundaries

| Boundary | What it separates | Canonical failure when isolation breaks |
|---|---|---|
| **User-agent** | User inputs from agent system-prompt / instruction context | Prompt injection (attacker-controlled input modifies agent's instruction context) |
| **Agent-tool** | Agent action space from external tool capabilities | Tool misuse (agent invokes tool outside authorized scope) |
| **Agent-execution** | Agent-generated plans from real-world execution | Unvalidated execution of stale/infeasible proposals |
| **Agent-agent** | Communication between agents in a multi-agent system | Cross-agent poisoning (compromised sub-agent injects malicious payload into orchestrator) |
| **System-environment** | Agent system from environment-originated context | Memory poisoning (adversarial data in the environment contaminates persistent memory) |

## Relationship to the JARVIS safety stack

The [[containment-verification]] concept page documents a six-layer safety stack built up from individual papers in the JARVIS cluster. This taxonomy provides a cross-cutting audit vocabulary — each stack layer addresses one or more of the five boundaries:

| Stack layer | Primary boundary addressed |
|---|---|
| Formal boundary proof (containment verification, paper #18) | Agent-tool + agent-execution |
| NL specification compilation (LabGuard, paper #57) | Agent-tool (rule compilation to controller boundary) |
| Dynamic shielding (paper #87) | Agent-execution (specification evolution at runtime) |
| Stateful authorization / effect-lifecycle binding (AID-Guard, paper #92) | Agent-execution (delivery idempotency) |
| Trust-domain isolation (PES, paper #108) | User-agent + agent-execution |
| Admission gating (Mnemosyne ATP, paper #119) | Agent-tool + agent-execution |

**Gap visible from the taxonomy**: the existing six-layer stack has no dedicated layer for the **agent-agent** boundary (cross-agent poisoning) or the **system-environment** boundary (memory poisoning as an environmental attack, distinct from model-level memory issues). Those are the open axes.

## TODO: source needed

No primary experimental source covers the agent-agent and system-environment boundaries in the JARVIS cluster yet. [[2026-07-31-the-capability-paradox-how-smarter-auditors-make-multi-agent]] (semantic hijacking) is the closest existing source for the agent-agent boundary — worth linking once confirmed.

## Connections

- [[containment-verification]] — the six-layer safety stack; this taxonomy is the cross-boundary framing layer above it
- [[auctus-systems-and-ops]] — the taxonomy is the audit vocabulary for multi-agent Auctus deliverables; Auctus delivery surface #50
- [[jarvis]] — JARVIS's dispatch layer crosses all five boundaries; this taxonomy is the missing audit vocabulary for JARVIS architecture reviews
- [[persona-execution-separation]] — addresses user-agent boundary (instruction leakage across trust domains)
- [[agentic-transaction-processing]] — addresses agent-tool / agent-execution boundary (admission gating)
