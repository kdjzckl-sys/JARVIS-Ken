---
title: Self-Evolving Harnesses
type: concept
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-multi-task-self-evolving-harnesses-with-the-agent-as-its-own, 2026-08-29-rethinking-the-evaluation-of-harness-evolution-for-agents]
tags: [agentic-evaluation, harness-optimization, recursive-self-improvement, multi-task]
status: stub
---

# Self-Evolving Harnesses

A line of work where LLM agents automatically improve their own execution harnesses — the code that organizes prompts, calls tools, manages context, and controls execution — without changing the underlying model weights.

## Two-role architecture

The core design: one frozen model plays two roles — **solver** (runs tasks on the current harness) and **proposer** (reads run records and edits the harness). Prior work separated these roles (a different proposer model on a human-designed harness, evolving a different harness per benchmark). The key finding from arXiv:2609.38372 ([[2026-11-14-multi-task-self-evolving-harnesses-with-the-agent-as-its-own]]) is that the same model can serve both roles effectively.

## Multi-task pretraining + continual training

Framing harness evolution as two-stage deep-learning training: (1) multi-task pretraining across diverse benchmarks prevents per-benchmark overfitting; (2) continual training on a target benchmark for final performance. Starting from a 49-line seed harness, this yields harnesses on par with or exceeding Claude Code and Codex.

## Emerged optimization mechanisms

Mechanisms that emerged autonomously during evolution in arXiv:2609.38372:
- Output truncation
- History compaction
- Completion checks
- Independent review
- Visual inspection

These are interpretable, deployable improvements — not opaque search artifacts.

## Evaluation critique (D49)

[[2026-08-29-rethinking-the-evaluation-of-harness-evolution-for-agents]] (D49, arXiv:2607.12227) identified two structural problems with prior harness evolution evaluation: shared-benchmark overfitting (search and evaluation on the same benchmark) and missing matched-budget TTS baseline. The 2609.38372 paper addresses the overfitting critique via strict in/out separation and 5 OOD benchmarks; the TTS-baseline critique remains open in the literature.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #157; harness self-evolution is a design strategy for Auctus agent builds that need to compound over time without model upgrades; the two-stage pretraining + fine-tuning pattern maps to general-purpose initialization then client-specific continual training.
- [[jarvis]] — JARVIS is a harness system; the emerged mechanisms (output truncation, history compaction, completion checks, independent review) are actionable JARVIS harness improvements derivable from run-record analysis without running the full evolution pipeline.
- [[harness-induced-belief-divergence]] — sibling concept; belief-divergence measures harness influence on agent behavior when model is fixed; self-evolving harnesses measure how much self-generated edits can close the performance gap; both confirm harness design is as performance-critical as model selection.
- [[agentic-evaluation]] — D142 (2609.38372); D49 (2607.12227).
- [[openjiuwen]] — manually-designed runtime-adaptive harness (human counterpart to this automatic approach); together they span the harness-design space.

# TODO: source needed
Full-text of arXiv:2609.38372 for detailed benchmark tables, TTS comparison (if any), and mechanism analysis.
