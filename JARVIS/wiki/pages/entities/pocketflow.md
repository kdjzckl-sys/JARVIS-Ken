---
title: PocketFlow
type: entity
created: 2026-07-01
last_updated: 2026-07-01
sources: [2026-07-01-containment-verification-ai-safety-guarantees-independent-of]
tags: [agentic-framework, llm, software]
status: stub
---

# PocketFlow

A minimalist agentic LLM framework. First agentic framework to be formally verified via deductive containment verification (arXiv:2605.09045). One source, abstract only — treat as preliminary.

## What it is

PocketFlow is the instantiation target in the containment verification paper — the paper generates the specification, operational model, and forward-simulation refinement proof for PocketFlow via an agentic synthesis pipeline operating under an information barrier (preventing tautological specs).

Minimalist framing is deliberate: a smaller typed action space makes formal verification more tractable. PocketFlow serves as the reference case for what containment verification looks like in a minimal agentic LLM framework.

## Connections

- [[containment-verification]] — PocketFlow is the framework instantiated in the founding verification; the two are defined together
- [[jarvis]] — JARVIS is a more complex agentic framework; PocketFlow is the reference case showing containment verification is feasible in a minimal system; JARVIS's dispatch layer is a candidate for the same treatment at larger scale
