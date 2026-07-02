---
title: "GameDevBench: Evaluating Agentic Capabilities Through Game Development"
type: source
created: 2026-07-02
last_updated: 2026-07-02
sources: []
raw: raw/web/2026-07-02-gamedevbench-evaluating-agentic-capabilities-through-game-de.md
source_id: 2026-07-02-gamedevbench-evaluating-agentic-capabilities-through-game-de
author: unknown
published: 2026
url: https://arxiv.org/abs/2602.11103
tags: [agentic-evaluation, benchmarking, multimodal, game-development, coding-agents]
status: draft
---

# GameDevBench: Evaluating Agentic Capabilities Through Game Development

First benchmark for evaluating AI agents on game development tasks. 333 tasks derived from web and video tutorials require agents to navigate large, dense codebases while manipulating intrinsically multimodal assets — shaders, sprites, and animations — within a visual game scene. Tasks are substantially harder than prior software development benchmarks: the average solution requires more than three times the lines of code and file changes. The paper identifies multimodal complexity as the primary capability bottleneck and introduces two simple image- and video-based feedback mechanisms that consistently improve agent performance across the board.

## Key claims

- **load-bearing**: Best agent and method solves only 53.8% of 333 tasks — current frontier coding agents, even with multimodal inputs, struggle with game development.
- Success rate drops from 51.4% on gameplay-oriented tasks to 33.0% on 2D graphics tasks — multimodal complexity (visual asset manipulation) is the dominant performance predictor. (abstract only — inter-task comparison methodology not detailed)
- Average solution requires >3x lines of code and file changes vs prior software development benchmarks. (comparison class not specified — abstract only)
- Two simple image- and video-based feedback mechanisms consistently improve performance across agents: GPT-5.4 improves from 41.1% to 52.0% with visual feedback. (abstract only — one paper)

## Quotes worth preserving

> "Despite rapid progress on coding agents, progress on their multimodal counterparts has lagged behind. A key challenge is the scarcity of evaluation testbeds that combine the complexity of software development with the need for deep multimodal understanding."

> "Agents struggle with game development, with the best agent and method solving only 53.8% of tasks."

> "We find a strong correlation between perceived task difficulty and multimodal complexity, with average success rate dropping from 51.4% on gameplay-oriented tasks to 33.0% on 2D graphics tasks."

## Connections

- [[jarvis]] — entity; paper #26 in JARVIS multi-agent cluster; visual feedback finding applies to any JARVIS coding agent dispatch touching visual assets or complex multimodal software
- [[auctus-systems-and-ops]] — entity; capability design insight for Auctus multimodal agent builds; visual feedback as a remediation pattern for visually complex software dev tasks
- [[agentic-evaluation]] — concept hub this source extends; adds multimodal software development as a new evaluation domain complementing the five-layer evaluation hierarchy
- [[gui-agent-domain-bias]] — companion finding: GUIDE (arXiv:2603.26266) identifies domain-specific visual context as a capability bottleneck for GUI agents; GameDevBench identifies the same bottleneck for multimodal software dev agents; visual feedback (this paper) and Video-RAG domain injection (GUIDE) are parallel remediation approaches to the same root problem
