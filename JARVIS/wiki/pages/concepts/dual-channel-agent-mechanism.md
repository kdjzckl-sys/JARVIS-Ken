---
title: Dual-Channel Agent Mechanism
type: concept
created: 2026-08-26
last_updated: 2026-08-26
sources: [2026-08-26-strokeguard-a-multi-agent-guided-system-for-prehospital-stro]
tags: [multi-agent, architecture, separation-of-concerns, clinical-ai]
status: stub
---

# Dual-Channel Agent Mechanism

Architecture pattern that assigns two orthogonal responsibilities to separate agent channels rather than conflating them in a single agent:

- **Channel A (formal assessment)**: executes the structured scoring or decision logic — what the system is officially measuring (e.g., facial palsy, arm weakness, speech impairment in FAST screening).
- **Channel B (procedural support)**: manages the user interaction layer — step prompts, error correction, real-time feedback, guidance.

Founding source: StrokeGuard (arXiv:2608.24555, paper #99 in JARVIS multi-agent cluster). Single-agent systems have limited "procedural fault tolerance and user guidance capability" because the same agent must simultaneously track formal assessment state and provide contextual user guidance — two tasks with conflicting error-handling requirements.

Supporting mechanisms in StrokeGuard: state-machine control (defined, recoverable stage transitions) + stage-local fallback recovery (errors handled locally without restarting the full session) + constrained pretrained video modules for stage-specific scoring (formal assessment delegated to specialized sub-models rather than a single LLM).

## Relation to adjacent concepts

- **Separation of concerns** at the agent level: the dual-channel pattern is the multi-agent instantiation of the software-engineering principle that a module should have a single responsibility. Here, "module" = agent channel.
- **Stage-local fallback recovery** complements the dual-channel split: even after separating channels, individual stages within the assessment channel need local error containment without aborting the full session.
- Contrast with single-agent systems that mix assessment and guidance: any assessment error triggers a guidance failure and vice versa.

## JARVIS / Auctus application

JARVIS dispatch chains often conflate formal scoring logic (does a lead qualify for outreach?) with procedural guidance (what step does the agent take next?). The dual-channel pattern is a design option when these two functions have different error profiles or different update cadences. Auctus healthcare-front-office builds may face an analogous split: clinical decision logic (intake pre-fill accuracy, appointment eligibility) vs. patient-facing interaction flow (step prompts, clarification).

## Related

- [[mates-9-evaluation]] — the UX evaluation scale co-introduced with this pattern in StrokeGuard
- [[agentic-evaluation]] — D38: domain-specific UX evaluation of multi-agent guided tasks
- [[jarvis]] — dispatch architecture context
- [[auctus-systems-and-ops]] — healthcare delivery surface #25
- [[healthcare-front-office]] — the Auctus sub-vertical most likely to instantiate this pattern
- [[2026-08-26-strokeguard-a-multi-agent-guided-system-for-prehospital-stro]] — founding source
