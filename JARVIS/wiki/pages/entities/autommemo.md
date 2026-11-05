---
title: AutoMMemo
type: entity
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-learning-to-learn-from-multimodal-experience]
tags: [llm-agents, memory, multimodal, program-search]
status: stub
---

# AutoMMemo

Framework for multimodal agents to automatically design their own memory mechanisms. arXiv:2605.16857. Code: https://github.com/XingYuSSS/AutoMMemo.

Represents each memory mechanism as an **executable memo program** — a program that defines how past episodes are stored, organized, and retrieved. Discovers effective programs through iterative update-then-retrieve evaluation, reflection-guided mutation, and budget-aware tree search. Founding source for the adaptive-memory-design axis in [[conversational-memory]].

# TODO: source needed

Full paper needed for numerical benchmark results on GUI/Web navigation and multimodal visual reasoning tasks.

## Connections

- [[jarvis]] — primary deployment context; adaptive memo-program search is a candidate upgrade for JARVIS subagent memory design
- [[auctus-systems-and-ops]] — Auctus delivery surface #131
- [[conversational-memory]] — 21st axis (adaptive memory design)
- [[programmatic-memory-agents]] — parent paradigm; AutoMMemo extends programmatic memory to multimodal settings

## Sources

- [[2026-11-05-learning-to-learn-from-multimodal-experience]] — founding source; abstract only
