---
title: Cross-Source Conflation
type: concept
created: 2026-08-29
last_updated: 2026-08-29
sources: [2026-08-29-provenanceguard-source-aware-factuality-verification-for-mcp]
tags: [mcp, factuality, source-attribution, provenance, evaluation]
status: stub
---

# Cross-Source Conflation

Failure mode in MCP-grounded LLM agents where a claim is **supported by some source in the tool output set but attributed to the wrong source**. Named and formalized by the ProvenanceGuard paper (arXiv:2606.18037).

Standard pooled-evidence factuality metrics test: "is this claim supported somewhere in the retrieved evidence?" Cross-source conflation passes that test while failing the orthogonal question: "is this claim attributed to the correct source?"

The failure becomes critical in regulated or multi-stakeholder domains (healthcare, legal, financial) where **who said what** is as important as **whether something was said**.

## Why it matters for MCP agents

MCP (Model Context Protocol) agents query heterogeneous tool sources in a single session — search, APIs, databases, clinical records, formulary tools. When the agent synthesizes an answer, it implicitly attributes each claim to a source. If two sources contain overlapping but distinct claims (semantically close evidence), conflation is likely even when pooled factuality is high.

ProvenanceGuard's multi-source benchmark finding confirms this: block F1 holds at 0.846, but source-plus-relation accuracy drops to 0.229 when sources are semantically close — the detection mechanism can flag a problem but cannot always pinpoint the exact source.

## Connections

- [[agentic-evaluation]] — D47 in the JARVIS agentic-evaluation hierarchy; provenance-aware factuality evaluation as an independent dimension
- [[eval-safety-gap]] — instance of proxy-target divergence: pooled-evidence correctness is the proxy; provenance-accurate attribution is the target
- [[hallucination-detection-uq]] — complementary failure mode: hallucination = claim not supported anywhere; cross-source conflation = claim supported somewhere but attributed incorrectly
- [[jarvis]] — JARVIS is an MCP-heavy system; cross-source conflation risk is live at every multi-tool session boundary
- [[auctus-systems-and-ops]] — any Auctus MCP-grounded client deliverable requires provenance-aware verification alongside pooled factuality gating
- [[2026-08-29-provenanceguard-source-aware-factuality-verification-for-mcp]] — founding source

# TODO: source needed

Full paper text (arXiv:2606.18037) for quantitative breakdown by source-proximity regime and repair strategy details.
