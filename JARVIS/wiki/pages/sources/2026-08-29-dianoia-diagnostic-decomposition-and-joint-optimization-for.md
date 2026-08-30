---
title: "DIANOIA: Diagnostic Decomposition and Joint Optimization for Multi-Agent Reasoning"
type: source
created: 2026-08-29
last_updated: 2026-08-29
raw: raw/web/2026-08-29-dianoia-diagnostic-decomposition-and-joint-optimization-for.md
source_id: 2026-08-29-dianoia-diagnostic-decomposition-and-joint-optimization-for
author: unknown
published: 2026-08-29
url: https://arxiv.org/abs/2602.08586
sources: []
tags: [multi-agent, evaluation, reasoning, benchmarking, token-efficiency]
status: stub
---

# DIANOIA: Diagnostic Decomposition and Joint Optimization for Multi-Agent Reasoning

arXiv:2602.08586v4 (cs.AI). Auto-clipped from arXiv. Abstract only.

## Summary

DIANOIA introduces a diagnostic framework for multi-agent LLM systems that decomposes reasoning gain into three empirically measurable channels — coverage, fidelity, and synthesis — and derives a bottleneck-identification protocol from that decomposition. The protocol is instantiated as a multi-agent system whose three components mirror the channels: role-diverse proposers (coverage), execution-grounded verification (fidelity), and iterative synthesis. Evaluated on GSM8K, AIME-2025, MBPP, and BFCL-SP against strong multi-agent baselines under matched token budgets.

## Key claims

- **load-bearing**: "DIANOIA reframes multi-agent design as channel-aware resource allocation: diagnose which channel is the bottleneck for your task, then invest tokens accordingly." The field lacked a diagnostic framework with measurable primitives — DIANOIA provides the decomposition (coverage / fidelity / synthesis) and a protocol for identifying which channel is limiting a given task.
- The diagnostic protocol correctly identifies the bottleneck channel on every benchmark tested.
- Dominates the Pareto frontier on MBPP at ~5× token savings; reaches +4.6pp at matched cost.
- The DIANOIA-built system leads across models when the protocol is followed.
- Authors release code, adapters, diagnostic metrics, and a Claude Code skill at the paper's anonymous repository.

## Quotes

> "Multi-agent LLM systems consistently outperform single-agent baselines, yet practitioners still cannot predict which design works for a new task or diagnose why one fails. We argue this gap persists largely because the field lacks a diagnostic framework with measurable primitives and testable predictions."

> "DIANOIA reframes multi-agent design as channel-aware resource allocation: diagnose which channel is the bottleneck for your task, then invest tokens accordingly."

## Connections

- [[jarvis]] — JARVIS multi-agent fleet is an execution harness that spans all three DIANOIA channels; the diagnostic protocol applies to dispatch design (which channel is limiting JARVIS subagent throughput?)
- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #35; for multi-agent client deliverables, the coverage/fidelity/synthesis decomposition provides a diagnostic vocabulary for build QA and token-budget allocation
- [[agentic-evaluation]] — D44 in the evaluation hierarchy; introduces channel-aware bottleneck identification as a distinct evaluation axis for multi-agent systems
- [[multi-agent-channel-decomposition]] — concept hub for the coverage/fidelity/synthesis decomposition and the diagnostic protocol
