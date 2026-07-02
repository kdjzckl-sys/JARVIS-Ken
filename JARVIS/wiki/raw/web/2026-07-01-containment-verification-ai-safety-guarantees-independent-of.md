---
title: "Containment Verification: AI Safety Guarantees Independent of Alignment"
source: "https://arxiv.org/abs/2605.09045"
author:
published:
created: 2026-07-01
description:
tags:
  - "clippings"
  - "auto-feed"
---

## Containment Verification: AI Safety Guarantees Independent of Alignment

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2605.09045_

arXiv:2605.09045v2 Announce Type: replace 
Abstract: Agentic frameworks are the software layer through which AI agents act in the world. Existing safety methods intervene on the model and therefore remain conditional on unverifiable properties of learned behavior. We introduce containment verification, which locates safety guarantees in the agentic framework itself. Under havoc oracle semantics, the AI is modeled as an unconstrained oracle over the framework's typed action space, and the verified containment layer must enforce the boundary policy for every typed action value the AI can emit. For boundary-enforceable properties, expressed over modeled boundary events, action arguments, and state, we prove a universal guarantee by forward-simulation refinement and mechanize it in Dafny. We instantiate the paradigm by verifying PocketFlow, a minimalist agentic LLM framework, and use an agentic synthesis pipeline to generate the specification, operational model, and refinement proof under an information barrier against tautological specifications. To our knowledge, this is the first deductive formal verification of an agentic framework. The guarantee is independent of alignment because it quantifies over the framework's typed action boundary rather than over model behavior.
