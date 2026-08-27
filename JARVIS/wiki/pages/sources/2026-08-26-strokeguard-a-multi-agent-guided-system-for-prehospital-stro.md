---
title: "StrokeGuard: A Multi-Agent Guided System for Prehospital Stroke Assessment (arXiv:2608.24555)"
type: source
created: 2026-08-26
last_updated: 2026-08-26
sources: []
raw: raw/web/2026-08-26-strokeguard-a-multi-agent-guided-system-for-prehospital-stro.md
source_id: 2026-08-26-strokeguard-a-multi-agent-guided-system-for-prehospital-stro
author: unknown
published: 2026-08-26
url: https://arxiv.org/abs/2608.24555
tags: [multi-agent, healthcare, stroke-assessment, clinical-ai, ux-evaluation]
status: stub
---

# Brief: StrokeGuard — Multi-Agent Guided Prehospital Stroke Assessment

- **Source.** arXiv:2608.24555v1 (cs.AI), auto-clipped 2026-08-26; authors unnamed in clip; publication date not given in frontmatter.
- **Strongest claim.** "StrokeGuard improves the MATES-9 total score over a paper FAST-style form by 10.83 points, corresponding to a 23.8% relative increase" — dual-channel agent mechanism + state-machine control + stage-local fallback recovery as the architectural enablers.
- **Touches.** [[jarvis]], [[auctus-systems-and-ops]], [[healthcare-front-office]]; new stubs [[dual-channel-agent-mechanism]], [[mates-9-evaluation]]; D38 in [[agentic-evaluation]].
- **If right, what changes.** Additive — real-world validation that multi-agent architectural separation of concerns (formal assessment vs. procedural support) improves non-clinical user performance in a clinical screening context; no existing wiki claim contradicted.
- **Recommendation.** INGEST — fits multi-agent cluster; directly relevant to Auctus healthcare delivery surface; introduces two new reusable concepts.

---

## Summary

StrokeGuard is a multi-agent system for prehospital stroke screening. Problem: FAST-based scales (Facial palsy, Arm weakness, Speech impairment, Time) are standard for emergency screening, but non-clinical users in home and community settings make inaccurate descriptions, miss symptoms, and struggle with procedure — producing biased results.

Architecture: **dual-channel agent mechanism** separating two orthogonal responsibilities:
- Channel A (assessment agent): formal FAST evaluation — face, arm, speech function scoring.
- Channel B (procedural support agent): step prompts, error correction, real-time feedback.

Supporting mechanisms: state-machine control, stage-local fallback recovery, constrained pretrained video assessment modules for stage-specific scoring, and structured report generation with evidence source records.

Evaluation uses **MATES-9** — an exploratory UX scale for measuring user experience in multistep AI-guided tasks. In a simulated prehospital scenario, StrokeGuard scores 10.83 points higher than a paper FAST form (23.8% relative increase).

Paper #99 in the JARVIS multi-agent cluster. Abstract only.

## Key claims

- **load-bearing**: StrokeGuard improves MATES-9 total score by 10.83 points over a paper FAST-style form — a 23.8% relative increase — in a simulated prehospital scenario.
- Dual-channel mechanism: separating formal assessment (face/arm/speech scoring) from procedural support (step prompts, error correction, feedback) overcomes the "procedural fault tolerance and user guidance" limitations of single-agent systems.
- State-machine control enables defined, recoverable stage transitions across assessment phases.
- Stage-local fallback recovery handles errors without restarting the full session — a robustness design distinct from simple retry loops.
- Stage-specific scoring is delegated to constrained pretrained video modules — not a single LLM reasoning over the full session.
- Target population: non-clinical users in home and community settings, not trained medical staff.

## Methodological note

Abstract-only. MATES-9 is described as "exploratory" — the scale itself may not be validated beyond this study. The 23.8% improvement is over a paper-form baseline, not over another AI system. Treatment setting is simulated, not field deployment. Claims are strong preliminary evidence, not clinical trial results.

## Connections

- [[jarvis]] — multi-agent separation-of-concerns pattern (dual-channel assessment vs. procedural support) is directly applicable to JARVIS dispatch designs where formal scoring and user guidance are currently conflated in a single agent call.
- [[auctus-systems-and-ops]] — Auctus healthcare-front-office wedge; dual-channel architecture as a delivery checklist surface (#25) for clinical-workflow multi-agent builds where procedural guidance must be decoupled from formal decision logic.
- [[healthcare-front-office]] — real-world multi-agent deployment in a clinical screening context validates the architectural approach for Auctus's healthcare sub-vertical.
- [[dual-channel-agent-mechanism]] — the architecture pattern this paper instantiates (new concept stub).
- [[mates-9-evaluation]] — the UX evaluation scale introduced by this paper for multistep AI-guided tasks (new concept stub).
- [[agentic-evaluation]] — D38: domain-specific UX evaluation of multi-agent guided clinical tasks.
