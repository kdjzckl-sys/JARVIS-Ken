---
title: "GUIDE: Resolving Domain Bias in GUI Agents through Real-Time Web Video Retrieval and Plug-and-Play Annotation"
type: source
created: 2026-07-01
last_updated: 2026-07-01
source_id: 2026-07-01-guide-resolving-domain-bias-in-gui-agents-through-real-time
raw: raw/web/2026-07-01-guide-resolving-domain-bias-in-gui-agents-through-real-time.md
author: unknown (not in abstract)
published: unknown
url: https://arxiv.org/abs/2603.26266
sources: []
tags: [gui-agents, rag, domain-adaptation, computer-use, multi-agent]
status: draft
---

# GUIDE: Resolving Domain Bias in GUI Agents via Video-RAG

arXiv:2603.26266v3 (replace). cs.AI. Abstract only — full paper not clipped.

GUI agents built on large vision-language models suffer domain bias: strong general interface understanding (from broad pretraining) but weak familiarity with domain-specific software workflows and UI layouts. GUIDE (GUI Unbiasing via Instructional-Video Driven Expertise) resolves this training-free via a plug-and-play retrieval-augmented pipeline that autonomously acquires domain-specific expertise from web tutorial videos at inference time. Two innovations: a subtitle-driven Video-RAG retrieval pipeline and an inverse-dynamics automated annotation pipeline. Tested on OSWorld across both multi-agent and single-model agent architectures.

## Key claims

- **GUI agents exhibit significant domain bias** — insufficient exposure to domain-specific software operation data during training limits real-world task performance on unfamiliar applications. Two manifestations: planning bias (unfamiliar workflows) and grounding bias (unfamiliar UI element layouts). **load-bearing** as the problem framing.
- Video-RAG pipeline: subtitle-driven, three-stage progressive retrieval — domain classification → topic extraction → relevance matching — to identify task-relevant tutorial videos from the web without manual curation.
- Automated annotation via *inverse dynamics paradigm*: consecutive keyframes enhanced with UI element detection are fed into VLMs, which infer the required planning and grounding knowledge; knowledge is injected into corresponding agent modules (planning module + grounding module).
- **"Consistently yields over 5% improvements and reduces execution steps — without modifying any model parameters or architecture."** Architecture-agnostic: works as a plug-and-play component for both multi-agent systems and single-model agents.
- Validated on OSWorld benchmark (one source, abstract only — treat as preliminary).

## Connections

- [[jarvis]] — computer use sits in the JARVIS capability stack (CLAUDE.md §6: "last resort, when the task lives in a local app with no connector and no web surface"); playwright MCP is the headless GUI automation path; the Video-RAG pattern (retrieve domain-specific procedural knowledge to ground agent behavior in unfamiliar software) is directly applicable when JARVIS agents must navigate client-specific or legacy UI surfaces. Paper #23 in the JARVIS multi-agent cluster.
- [[auctus-systems-and-ops]] — GUI/computer-use automation for business workflows (navigating client ERP/CRM/legacy UIs, extracting data from proprietary applications) is a natural Auctus service extension; GUIDE offers a training-free path to domain-adapt agents for client-specific software without retraining. Capability insight — does not add a new numbered delivery checklist surface.
- [[gui-agent-domain-bias]] — this source is the founding entry for the concept; the domain bias problem definition + inverse-dynamics annotation approach are the core contribution.
- [[agentic-evaluation]] — OSWorld is a standard benchmark for GUI agent evaluation; this paper adds GUI domain adaptation as an axis.
