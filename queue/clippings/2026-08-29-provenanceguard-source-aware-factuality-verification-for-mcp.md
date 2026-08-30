---
source_id: 2026-08-29-provenanceguard-source-aware-factuality-verification-for-mcp
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-08-29-provenanceguard-source-aware-factuality-verification-for-mcp.md
queued: 2026-08-29 20:13:22
status: ingested
---

# Brief: ProvenanceGuard - Source Attribution as Factuality Axis

- **Source.** arXiv:2606.18037v3. ProvenanceGuard: source-aware verifier for MCP-grounded answers that detects when claims are supported by evidence but misattributed to wrong sources; evaluated on 281 medical-domain agent traces with 361 human-verified labels.
- **Strongest claim.** "Source attribution is an independent axis for factuality verification in MCP-based agents"; cross-source conflation (correct claim, wrong source) is a distinct failure mode orthogonal to standard support-checking; achieves 0.858 source accuracy on held-out traces.
- **Touches.** [[agentic-evaluation]], [[eval-safety-gap]], [[jarvis]], [[auctus-systems-and-ops]].
- **If right, what changes.** Extends [[eval-safety-gap]] with a new orthogonal axis (source attribution vs. factuality support); source-blind baselines systematically miss this failure mode.
- **Recommendation.** INGEST (blocks a real MCP-agent failure mode; advances agentic-evaluation thread; Kenneth runs MCP agents).

INGESTED – provenanceguard-source-aware-factuality-verification-for-mcp (touched 2 pages: [[eval-safety-gap]], [[agentic-evaluation]])
