---
title: "Isolation as a First-Class Principle for LLM-Agent System Safety: Concepts, Taxonomy, Challenges and Future Directions"
type: source
created: 2026-09-03
last_updated: 2026-09-03
source_id: 2026-09-03-isolation-as-a-first-class-principle-for-llm-agent-system-sa
raw: raw/web/2026-09-03-isolation-as-a-first-class-principle-for-llm-agent-system-sa.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2607.12406
sources: []
tags: [ai-safety, llm-agents, isolation, multi-agent, prompt-injection]
status: stub
---

# Isolation as a First-Class Principle for LLM-Agent System Safety

arXiv:2607.12406v2 (cs.AI). Survey paper treating isolation as a first-class design principle for LLM-agent system safety. Abstract only.

## Summary

The paper argues that the current safety literature is fragmented across attack types, applications, and benchmarks in a way that obscures a common structural root. Prompt injection, tool misuse, and memory poisoning are not three separate problems — they are three instances of the same problem: isolation loss at a specific boundary. The paper proposes a boundary-centric taxonomy to make this visible, identifies where isolation first breaks and how compromise propagates, and outlines a research agenda for isolation-by-construction in future agent systems.

## Key claims

- **load-bearing**: "Failures such as prompt injection, tool misuse, and memory poisoning often share the same structural cause" — loss of isolation at a specific boundary — and "spread through an agent workflow" via cross-boundary propagation.
- Five-boundary taxonomy organizes the entire LLM-agent safety surface: (1) user-agent boundary, (2) agent-tool boundary, (3) agent-execution boundary, (4) agent-agent boundary, (5) system-environment boundary.
- A boundary-centric view identifies where isolation first fails, how compromise propagates across subsequent boundaries, and which defenses are most relevant at each interface.
- Research agenda: isolation-by-construction — safety requirements built into agent architectures structurally, not patched on top.

## Quotes worth preserving

> "Safety is no longer only about input–output content alignment. It also concerns system behavior and real-world execution outcomes."

> "We treat isolation as a first-class principle for LLM-agent system safety. By isolation, we refer to the separation of user inputs, tool access, execution channels, inter-agent communication, and environment-originated context."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #50: any multi-agent Auctus deliverable should be audited against all five boundary axes, not just the agent-tool / agent-execution boundary that most existing checklists cover; the taxonomy makes user-agent (prompt injection into the system prompt) and agent-agent (cross-agent poisoning) gaps explicit; paper #124 in JARVIS cluster
- [[jarvis]] — JARVIS's multi-agent dispatch layer crosses all five boundaries; the isolation taxonomy is the missing cross-boundary audit vocabulary for JARVIS architecture reviews; paper #124 in JARVIS cluster
- [[containment-verification]] — seventh source; the isolation taxonomy provides the cross-boundary framing layer above the six-layer safety stack; maps each stack layer to the boundary axis it addresses and surfaces the user-agent and agent-agent axes not yet covered
- [[llm-agent-isolation-taxonomy]] — founding source for this concept page
