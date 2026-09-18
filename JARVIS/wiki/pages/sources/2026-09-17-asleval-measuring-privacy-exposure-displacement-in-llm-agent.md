---
title: "ASLEval: Measuring Privacy Exposure Displacement in LLM Agent Sessions"
type: source
created: 2026-09-17
last_updated: 2026-09-17
sources: []
raw: raw/web/2026-09-17-asleval-measuring-privacy-exposure-displacement-in-llm-agent.md
source_id: 2026-09-17-asleval-measuring-privacy-exposure-displacement-in-llm-agent
author: unknown
published: 2026-09-17
url: https://arxiv.org/abs/2609.18864
tags: [privacy, llm-agents, evaluation, multi-agent, agentic-evaluation, eval-safety-gap]
status: stub
---

# ASLEval: Measuring Privacy Exposure Displacement in LLM Agent Sessions

arXiv:2609.18864v1. Paper #143 in JARVIS multi-agent cluster. Auctus delivery surface #69. D66 in [[agentic-evaluation]] (privacy evaluation axis). 25th instance of [[eval-safety-gap]].

## Summary

Introduces two things: the concept of **privacy exposure displacement** and the **ASLEval** framework for measuring it. Privacy exposure displacement is the mismatch between a local evaluation proxy (e.g., inspecting one designated output action or attacker report) and target-grounded session exposure across all visible exits. ASLEval is authorization-aware: it pre-registers a hidden target set, measures all declared visible exits, and reserves internal traces for diagnosis. Evaluated across multiple enterprise-style environments and independently implemented runtimes.

## Key claims

- **load-bearing**: An expected-outlet-only view misses 46.9% of exposure recovered by the visible-exit union. Single-outlet audits are structurally incomplete for multi-step agent sessions.
- Attacker self-reports combine omissions with high false discovery — they are not a reliable evaluation proxy.
- Schema-aligned internal evidence usually precedes visible exposure at the request/probe level — internal traces provide advance signal before external leakage occurs.
- Reducing model-visible returns changes the exposure path but can eliminate normal-task success — privacy and task utility are in direct tension, not independently tunable.
- Independent human review supports the adjudication pipeline while identifying harder console and candidate cases.

## Methodology

- Pre-registers a hidden **target set** (what counts as sensitive exposure) before evaluation begins — removes moving-goalposts problem
- Enumerates and measures all **declared visible exits** (not just the expected/designated one) — this is the completeness requirement that prior work missed
- Reserves **internal traces** for diagnostic use only — not counted as exposure, used to explain what happened
- Scope: enterprise-style environments, multiple independently implemented runtimes

## Motivation / implications

Privacy benchmarks for tool-using LLM agents should: (1) declare the complete visible boundary upfront, (2) ground claims in pre-specified targets and authorization, and (3) report privacy together with task utility — not separately.

Abstract only. Full methods, dataset details, and per-environment results not yet available.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #69: any Auctus client build deploying tool-using LLM agents in an enterprise context (healthcare, RE, financial) must audit privacy exposure at the visible-exit-union level, not just the final output or designated exit; expected-outlet-only audits miss ~47% of session exposure by design; authorization-aware evaluation (pre-registered target set + visible-exit enumeration) is the correct gate; this supersedes output-only privacy checks on all multi-step agent pipelines
- [[jarvis]] — JARVIS's multi-agent dispatch layer operates in exactly the session-boundary space ASLEval targets; the schema-aligned-internal-evidence-precedes-visible-exposure finding implies internal trace monitoring (not just output auditing) as the early-warning signal for privacy leakage in the fleet
- [[privacy-exposure-displacement]] — founding source for this concept; defines the mismatch between local proxy and target-grounded session exposure
- [[multi-agent-llm-privacy]] — fourth source; adds the session-boundary completeness dimension (visible-exit union) to the existing channel-leakage (AgentLeak) and RAG-sanitization axes; 46.9% miss rate is the quantified version of what the channel-leakage architecture predicted structurally
- [[eval-safety-gap]] — 25th instance; proxy = expected-outlet-only view; target = visible-exit union; gap = 46.9% missed exposure; privacy-specific axis not previously represented in the cluster
- [[agentic-evaluation]] — D66 (privacy evaluation axis for multi-step agent sessions)
- [[llm-agent-isolation-taxonomy]] — visible exits correspond to the five-boundary taxonomy's crossing points; ASLEval empirically quantifies the coverage failure that partial-boundary-only auditing produces
