---
title: "PalmClaw: A Native On-Device Agent Framework for Mobile Phones"
type: source
created: 2026-07-15
last_updated: 2026-07-15
sources: []
tags: [mobile-agents, on-device, agent-framework, arXiv, cs-AI]
status: draft
raw: raw/web/2026-07-15-palmclaw-a-native-on-device-agent-framework-for-mobile-phone.md
source_id: 2026-07-15-palmclaw-a-native-on-device-agent-framework-for-mobile-phone
author: unknown (not named in abstract)
published: 2026-07-15
url: https://arxiv.org/abs/2607.13027
---

# PalmClaw: A Native On-Device Agent Framework for Mobile Phones

arXiv:2607.13027v1 (cs.AI). Announced 2026-07-15. Open-source code at https://github.com/ModalityDance/PalmClaw. Abstract only — full paper not clipped. Paper #42 in the JARVIS multi-agent cluster.

## Summary

Most LLM agent systems run on desktops or servers and address the mobile environment via GUI actions (tap, swipe, type) — long, interface-dependent sequences that cannot directly access device capabilities and make execution boundaries difficult to define. PalmClaw is an open-source framework that runs natively on mobile phones, managing sessions, memory, skills, tools, and the agent loop directly on device. It exposes device capabilities as "device tools" with explicit arguments, structured results, and clearly defined execution boundaries — as opposed to emulating GUI actions. Benchmarks show an 11.5% relative improvement in task success and a 94.9% reduction in completion time over the strongest baseline, with lower setup burden.

## Key claims

- **load-bearing**: **"11.5% relative improvement in task success and a 94.9% reduction in completion time over the strongest baseline"** — core empirical result from native device-tool execution vs GUI-action chains. Abstract only; task domain, dataset, and baseline identity not specified. Treat as directionally strong until full paper reviewed.
- Mobile devices are important agent environments because they are "widely accessible and contain users' data, sensors, and daily-use applications" — but existing mobile agents are stuck in the GUI-action paradigm.
- The critical design move: exposing device capabilities as tools with explicit arguments and **structured results** + **clearly defined execution boundaries** (not opaque GUI effects). This is the same execution-boundary principle underlying [[containment-verification]], applied at the device capability layer rather than the agentic framework layer.
- Manages the full agent loop on-device: sessions, memory, skills, tools, agent loop. Not a thin client offloading to a server.

## Quotes

> "Existing mobile agents mainly operate smartphones through graphical user interface (GUI) actions such as tapping, swiping, and typing, which often form long, interface-dependent sequences, cannot directly access device capabilities, and make execution boundaries difficult to define."

> "PalmClaw exposes device capabilities as device tools with explicit arguments, structured results, and clearly defined execution boundaries. This design enables agents to use mobile capabilities directly while keeping each action explicit and controlled."

## Connections

- [[jarvis]] — JARVIS hosts an LLM agent fleet; native on-device agent loops + execution boundaries are a design axis for JARVIS agent architecture and deployment targets
- [[auctus-systems-and-ops]] — any Auctus multi-agent client deliverable that requires mobile interaction (field-sales tools, property visit assistants, mobile intake workflows) benefits from the native device-tool pattern vs GUI-action chains
- [[on-device-mobile-agents]] — founding source for this concept stub
- [[containment-verification]] — execution boundaries are the shared construct; containment verification (arXiv:2605.09045) enforces boundaries at the agentic framework layer via formal verification; PalmClaw enforces them at the device capability layer via typed tool signatures — complementary instantiations of the same design principle
