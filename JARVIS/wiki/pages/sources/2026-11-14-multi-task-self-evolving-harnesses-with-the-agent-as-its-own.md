---
title: "Multi-Task Self-Evolving Harnesses with the Agent as Its Own Optimizer"
type: source
created: 2026-11-14
last_updated: 2026-11-14
source_id: 2026-11-14-multi-task-self-evolving-harnesses-with-the-agent-as-its-own
raw: raw/web/2026-11-14-multi-task-self-evolving-harnesses-with-the-agent-as-its-own.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2609.38372
sources: []
tags: [agentic-evaluation, self-evolving-harnesses, harness-optimization, multi-task, recursive-self-improvement]
status: draft
---

# Multi-Task Self-Evolving Harnesses with the Agent as Its Own Optimizer

arXiv:2609.38372v2 (cs.AI). Abstract only. Code and evolved harnesses: https://github.com/xqkkk/self-evolving-harness.

## Summary

A self-evolving harness framework where the same frozen model plays two roles: solver (runs tasks on the current harness) and proposer (reads full run records and directly edits the harness). Prior self-evolving harness work used a separate proposer model on a human-designed harness, and evolved a separate harness per benchmark. This paper frames harness evolution as deep-learning training across two stages — multi-task pretraining (5 diverse benchmarks) and continual training — to address both the proposer-separation limitation and the per-benchmark overfitting problem.

Starting from a 49-line seed harness: GLM-5.3 and GPT-5.6 Sol evolved harnesses gain ~5 points on in-distribution benchmarks. Training and held-out tasks are strictly separated; five additional out-of-distribution benchmarks never seen during evolution are used for generalization measurement.

Mechanisms that emerged during evolution: output truncation, history compaction, completion checks, independent review, visual inspection.

## Key claims

- **load-bearing**: "Starting from a 49-line seed harness, the harnesses evolved by GLM-5.3 and GPT-5.6 Sol gain about 5 points on the in-distribution benchmarks, matching or exceeding Claude Code and Codex, and the GPT-5.6 Sol harness is on par with Codex on five out-of-distribution benchmarks." — harness self-evolution from a 49-line seed reaches the Claude Code / Codex tier on both in-distribution and held-out benchmarks.
- Continual training on Claw-Eval in the second stage then lifts GPT-5.6 Sol and GLM-5.3-Flash above Codex and Claude Code.
- The same frozen model acting as its own proposer can discover generalizable harness improvements — the solver-proposer separation that prior work assumed necessary is not required.
- Emerged mechanisms (output truncation, history compaction, completion checks, independent review, visual inspection) are interpretable improvements, not opaque search artifacts.

## Quotes worth preserving

> "A harness is the code around a language-model agent that organizes prompts, calls tools, manages context, and controls execution."

> "We propose a framework close to recursive self-improvement: the same frozen model, on the same version of the harness, first solves tasks as the solver and then, as the proposer, reads the complete run records and directly edits the harness that runs it."

> "We frame the evolution process as deep-learning training with two stages, multi-task pretraining and continual training."

## Partial update to D49 (arXiv:2607.12227)

[[2026-08-29-rethinking-the-evaluation-of-harness-evolution-for-agents]] (D49) made two critiques of prior harness evolution work: (1) no matched-budget test-time scaling comparison, and (2) shared-benchmark overfitting (search and evaluation use the same benchmark). This paper directly addresses critique (2) via strict in/out task separation and 5 OOD benchmarks — and demonstrates OOD generalization, partially contradicting D49's "limited generalization" claim. Critique (1) is not addressed in the abstract; the paper does not report a matched-budget TTS comparison. D49's generalization critique is thus weakened but its TTS-baseline critique remains open.

## Connections

- [[auctus-systems-and-ops]] — **D142 in [[agentic-evaluation]]. Auctus delivery surface #157. Paper #232 in JARVIS cluster.** For Auctus client builds deploying multi-step AI agents: the multi-task self-evolution framework is the architecture to cite when a client wants evidence that harness quality compounds over time without model upgrades; the 49-line seed → Claude Code/Codex parity result quantifies the design leverage available from harness optimization alone; the two-stage (pretraining + continual) pattern is directly applicable to Auctus agent deployments that evolve over client-specific task distributions; design rule: stage harness evolution across diverse tasks before fine-tuning on client-specific tasks to avoid overfitting the proposer. D49 caveat: matched-budget TTS comparison still missing from the literature — if a client asks whether evolution gains exceed TTS gains, cite D49 as the open question.
- [[jarvis]] — JARVIS is a harness system. The self-evolution mechanisms that emerged (output truncation, history compaction, completion checks, independent review) are identifiable optimizations that JARVIS's own harness could adopt directly, independent of running the full evolution pipeline. The 49-line seed → mature harness trajectory suggests current JARVIS prompt templates have head room that systematic run-record analysis could expose. Paper #232 in JARVIS cluster.
- [[self-evolving-harnesses]] — founding source for this concept.
- [[harness-induced-belief-divergence]] — sibling topic. Belief-divergence measures how much harness choice shapes agent behavior when model and task are fixed; this paper measures how much self-generated harness edits can close the performance gap to frontier systems. The same underlying fact — harness matters as much as model — appears from two angles.
- [[agentic-evaluation]] — D142. Multi-task harness evaluation with strict in/out separation and 5 OOD benchmarks; uses Claw-Eval in continual training stage.
- [[claw-eval]] — used as the continual training target in the second-stage evolution; GPT-5.6 Sol and GLM-5.3-Flash exceed Codex and Claude Code on Claw-Eval after stage 2.
- [[openjiuwen]] — openJiuwen (D127) is a manually-designed runtime-adaptive harness that reached 82.6% SWE-bench Verified. This paper is the automatic self-evolution counterpart. The two papers together span the full harness-design space: human-authored structural composability (openJiuwen) vs. model-authored iterative self-improvement (this paper).
- [[2026-08-29-rethinking-the-evaluation-of-harness-evolution-for-agents]] — D49; this paper's strict in/out separation and OOD results partially update D49's limited-generalization claim; D49's TTS-baseline critique remains open.
