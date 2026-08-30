---
source_id: 2026-08-29-dianoia-diagnostic-decomposition-and-joint-optimization-for
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-08-29-dianoia-diagnostic-decomposition-and-joint-optimization-for.md
queued: 2026-08-29 08:04:36
status: ingested
---

# Brief: DIANOIA — Diagnostic Framework for Multi-Agent LLM Design

- **Source.** arXiv:2602.08586 (2026-08-29 auto-feed). Introduces DIANOIA: a diagnostic decomposition of multi-agent reasoning gain into three empirically measurable channels—coverage (role diversity), fidelity (execution-grounded verification), synthesis (composition).

- **Strongest claim.** "Practitioners still cannot predict which [multi-agent] design works for a new task or diagnose why one fails"—solved by identifying which channel is the bottleneck for your task and allocating tokens accordingly. Validated: ~5× token savings on MBPP, +4.6pp at matched cost.

- **Touches.** [[jarvis]], [[auctus-systems-and-ops]]; new territory—would create stubs for [[multi-agent-reasoning]], [[agent-design-patterns]].

- **If right, what changes.** Strengthens the case for systematic, diagnostic allocation of tokens in multi-agent design. Kenneth's JARVIS stack (chairman oversight → domain chiefs → specialized workers) maps directly to coverage/fidelity/synthesis, making this framework immediately applicable to ongoing architecture decisions.

- **Recommendation.** INGEST — framework directly applicable to JARVIS's multi-agent composition; empirically validated across four benchmarks; no contradictions.

INGESTED · 2026-08-29-dianoia-diagnostic-decomposition (touched 4 pages: 2 existing, 2 new stubs)
