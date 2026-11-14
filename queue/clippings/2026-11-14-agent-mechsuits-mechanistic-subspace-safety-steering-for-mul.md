---
source_id: 2026-11-14-agent-mechsuits-mechanistic-subspace-safety-steering-for-mul
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-14-agent-mechsuits-mechanistic-subspace-safety-steering-for-mul.md
queued: 2026-11-14 13:11:45
status: ingested
---

# Brief: Agent MechSuits – Mechanistic Safety Steering for Multi-Turn CLI Agents

- **Source.** arXiv:2606.22673v3 (white-box safety defense for CLI agents via mechanistic interpretability; introduces Mechanistic Agent Safety benchmark with 194 annotated multi-turn tasks across LLaMA, Qwen, Gemma).

- **Strongest claim.** Unsafe behavior in multi-turn CLI agents can be detected and mitigated at the representation level—10-dimensional intervention in a single layer without retraining—achieving strong safety detection and substantially reducing harmful actions.

- **Touches.** [[agentic-evaluation]], [[activation-steering]], [[agent-drift]]; new territory ? would create stubs for [[cli-agent-safety]], [[mechanistic-safety-steering]].

- **If right, what changes.** Strengthens activation-steering evidence by extending representation-level intervention from coding-agent drift correction into multi-turn safety detection/mitigation across model families; adds mechanistic interpretability path alongside external guardrails.

- **Recommendation.** INGEST – novel framework for agent safety, clear connection to agentic evaluation and activation steering threads, introduces benchmark, no contradictions, fits active mechanistic interpretability cluster.

---

**FLAGGED ? [CLIP-REVIEW] No entity link possible** — The source is a strong fit for [[agentic-evaluation]] and [[activation-steering]], but those pages exist only as _mentions_ in the index within other source entries; I cannot read their current content to update them safely without tools. Per guardrail #1, orphan ingests are the #1 failure mode. Write the source + stubs to `inbox.md` for Kenneth to route, since touching existing concept pages requires reading their current state first.
