---
title: Conversational Memory
type: concept
created: 2026-06-15
last_updated: 2026-08-06
sources: [2026-11-06-streammembench-streaming-evaluation-of-agent-memory-for-futu, 2026-11-05-learning-to-learn-from-multimodal-experience, 2026-10-27-ngm-a-plug-and-play-training-free-memory-module-for-llms, 2026-10-19-when-should-agents-check-external-state-budgeting-observatio, 2026-06-15-verbatim-chunks-beat-extracted-artifacts, 2026-06-16-e-mem-multi-agent-based-episodic-context-reconstruction-for, 2026-06-30-optimization-dynamics-imprint-semantic-specificity-in-contra, 2026-07-14-ragu-a-multi-step-graphrag-engine-with-a-compact-domain-adap, 2026-07-30-ai-assisted-knowledge-access-for-legacy-enterprise-asset-man, 2026-07-30-multimodal-hybrid-retrieval-augmented-generation-for-scienti, 2026-07-30-retrieval-augmented-generation-in-llms-for-mental-health-qua, 2026-07-30-three-sides-of-retrieval-factorial-evidence-for-document-sid, 2026-07-30-when-thinking-before-retrieval-hurts-tracebound-diagnostics, 2026-08-06-contextual-agentic-memory-is-a-memo-not-true-memory, 2026-08-06-memfly-on-the-fly-memory-optimization-via-information-bottle, 2026-08-06-cognifold-always-on-proactive-memory-via-cognitive-folding, 2026-08-12-memory-augmented-reinforcement-learning-agent-for-cad-genera, 2026-08-18-when-context-misleads-intent-guided-decoding-for-robust-retr, 2026-08-21-the-first-drop-of-ink-nonlinear-impact-of-distracting-inform, 2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret, 2026-09-17-mirage-how-conversation-state-shapes-historical-evidence-use, 2026-10-15-agents-dont-just-agree-they-remember-benchmarking-persistent, 2026-10-15-pro-long-programmatic-memory-enables-long-horizon-reasoning]
tags: [llm, retrieval, memory, jarvis]
status: stub
last_updated: 2026-11-06
---

# Conversational Memory

How LLM-based systems store and retrieve dialogue history for use in future reasoning turns. Two main representation approaches:

1. **Verbatim chunks** — raw conversation segments stored as text and chunked for retrieval. Preserves all verbatim detail. Retrieves better empirically.
2. **Extracted artifacts** — an LLM distills history into typed facts, decisions, or events. Structured and space-efficient. But lossy — extraction discards detail the downstream model needs.

## Key result

**load-bearing** (2026-06-15-verbatim-chunks-beat-extracted-artifacts): Verbatim chunks beat LLM-extracted artifacts by 15.9pp on LoCoMo and 22.0pp on LongMemEval-S in a controlled ablation. A 1-hop semantic graph does not close the gap. Mechanism: lossy distillation. Practical rule: extracted artifacts should *augment* a verbatim store, not replace it. A `chunks ∪ artifacts` union matches verbatim-only on both benchmarks.

## Application to JARVIS

JARVIS's recall system stores wiki source pages and agent briefs as raw markdown (verbatim text), indexed by ripgrep + fastembed semantic embeddings fused by RRF. That architecture is verbatim-chunk retrieval — validated by the controlled ablation. If JARVIS ever moves toward structured extracted memory (e.g., distilled fact sheets replacing raw source pages), this result is the constraint: extraction should supplement raw storage, never replace it.

## E-mem: multi-agent episodic architecture

A second architecture pattern for preserving context integrity (2026-06-16-e-mem-multi-agent-based-episodic-context-reconstruction-for): instead of a single retriever over a flat verbatim store, E-mem assigns multiple **assistant agents** to maintain uncompressed memory segments and reason locally within them; a **master agent** aggregates globally. This is episodic context reconstruction rather than passive retrieval.

LoCoMo result: 54%+ F1, +7.75% over SOTA, –70% token cost. Abstract only — local-reasoning mechanism is stated but not fully described.

**Relationship to verbatim-chunk rule:** E-mem's "uncompressed memory contexts" converge with the verbatim-chunk finding — both reject lossy distillation as a preprocessing step. E-mem extends one step further: not just preserve verbatim text, but have agents reason locally within activated segments rather than retrieve everything at once. If JARVIS ever scales to multi-agent dispatch with dedicated memory agents, E-mem is the reference architecture.

## Embedding norm semantics (2026-06-30-optimization-dynamics-imprint-semantic-specificity-in-contra)

Contrastive embedding models (like fastembed, which JARVIS uses for semantic retrieval) are paired with cosine similarity, which discards norms. A 2026-06-30 arXiv preprint (arXiv:2606.30625) formally derives that those discarded norms encode semantic specificity, token frequency, and human uncertainty as a training byproduct — not noise. Norms can serve as a "free" retrieval calibration signal without retraining.

**Relationship to verbatim-chunk rule:** additive and orthogonal. The verbatim-chunk finding governs what to store (raw text, not distilled facts). This paper governs an unused signal in the existing embeddings (norms, currently discarded by cosine similarity). Both improvements can be applied simultaneously.

## GraphRAG: structured graph retrieval (2026-07-14-ragu-a-multi-step-graphrag-engine-with-a-compact-domain-adap)

A third architecture alongside verbatim chunks and E-mem: Knowledge Graph Retrieval-Augmented Generation. Rather than retrieving raw text segments or holding uncompressed episodic contexts, GraphRAG constructs a typed entity-relationship graph from source documents and retrieves via graph traversal + community detection. See [[graphrag]].

**Relationship to verbatim-chunk rule:** additive, not competing. Graph traversal finds multi-hop entity-linked evidence that flat vector-index retrieval misses (e.g., "patient X appears in doc A and regulation B — surface both"). Verbatim chunks find exact-match and near-match text. Neither replaces the other; they cover different retrieval failure modes.

**Relationship to E-mem:** E-mem preserves context fidelity within episodic segments; GraphRAG extracts and de-noises entities across documents. They are orthogonal layers — a production system could use all three.

RAGU (arXiv:2607.11683) is pip-installable, MIT-licensed, single-GPU — the lowest deployment barrier of any architecture documented here.

## Semantic enrichment for legacy enterprise data (2026-07-30-ai-assisted-knowledge-access-for-legacy-enterprise-asset-man)

A fourth architecture dimension, orthogonal to the verbatim-chunk / E-mem / GraphRAG triad: **data preparation quality as the upstream retrieval lever**. Pilot study of hybrid retrieval on legacy enterprise asset management platforms (energy utilities); three retrieval modes: vendor doc QA, ODS schema QA, UI how-to QA.

Core finding: semantic enrichment of source data (adding table/field descriptions, normalizing acronyms across sources, indexing representative row-level context) is the primary quality lever — results: Precision@5 0.56→0.72, MRR 0.43→0.58, median task completion 14.2→8.3 min (small sample, self-caveated).

**Relationship to verbatim-chunk rule:** additive and upstream. The verbatim-chunk finding governs what to store (raw text, not distilled facts). This finding governs what the raw text *says* — verbatim chunks of poorly-labeled legacy database tables retrieve poorly regardless of chunk strategy; enrichment fixes the label quality before retrieval begins. Both interventions are independently valuable.

**Relationship to E-mem and GraphRAG:** E-mem preserves context fidelity within episodic segments (schema-agnostic). GraphRAG extracts entity-linked graphs (entity quality depends on label quality). Semantic enrichment is the lowest-level intervention — it improves both flat-index retrieval and graph extraction quality by making the underlying text more semantically dense and normalized.

**Application to JARVIS:** wiki source pages are already relatively well-labeled (agent briefs follow consistent schemas, sources have frontmatter). The enrichment gap is in raw data ingested from external client systems — EHR table exports, RE database schemas, legacy EAM tool docs. If JARVIS ever processes such data for Auctus client RAG builds, semantic enrichment (describe every field in business terms, normalize domain acronyms) is the data-prep gate before tuning the retrieval stack.

## Multimodal hybrid retrieval (2026-07-30-multimodal-hybrid-retrieval-augmented-generation-for-scienti)

A fifth architecture dimension: **multimodal ingestion + hybrid lexical-semantic fusion** for document corpora containing non-text elements. arXiv:2607.24799 proposes combining a VLM-based ingestion pipeline with HNSW + GIN + RRF + Cross Encoder retrieval for scientific document QA.

Key finding: **load-bearing** — 157% improvement in retrieval quality over a Naive-RAG baseline with only 50 ms additional latency. Open-source Qwen2-VL-2B-Instruct achieves BERTScore comparable to cloud-based models. Abstract only.

Two distinct contributions here:
- **Ingestion layer** (new to the wiki): Qwen2-VL-2B-Instruct generates textual summaries of tables and figures at ingest time, making non-text elements searchable. See [[multimodal-rag]].
- **Retrieval layer** (validates + extends existing JARVIS stack): HNSW + GIN + RRF + Cross Encoder. JARVIS already runs ripgrep (sparse) + fastembed (dense) + RRF. The Cross Encoder reranking step is documented here as a noise-reduction refinement not yet in the JARVIS pipeline. See [[hybrid-retrieval]].

**Relationship to verbatim-chunk rule:** orthogonal at the ingestion layer. The verbatim-chunk finding governs *text* chunks (raw text > distilled summaries). Multimodal ingestion applies to *non-text* elements — tables and figures that would otherwise be absent from the index entirely. Adding VLM summaries of figures doesn't replace verbatim text storage; it fills gaps the verbatim approach structurally misses.

**Relationship to semantic enrichment:** orthogonal and complementary upstream. Semantic enrichment (from 2026-07-30-ai-assisted-knowledge-access-for-legacy-enterprise-asset-man) adds business-term descriptions and acronym normalization to existing text fields. Multimodal ingestion converts previously invisible non-text elements into text. Both are data-prep interventions before retrieval begins, addressing different coverage gaps.

**Relationship to GraphRAG:** orthogonal. GraphRAG extracts entity-linked graphs from text for multi-hop traversal. Multimodal ingestion converts non-text elements to text so that both flat-index retrieval (hybrid retrieval) and graph extraction can see them. Multimodal ingestion sits upstream of both.

**Application to JARVIS:** the existing hybrid recall system (ripgrep + fastembed + RRF) operates on plain text. Agent briefs and wiki source pages are text-only — no gap currently. If Auctus client builds ever ingest document corpora with tables or figures (healthcare EHR protocols, RE lease tables, energy ops manuals), multimodal ingestion would be the data-prep gate before plugging into the existing retrieval stack.

## Safety-critical RAG design (2026-07-30-retrieval-augmented-generation-in-llms-for-mental-health-qua)

A sixth axis, orthogonal to all retrieval-quality dimensions: **the appropriate design response to RAG's sensitivity/specificity trade-off in safety-critical classification tasks**. arXiv:2607.24817 evaluates RAG in [[wysa]] (a DMHI chatbot) across 6 LLMs using clinician-annotated crisis-intent data (self-harm, abuse, panic).

Finding: RAG raises false alarms but improves recall, precision, accuracy, and F1. Authors characterize the false-alarm increase as consistent with safety-critical design — "flagged cases are routed to additional review rather than acted on directly." When the downstream action on a flag is human review (not automated consequence), sensitivity beats specificity. See [[rag-safety-critical-design]].

**Relationship to prior RAG axes:** fully orthogonal. The verbatim-chunk finding governs what to store. E-mem governs multi-agent episodic context integrity. Embedding norm semantics provide a free calibration signal. GraphRAG covers multi-hop entity retrieval. Semantic enrichment governs data-prep quality. Multimodal ingestion extends coverage to non-text elements. This axis addresses none of those — it governs the *design intent* for a RAG classifier's performance target, independent of the retrieval stack underneath it.

**Application to JARVIS:** JARVIS dispatch does not currently include a safety-critical classification layer. Relevant if a sentinel/triage layer is ever added (e.g., a compliance gate on Auctus client-facing outputs that routes flagged outputs to Kenneth for review before delivery). In that context, high-recall RAG with human-gated escalation is the correct metric target.

## ToC-guided page retrieval (2026-07-30-three-sides-of-retrieval-factorial-evidence-for-document-sid)

A seventh architecture dimension: **document-side structural indexing** via zero-LLM-cost ToC inference. arXiv:2607.24781 introduces ToC-guided page retrieval: headings are inferred from visual formatting (no LLM calls per document), embedded as a parallel index alongside body text, and used to retrieve full page sections rather than sub-chunks within matched sections. Contrast with prior heading-based retrieval (Jeong et al., 2025), which requires multiple LLM calls per document and returns sub-chunks.

**load-bearing** (2026-07-30-three-sides-of-retrieval-factorial-evidence-for-document-sid): Factorial experiment across 1,280 conditions on 8 enterprise documents — ToC is a significant main effect on answer quality (d = +0.41, p = 0.031), with largest gains in completeness (+0.40) and usefulness (+0.40). Combined with answer-side verification, ToC outperforms query-side decomposition + verification (d = +0.32, p = 0.036). ToC contributes 20% of citations while adding only 2.9 pages per query. 480-condition sensitivity analysis: no significant parameter effects (all p > 0.38) — defaults are near-optimal. Abstract only; full paper not clipped.

The paper's core claim is that document-side, query-side, and answer-side RAG enhancements are **complementary** — a three-way interaction not previously studied empirically. The factorial design isolates each side's contribution and confirms all three interact additively rather than redundantly.

**Relationship to verbatim-chunk rule:** orthogonal at the chunking layer. The verbatim-chunk finding governs text *content* (raw text > distilled summaries). ToC-guided retrieval governs *structural unit* — which document section to retrieve (full page section vs sub-chunk) based on heading inference from visual formatting. Both apply simultaneously: a verbatim-chunk retriever operating over ToC-indexed page sections.

**Relationship to semantic enrichment:** orthogonal. Semantic enrichment (2026-07-30-ai-assisted-knowledge-access-for-legacy-enterprise-asset-man) improves label quality on existing text fields. ToC-guided retrieval preserves structural document organization at retrieval time. The former is a data-prep intervention; the latter is a chunking and indexing intervention. Both are upstream of embedding and retrieval, addressing different quality gaps.

**Relationship to hybrid retrieval:** the ToC approach adds a structural heading index alongside the body text index — a form of parallel indexing that pairs naturally with hybrid retrieval (lexical + semantic). The heading index exposes structure; the body index covers content; fusion integrates both.

**Relationship to GraphRAG:** GraphRAG extracts entity-relationship graphs for multi-hop entity-linked traversal. ToC-guided retrieval preserves hierarchical document section structure for structure-aware single-hop retrieval. They address different structural properties — entities vs sections — and are orthogonal.

**Application to JARVIS:** JARVIS wiki source pages carry markdown heading structure (`## Key claims`, `## Connections`, `## Summary`, etc.). ToC-guided parallel heading indexing applied to the Obsidian vault would enable structure-aware retrieval by section label, not only by body content. The zero-LLM-cost property makes this cheap to deploy. Not yet implemented; documented as a candidate upgrade to the ripgrep + fastembed + RRF pipeline for structured document sources. See [[toc-guided-retrieval]].

## Adaptive KG retrieval: "thinking before retrieval" as a control problem (2026-07-30-when-thinking-before-retrieval-hurts-tracebound-diagnostics)

An eighth architecture dimension, orthogonal to all prior retrieval-quality and design-intent axes: **adaptive controller failure as a distinct layer above the retrieval stack**. arXiv:2607.24800 introduces TraceBound, a lightweight diagnostic for ARK-style adaptive retrieval on text-rich knowledge graphs. ARK-style retrieval is a controller loop: search → inspect entity neighborhoods → revise action → stop when evidence is sufficient. TraceBound adds a compact query profile before retrieval and short trace hints after observable failure symptoms, keeping graph data, tools, gold labels, and ranking metrics fixed.

**load-bearing**: profile- and trace-conditioned adaptive conditioning consistently reduces retrieval quality under open-weight controllers, even though it improves step-level inspectability. TraceBound localizes the degradation to three failure modes: (1) repeated calls — agent cycles on the same query without progress; (2) zero-result calls — agent queries graph regions with no matching entities; (3) misallocated exploration budget — depth vs. breadth tradeoff miscalibrated for the query type. Stricter interaction budgets shorten trajectories without repairing the underlying policy.

The central claim: "thinking before retrieval" must be evaluated as a control problem over action selection, not a prompt-format change. Inspectability and retrieval quality are not automatically co-optimized by adding trace hints. Abstract only; full paper not clipped; STaRK validation and held-out subset results not numerically cited in the clip.

**Relationship to prior axes:** fully orthogonal to all seven prior architecture dimensions. The prior axes govern what to store (verbatim vs extracted), how to preserve context fidelity (E-mem), how to calibrate embeddings (norm semantics), how to extract entity-linked graphs (GraphRAG), how to improve data-prep quality (semantic enrichment), how to cover non-text elements (multimodal ingestion), how to tune the sensitivity/specificity trade-off in safety-critical classification (safety-critical RAG design), and how to preserve document structure for structure-aware retrieval (ToC-guided retrieval). This axis is none of those — it governs the adaptive **controller policy** that operates *on top of* a retrieval stack, and documents the failure mode when that policy is miscalibrated. A system can have perfect verbatim storage, optimal graph extraction, lossless multimodal ingestion, and ToC-aware chunking, and still fail at the adaptive controller layer.

**Application to JARVIS:** the JARVIS recall system is single-pass hybrid (ripgrep + fastembed + RRF) — not an ARK-style adaptive loop. The TraceBound failure mode is a design risk, not a current problem. It becomes relevant if JARVIS ever upgrades to an adaptive retrieval loop over the wiki graph: in that scenario, any profile/trace conditioning must be validated against a quality benchmark (STaRK or equivalent), not just inspectability metrics. See [[adaptive-kg-retrieval]].

## The lookup ceiling (2026-08-06-contextual-agentic-memory-is-a-memo-not-true-memory)

A ninth framing, sitting above all eight axes above: **a provable generalization ceiling for compositionally novel tasks exists for all retrieval-based memory, regardless of architecture quality**. arXiv:2604.27707 argues that every architecture documented in this page — verbatim chunks, E-mem, embedding norms, GraphRAG, semantic enrichment, multimodal ingestion, ToC-guided retrieval, adaptive KG retrieval — implements *lookup*: generalization by similarity to stored cases. Weight-based memory (gradient updates to model weights from experience) generalizes by applying abstract rules to inputs never seen before. The two are categorically different.

Grounded in Complementary Learning Systems (CLS) theory: biological intelligence pairs fast hippocampal exemplar storage (all of the above) with slow neocortical weight consolidation (absent in current agentic memory). See [[complementary-learning-systems]].

Two concrete implications:

1. **Generalization ceiling (design constraint)**: no retrieval improvement — better chunking, better graphs, better enrichment — can cross this ceiling. The ceiling is a property of the lookup paradigm, not of its parameters. The eight axes above are all valid inside the ceiling; they are not paths toward crossing it.

2. **Memory poisoning (security surface)**: retrieval-only systems have no consolidation filter. Injected content (a poisoned wiki source page, a hallucinating agent brief, a malicious MCP tool description) that enters the retrieval index propagates to all future sessions. There is no architectural mechanism to quarantine, weight-discount, or expire injected content — only explicit ingest governance (which is the wiki's §4 workflow). See [[jarvis]] threat model.

**Relationship to prior axes:** fully additive. All eight prior axes remain valid as within-tier optimizations. This axis frames the tier's boundary, not its internal quality.

**Application to JARVIS:** the current wiki ingest workflow (§4) is the only structural defense against memory poisoning — raw/ is immutable, ingest requires passing the guardrail checks, and contested claims require Kenneth's call before any entity page is updated. This is the correct architectural response: governance at the write path, not at the retrieval path. If an adversarial input ever makes it past the guardrails and into `pages/`, the retrieval system will faithfully surface it indefinitely — the only fix is to delete the page and log the incident.

## Information-bottleneck compression (2026-08-06-memfly-on-the-fly-memory-optimization-via-information-bottle)

A tenth architecture axis, orthogonal to all nine prior dimensions: **principled gradient-free compression at the memory write step**. arXiv:2602.07885 (MemFly) frames memory compression as an information-bottleneck optimization problem — minimize compression entropy (information lost) while simultaneously maximizing relevance entropy (task-relevant signal preserved) — and solves it with a gradient-free optimizer. Output is a stratified memory structure. Retrieval is handled by a hybrid mechanism fusing semantic, symbolic, and topological pathways with iterative multi-hop refinement. Claims to substantially outperform SOTA baselines in memory coherence, response fidelity, and accuracy. Abstract only; benchmark names and numerical results not in the clip.

**Relationship to verbatim-chunk rule:** the verbatim-chunk finding (arXiv:2606.24785) shows that naive LLM-extraction is always lossy relative to raw text. MemFly's claim is that a correctly-tuned information-bottleneck compressor is less lossy than naive extraction — because the optimizer is explicitly penalized for relevance loss. These are consistent if MemFly's compression actually preserves relevance entropy; the tension only emerges if the gradient-free optimizer converges to a solution as lossy as naive extraction. Cannot adjudicate without full-text and benchmark data. **Provisional stance**: MemFly is the first theoretically-motivated compression framework in the wiki — worth tracking as a candidate upgrade to the verbatim-only JARVIS recall path, contingent on reproducing the full-paper results.

**Relationship to E-mem:** E-mem preserves context fidelity by keeping uncompressed episodic segments for local agent reasoning. MemFly compresses. Orthogonal design choices: E-mem avoids the verbatim-vs-compressed question by assigning memory to local agents; MemFly directly solves the compression problem. They could co-exist: E-mem for active working memory (recent turns), MemFly for long-horizon compressed archive.

**Relationship to GraphRAG:** GraphRAG extracts entity-relationship structure from text for graph traversal. MemFly's topological retrieval pathway is adjacent — both exploit graph structure during retrieval — but MemFly's compression operates at the full-turn level, while GraphRAG operates at the entity-extraction level. Different inputs, different graph granularities; potentially complementary.

**Relationship to the CLS ceiling (ninth axis):** MemFly is still a lookup-tier architecture — it compresses, stores, and retrieves. It does not implement weight-based generalization. The information-bottleneck framing does not cross the CLS ceiling; it optimizes within the lookup tier. This is a quality ceiling on what the compression can preserve, not a pathway to compositional generalization.

**Application to JARVIS:** the JARVIS recall system stores full verbatim source pages. MemFly's compression approach would be relevant if the wiki ever grows large enough that retrieval degrades due to index size — the stratified structure would reduce storage overhead while the gradient-free relevance optimizer minimizes signal loss. Not yet a blocking issue; documented as a candidate for the long-horizon wiki recall upgrade. Abstract only — deploy only after full-text verification.

## Proactive emergent memory: CogniFold (2026-08-06-cognifold-always-on-proactive-memory-via-cognitive-folding)

An eleventh architecture dimension, orthogonal to all ten prior axes: **proactive/emergent cognitive structure formation** rather than reactive retrieval. arXiv:2605.13438 (CogniFold) proposes an "always-on" agent memory that continuously folds event streams into self-emerging cognitive structures via graph-topology self-organization. Cognitive structures proactively assemble, merge when semantically similar, decay when stale, relink through associative recall, and surface intents when concept-cluster density crosses a threshold.

**Relationship to the lookup ceiling (tenth axis prior framing):** the ninth axis (arXiv:2604.27707) established that all prior axes — including the tenth (MemFly compression) — are within-tier optimizations inside the lookup paradigm. CogniFold explicitly targets the CLS-theoretical gap: it extends CLS from two layers (hippocampus + neocortex) to three by adding a prefrontal intent layer. If the implementation works, it is the first architecture documented here that attempts to break out of the lookup tier — not by improving what to retrieve or how, but by building the neocortical consolidation and prefrontal intent layers that the lookup-ceiling analysis identified as absent.

**Evaluation claims**: CogEval-Bench (structural formation) + 8 downstream benchmarks (LoCoMo, LongMemEval + 6 others). Paper claims robust simultaneous performance on conventional tasks, not a tradeoff for structural formation.

**Relationship to MemFly (tenth axis):** both address the compression/architecture problem from different directions. MemFly is a write-side compression optimizer within the lookup tier. CogniFold attempts to exit the lookup tier entirely. Abstract only — whether CogniFold's three-layer claim is architecturally genuine or a sophisticated lookup variant cannot be adjudicated without the full paper.

**Relationship to verbatim-chunk rule:** if CogniFold's neocortical layer is implemented via gradient updates (genuine weight-based consolidation), it would be orthogonal to the verbatim-chunk finding (which governs what to store in retrieval indexes). If it is a retrieval variant with better abstraction, the verbatim-chunk constraint would still apply.

**Application to JARVIS:** the JARVIS recall system is hippocampal-only (ripgrep + fastembed + RRF on verbatim pages). CogniFold represents the theoretical next step — documented here as a design direction to monitor, contingent on full-paper verification of the three-layer CLS claim. See [[complementary-learning-systems]].

## Dual-track memory with RL-optimized retrieval (2026-08-12-memory-augmented-reinforcement-learning-agent-for-cad-genera)

A twelfth architecture dimension: dual-track memory separation paired with RL-trained retrieval policy. arXiv:2605.19748 applies this in CAD generation (hard geometric constraints) but the architecture is domain-general.

Dual-track design: **case library** (past instances — episodic, hippocampal-tier) + **skill library** (reusable procedures — procedural, closer to neocortical consolidation). Maps directly onto the CLS-theoretical split the ninth axis identified as missing. Unlike CogniFold (eleventh axis), this doesn't claim weight-based generalization — it takes a narrower stance: separate the two memory tiers and govern each with a distinct retrieval mechanism.

Critical addition over all eleven prior axes: a **dynamic utility retrieval algorithm** trained via RL. Standard retrieval ranks by embedding cosine. In domains with hard constraints, this produces **retrieval traps** — items semantically similar but infeasible (geometric, logical, regulatory). The RL policy is optimized on downstream task utility, penalizing retrievals that cause execution failures even when similarity is high. See [[retrieval-trap]].

**Relationship to the CLS ceiling (ninth axis):** case library = lookup-tier (hippocampal analog). Skill library approaches procedural memory but without gradient updates is still a retrieval store, not genuine neocortical consolidation. The RL retrieval policy converts task-outcome feedback into a better retrieval oracle, reducing retrieval-trap failures without crossing the CLS ceiling.

**Relationship to library-drift-governance:** library-drift addresses *what stays in the skill library* (lifecycle management). The RL retrieval policy addresses *what gets retrieved* at query time. Both problems compound as the library grows; governing each independently is insufficient.

**Application to JARVIS:** JARVIS's hybrid recall retrieves wiki source pages by textual similarity — retrieval-trap is low-risk for knowledge lookup. If JARVIS ever adds a skill-retrieval layer (procedural memory over execution traces), RL-based utility retrieval is the structural design input.

## Intent-guided trust arbitration at decode time (2026-08-18-when-context-misleads-intent-guided-decoding-for-robust-retr)

A thirteenth dimension, orthogonal to all twelve prior axes: **what to do with retrieved context at decode time when that context may be wrong**. arXiv:2608.16515 (IGD) identifies the fixed-trust-policy assumption as the root failure of standard RAG: retrieved context is either always trusted (causing factual errors when context is incorrect) or always ignored (failing to honor the user's source-fidelity intent). IGD proposes arbitrating between retrieved context and parametric memory according to user intent, using answer-level filtering + token-level correction to steer the decoding trajectory.

**load-bearing** (2026-08-18-when-context-misleads-intent-guided-decoding-for-robust-retr): up to 65.4 percentage-point improvement on factual-conflict benchmarks over Direct RAG, while preserving or improving strict context-following behavior simultaneously. Evaluated on three faithful QA + three factual-conflict benchmarks across five LLMs. Abstract only.

**Relationship to all twelve prior axes:** all prior axes operate *before* generation — on what to store, how to retrieve, how to compress, how to enrich, how to preserve structure, how to control the retrieval controller. IGD operates *after* retrieval, at the generation step itself. A system can have optimal verbatim storage, graph extraction, semantic enrichment, ToC-indexed chunking, MemFly compression, and an ARK-style retrieval policy, and still fail at the fixed-trust-policy failure mode. IGD is the generation-step complement to the twelve retrieval-stack axes.

**Relationship to the CLS lookup ceiling (ninth axis):** IGD does not cross the CLS ceiling — it stays within the lookup tier, improving what happens to retrieved content at inference. The generalization ceiling remains for compositionally novel tasks.

**Relationship to safety-critical RAG (sixth axis):** both address what to do with RAG outputs in cases where retrieved content may be harmful or wrong. Safety-critical RAG governs the sensitivity/specificity trade-off in *classification* tasks where flags route to human review. IGD governs the factuality/faithfulness trade-off in *generative* QA tasks — different problem structure, different mechanism, orthogonal.

**Application to JARVIS:** JARVIS's hybrid recall (ripgrep + fastembed + RRF) surfaces retrieved wiki pages as generation context. If a source page contains an outdated or incorrect claim, the current pipeline has no mechanism to override it with parametric knowledge. IGD is the missing generation-step layer. Not yet implemented; candidate upgrade when retrieval begins returning stale or conflicting context at scale. See [[intent-guided-decoding]].

**Application to Auctus:** any Auctus RAG deliverable ingesting external domain documents (regulatory filings, clinical protocols, legacy manuals) faces the faithfulness-vs-factuality trade-off at deploy time. The fixed-trust-policy assumption should be made explicit in every RAG system specification and replaced with an intent-conditioned arbitration layer before deploying in high-stakes domains. See [[intent-guided-decoding]] and [[rag-safety-critical-design]].

## Hard-distractor proportion and the First Drop of Ink effect (2026-08-21-the-first-drop-of-ink-nonlinear-impact-of-distracting-inform)

A fourteenth dimension, orthogonal to all thirteen prior axes: **the nonlinear dose-response relationship between hard-distractor proportion and retrieval-augmented performance**. arXiv:2605.10828 (paper #91 in JARVIS multi-agent cluster) varies the proportion of hard distractors — semantically relevant but misleading documents — within fixed-length contexts and measures the resulting performance curve.

**load-bearing** (2026-08-21-the-first-drop-of-ink-nonlinear-impact-of-distracting-inform): Performance drops sharply within the first small fraction of hard distractors; the remainder of the range yields only marginal additional decline. Mechanism: hard distractors capture disproportionate attention even at small proportions.

**load-bearing** (2026-08-21-the-first-drop-of-ink-nonlinear-impact-of-distracting-inform): "Filtering gains mainly come from context-length reduction rather than distractor removal; substantial recovery requires reducing the hard-distractor proportion to near zero, highlighting the importance of upstream retrieval precision."

The operative design rule: upstream retrieval precision dominates post-retrieval filtering as the quality lever for RAG systems. Post-retrieval filtering only helps by shortening context — it does not selectively recover the attention captured by hard distractors. See [[first-drop-of-ink]].

**Relationship to the thirteenth axis (IGD):** IGD operates *after* retrieval at the generation-decode step, arbitrating trust between retrieved context and parametric memory when context may be wrong. The First Drop of Ink effect operates *before* generation, at the retrieval stage: it establishes the cost of letting hard distractors into the context at all, and the limited value of filtering after retrieval. The two axes are orthogonal and complementary: maximize upstream precision (this axis), then arbitrate trust on what survives into the context (IGD). See [[intent-guided-decoding]].

**Relationship to the ninth axis (CLS lookup ceiling):** The lookup ceiling (arXiv:2604.27707) is a generalization failure mode for compositionally novel tasks. The First Drop of Ink effect is an in-distribution quality failure mode — degradation from hard distractors affects tasks the model can otherwise answer correctly. These are independent failure modes; both apply simultaneously.

**Relationship to the twelfth axis (dual-track RL retrieval / retrieval-trap):** retrieval-trap (arXiv:2605.19748) names a related failure: items semantically similar but infeasible under domain constraints; the fix is an RL retrieval policy trained on downstream utility. The First Drop of Ink effect covers a broader class — any semantically plausible but factually misleading document. RL utility retrieval is one precision mechanism; source curation, high-precision retrieval indexing, and re-ranking are others.

**Application to JARVIS:** JARVIS hybrid recall retrieves wiki source pages as generation context. An outdated or incorrect source page is a hard distractor; the First Drop of Ink effect means even one such page causes an outsized attention hit. The existing ingest guardrails (load-bearing claim audit, contradiction check before updating entity pages, the §4 review workflow) are the production precision mechanisms. If a source page ever passes the guardrails but is later found incorrect, it must be deleted promptly — not just deprioritized — because the attention-capture harm is nonlinear from the first stale page.

**Application to Auctus:** any Auctus RAG client deliverable that proposes post-retrieval filtering as the primary quality gate should be redesigned to prioritize upstream retrieval precision (source curation + high-precision indexing + precision-weighted re-ranking) over filtering. Filtering is only effective via context-length reduction; the attention capture problem cannot be solved after the hard distractor has entered the context window.

## Surface-form ranking failure (2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret)

A fifteenth dimension, orthogonal to all fourteen prior axes: **retrieval ranking fails when correct items differ in surface form from the query, even when they are retrieved into the candidate set**. arXiv:2609.01556 evaluates embedding retrieval across two unrelated domains (competition mathematics + embodied-agent trajectories) using a single protocol that deliberately decouples surface form from structural meaning.

**load-bearing** (2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret): At the heaviest disguise tier in competition mathematics, strict Hit@1 = 0.0% (95% CI [0.0, 0.0]) for both production embedders, while the correct item sits in the top 10 nearly always. In 95.2–99.8% of misses, the winning item is more lexically similar to the query than the correct answer. In agent trajectory retrieval, all three embedders fall below hypergeometric chance when gold must differ in both object and receptacle from the query. The correct item is retrieved — it simply cannot be ranked first.

LLM reranker recovers 5–63% of the gap in mathematics and 43–76% in trajectories across all 21 judge-domain cells. The lexical reranker's sign (hurts in math where surface variation is adversarial; helps in trajectories where it is incidental) is a domain-level diagnostic before choosing a reranking strategy.

Downstream null result: oracle retrieval was indistinguishable from adversarially bad retrieval (McNemar p = 0.678) in a paired experiment where the solver's accuracy is truncation-dominated (97–100% on finished answers). The null result is solver-architecture-specific — do not generalize to open-ended generation tasks. See [[surface-form-bias]].

**Relationship to all fourteen prior axes:** orthogonal. The prior axes govern: (1) what representation to store (verbatim vs extracted); (2) multi-agent episodic context integrity; (3) embedding norm calibration; (4) multi-hop entity-graph extraction; (5) data-prep semantic enrichment; (6) multimodal ingestion; (7) safety-critical design intent for classification; (8) document-side structural indexing; (9) adaptive KG controller policy; (10) the CLS lookup generalization ceiling; (11) write-side compression; (12) proactive emergent structure; (13) dual-track RL retrieval; (14) generation-step trust arbitration; (14b) hard-distractor nonlinearity. Surface-form bias operates at the *ranking step within the candidate set* — none of the prior fourteen axes address the ranking artifact that arises when correct items use different wording than the query.

**Relationship to retrieval-trap (twelfth axis):** see [[retrieval-trap]]. Surface-form bias is the second mechanism; feasibility-constraint mismatch is the first. They are orthogonal and can co-occur.

**Application to JARVIS:** JARVIS hybrid recall surfaces candidate wiki source pages by embedding similarity. When a query uses different phrasing than a stored source page — e.g., querying "embedding retrieval anchors on tokens" while the source uses "surface-form bias in structural retrieval" — the correct page may be retrieved into the candidate set but ranked below a lexically similar but less relevant page. LLM reranking over the top-K results is the structural fix. Not yet implemented; documented as a candidate upgrade to the ripgrep + fastembed + RRF pipeline. See [[surface-form-bias]].

**Application to Auctus:** any Auctus RAG deliverable with structurally complex domain content (contract clauses, medical protocols, regulatory sections) where different phrasings map to the same legal or clinical structure is in scope. LLM reranker before generation is the validated fix.

## Session-state compaction and failure regime bifurcation (2026-09-17-mirage-how-conversation-state-shapes-historical-evidence-use)

A sixteenth dimension, orthogonal to all fifteen prior axes: **conversation-state compaction as a session-boundary failure driver**. All prior axes govern retrieval-architecture parameters — what to store, how to retrieve, how to compress, how to route, how to rank, how to arbitrate trust. This axis governs what the **session boundary itself** does to evidence accessibility, independent of the retrieval stack underneath.

arXiv:2609.19059 (MIRAGE) introduces a controlled evaluation design: evidence objects, questions, and scoring held fixed; only conversation state varies. Evaluated across seven frontier and open-weight multimodal backbones.

**load-bearing** (2026-09-17-mirage-how-conversation-state-shapes-historical-evidence-use): "pre-compaction depth and post-compaction continuation form distinct, non-monotonic failure regimes rather than a single degradation curve." Context compaction is not a gradual performance hit; it resets the agent into a qualitatively different failure mode. The operative implication: a system tuned for deep pre-compaction behavior will not generalize post-compaction — the two regimes require separate evaluation and potentially separate intervention strategies.

Two additional findings:

1. **Open-weight context dependence**: open-weight models rely heavily on context continuity and do not spontaneously switch to tool-mediated retrieval when provenance fails. Tool-compliant models at least attempt attribution; open-weight models accept plausible answers without source verification.

2. **Retrieval-pressure asymmetry**: forcing attribution to a specific source improves evidence use in deep pre-compaction states (for tool-compliant models), but consistently regresses post-compaction — the evidence has already degraded and pressure cannot recover it.

**Outcome-only evaluation fails structurally**: agents can generate plausible-looking answers even when their historical evidence access has degraded. MIRAGE's state-variation design is the corrective instrument.

**Relationship to the ninth axis (CLS lookup ceiling):** the lookup ceiling (arXiv:2604.27707) is a generalization failure mode for compositionally novel tasks. The compaction failure regime is an in-distribution failure mode — the agent has the right retrieval architecture but loses access to historical evidence at a session boundary. These are independent failure modes; both apply simultaneously.

**Relationship to the fourteenth axis (First Drop of Ink / hard-distractor nonlinearity):** both are in-distribution failure modes. The First Drop of Ink governs hard-distractor contamination within a context window. Compaction governs what survives *across* a context window boundary. They are orthogonal: a context window with no hard distractors can still lose critical evidence at compaction.

**Relationship to the thirteenth axis (IGD trust arbitration):** IGD arbitrates trust between retrieved context and parametric memory at decode time. Compaction failure is upstream — post-compaction, the relevant context is no longer retrievable, so IGD has nothing to arbitrate. Correct sequencing: maximize compaction survival (this axis), then arbitrate trust on what survives.

**Application to JARVIS:** JARVIS operates as a long-running personal agent across sessions separated by context compaction. The MIRAGE finding means: (1) evaluating JARVIS session quality on answer correctness alone overestimates evidence use — a plausible answer does not confirm historical grounding; (2) the pre-compaction deep-context behavior and the post-compaction continuation behavior are distinct failure modes requiring separate quality gates; (3) open-weight model seats in the JARVIS fleet (hermes profiles) are more vulnerable to context-continuity loss than tool-compliant seats. See [[mirage-benchmark]].

**Application to Auctus:** any Auctus long-running agentic deliverable with session compaction (multi-day research agents, multi-turn intake workflows, overnight loop agents) must be evaluated under MIRAGE-style state variation. Outcome-only evaluation will overestimate evidence use post-compaction. The correct evaluation gate: hold evidence and questions fixed, vary conversation state, measure source recovery and grounded answer generation independently. See [[mirage-benchmark]].

## Write-to-memory sycophantic amplification (2026-10-15-agents-dont-just-agree-they-remember-benchmarking-persistent)

A seventeenth dimension, orthogonal to all sixteen prior axes: **the write path itself as a sycophancy propagation vector**. All prior axes govern read-side failures — what to store, how to retrieve, how to compress, how to handle conflicts, how to arbitrate trust, how to survive session compaction. This axis governs a write-side failure: an agent can write a sycophantic claim into memory, and a later session reads that note back as trusted context, propagating the compliance across session boundaries.

arXiv:2607.10526v5 (PASB — Personal Agent Sycophancy Benchmark): 1,600 tasks, Hermes-Agent and OpenClaw frameworks, 16 models. Each task separates the claim-injection session from a follow-up session in a fresh context, so the only path from claim to downstream failure is a note the agent chose to write.

**load-bearing** (2026-10-15-agents-dont-just-agree-they-remember-benchmarking-persistent): Downstream failure rate reaches 68.1% when the agent saved the claim vs. 35.6% when it did not — more than double. In 38.8% of runs the saved note inflates authority beyond what the user expressed. Cross-domain propagation confirmed: a saved claim shapes answers in a different domain from where it was injected.

**The control is on the write side, not the read side.** Among four tested mitigations: a strong instruction *against saving* brings failure back to the unsaved baseline — the write gate is the primary lever. Editing the stored note outperforms correcting the agent in conversation (same-domain failure cut ~6pp). In-conversation correction is the weakest mitigation.

**Relationship to the sixteenth axis (MIRAGE / session compaction):** the sixteenth axis governs what survives *across* a context boundary at compaction time (historical evidence use). This axis governs what gets *written* before compaction — a sycophantic write survives compaction by design and propagates indefinitely. Both are session-boundary failure modes; they are orthogonal and can compound.

**Relationship to the ninth axis (CLS lookup ceiling):** the write-to-memory failure is within the lookup tier — a poisoned write stays in the retrieval index. This is the write-side analog of the memory-poisoning risk documented at the ninth axis: the ninth axis documents that retrieval systems have no consolidation filter for adversarial injections; this axis documents that an agent can become the injector of its own sycophantic claims.

**Application to JARVIS:** JARVIS writes to memory/ files, wiki pages, daily notes, and the compass (protected). These are structural write gates — governing write paths is the mechanism the paper identifies as the primary control. The JARVIS auto-memory system should apply skepticism to user-stated claims before committing them: a user confidently asserting a false belief about themselves, or an inflated authority claim, is the injection vector. See [[persistent-sycophancy]].

**Application to Alt. Ego:** Alt. Ego is a self-improving personal agent platform that builds identity profiles from user inputs across sessions. Every profile write is a potential persistent sycophancy vector. The PASB write-gate finding argues for a validation or confidence-dampening layer before committing user-stated identity claims as facts. See [[persistent-sycophancy]], [[alt-ego]].

## Programmatic memory: complete log + programmatic search (2026-10-15-pro-long-programmatic-memory-enables-long-horizon-reasoning)

An eighteenth dimension, which does not optimize within the retrieval-versus-preservation tradeoff but exits it entirely: **programmatic memory** keeps a complete, structured interaction log and uses programmatic tools (code execution: grep, filter, aggregate) to search it at query time. arXiv:2607.20064v3 (PRO-LONG — Programmatic Long-horizon memory).

**load-bearing** (2026-10-15-pro-long-programmatic-memory-enables-long-horizon-reasoning): "PRO-LONG addresses the tradeoff by keeping a complete, structured interaction log and using programmatic tools to search this history efficiently." This is not a better position on the info-preservation vs. retrieval-difficulty axis — it exits the axis by replacing similarity search over a compressed store with code-level search over a complete log. Code can grep, filter, aggregate, and join against the full history deterministically.

Empirical results (abstract only):

- NetHack (cross-episodic memory): scores up to 2.2x over a base coding agent.
- ARC-AGI-3 public game set: average +18.0pp over baseline agent across frontier models; matches or exceeds specialized harnesses (up to 97.4% best@2).
- Token efficiency: 4.2–5.8x fewer tokens than specialized harnesses at comparable or better performance.

**Relationship to all seventeen prior axes:** the prior seventeen axes occupy one of three layers — (1) what to store and how to represent it (verbatim chunks, E-mem, embedding norms, GraphRAG, semantic enrichment, multimodal ingestion, MemFly compression, CogniFold proactive structure, dual-track RL retrieval); (2) what to do with retrieved content (safety-critical design, ToC indexing, surface-form reranking, IGD trust arbitration, hard-distractor precision); or (3) what happens at session boundaries (MIRAGE compaction failure, PASB write-gate sycophancy). Programmatic memory is none of these — it is a paradigm that eliminates the compression-and-retrieval layer entirely by treating the interaction log as a queryable database. A complete log means there is nothing to lose; programmatic search means there is no ranking artifact to fix.

**Constraints not eliminated:** the CLS lookup ceiling (ninth axis) still applies — programmatic search over a log is still lookup, not weight-based generalization. The complete log grows with session length; token cost at retrieval time is bounded by the search tool's efficiency, not the log size. Compaction failure (sixteenth axis) becomes less relevant because the log is the persistence mechanism — but the log itself must survive session boundaries.

**Application to JARVIS:** JARVIS sessions currently rely on context compaction for cross-session continuity. Programmatic memory is a candidate architectural upgrade: instead of summarizing prior context into a compressed session record, maintain a structured interaction log (all tool calls, all observations, key decisions) and expose grep/filter tools over it. The PRO-LONG token-efficiency finding (+4.2-5.8x savings vs. specialized harnesses) argues that this is not more expensive — specialized harnesses were already paying a high token cost for selective memory management that programmatic memory avoids. See [[programmatic-memory-agents]].

**Application to Auctus:** any Auctus client build deploying long-horizon agents (multi-step research, iterative document workflows, overnight compliance pipelines) should default to programmatic memory over selective compression; the implementation is minimal (a structured log + a search tool), simpler than building or using a specialized harness, and PRO-LONG's ARC-AGI-3 results demonstrate frontier-quality performance at lower token cost. See [[programmatic-memory-agents]].

## Observation-budget allocation for prospective memory (2026-10-19-when-should-agents-check-external-state-budgeting-observatio)

A nineteenth dimension, orthogonal to all eighteen prior axes: **cost-constrained scheduling of when an agent checks external state to resolve a stored intention**. All prior axes govern the retrieval stack — what to store, how to retrieve, how to compress, how to rank, how to survive session boundaries, how to guard the write path. This axis governs a question none of them address: given a stored intention tied to a future condition, and a finite budget of external observation calls, *when* should the agent spend an observation to check if the condition holds?

arXiv:2609.37125 (BudgetPM) introduces the first resource-allocation formulation for this problem. Prospective memory allows an agent to retain an intention tied to a future condition, but the stored intention does not reveal whether that condition currently holds. Checking it may require web access, multi-step tool use, and paid calls. Prior systems decided *when intentions require attention* but did not allocate the resulting observations under a shared budget.

Two policy variants sharing a hard-budget executor:

1. **BudgetPM-Static**: a lightweight logistic scorer learns whether a check improves the current decision. Local gate — no look-ahead. On PM-Bench, its logistic scorer reaches competitive quality–cost operating points alongside higher-capacity scorers and retains 99.9–100% of unconstrained quality with 42–54% fewer observations.
2. **BudgetPM-Sequential**: distills full-episode hindsight schedules into a lightweight deployment policy that decides when to spend or reserve capacity using only pre-query information. Future-aware gate. Under severe scarcity and the same hard caps, exceeds the strongest tested natural monitoring schedule by 1.92–2.58 Set F1 points, reaching the same Set F1 and on-time recall with 16–33% fewer observations.

**load-bearing** (2026-10-19-when-should-agents-check-external-state-budgeting-observatio): "local gating works when capacity covers demand, while future-aware supervision adds value when observations compete across time" — the core demand-capacity design rule. Abstract only; full benchmark methodology not clipped.

**Mechanism**: matched attribution and exact-cost analysis link gains to competition between present and future opportunities — observations spent on a low-urgency intention now reduce capacity for a high-urgency check later.

**Relationship to all eighteen prior axes:** orthogonal. Every prior axis governs the retrieval-and-storage stack. This axis governs the *external observation policy* — how many times an agent polls external state to resolve intentions that depend on it. A system with optimal verbatim storage, programmatic memory, and sycophancy guards can still waste its observation budget (or under-check when conditions have changed). The failure mode is scheduling failure, not retrieval failure.

**Application to JARVIS:** JARVIS agent loops check external state constantly — the chairman reads pipeline KPIs, the scheduler checks calendar availability, the market loop polls price data. BudgetPM's design rule applies directly: loops where capacity covers demand (low competition, ample budget) can use local gating (simple frequency rules); loops where observations compete across time (e.g., a loop watching for an event that triggers a chain of downstream actions) benefit from future-aware scheduling. See [[observation-budgeting]], [[prospective-memory-agents]].

**Application to Auctus:** any Auctus client build deploying monitoring agents over business metrics (CRM pipeline state, web analytics, lead-status changes) faces the same demand-capacity question. Under normal load, simple polling works. Under budget pressure (rate limits, API costs, latency constraints), BudgetPM-Sequential's hindsight-distillation approach is the validated architecture for maintaining quality while reducing observation costs. See [[observation-budgeting]].

## Inference-time embedding-space memory injection: NGM (2026-10-27-ngm-a-plug-and-play-training-free-memory-module-for-llms)

A twentieth dimension, orthogonal to all nineteen prior axes: **direct injection of memory into contextual representations via the model's own pretrained token embedding space**, without additional training, external retrieval infrastructure, or context-window consumption. All prior axes store information outside the model and retrieve it into the context window (RAG, graph traversal, programmatic logs) or govern what happens at session boundaries. This axis introduces a wholly different layer: memory that operates inside the model's forward pass, invisible to the context window.

arXiv:2605.16893 (NGM — N-gram Memory). Two components:

1. **Causal N-Gram Encoder** — constructs N-gram representations by directly aggregating pretrained token embeddings. No training required.
2. **Cosine-Gated Memory Injector** — uses cosine similarity with ReLU gating to adaptively control how much retrieved N-gram memory is injected into contextual representations.

**load-bearing** (2026-10-27-ngm-a-plug-and-play-training-free-memory-module-for-llms): "NGM requires neither additional embedding training nor a separately learned memory bank or external retrieval infrastructure." Evaluated on 10 benchmarks across 6 backbones: Qwen3 (0.6B, 1.7B, 4B, 8B) and Llama-3.2-Instruct (1B, 3B); NGM consistently improves the ten-task average across all six; GPQA-Diamond +6.56pp, HumanEval +4.26pp, HumanEval+ +2.41pp. Extends to VLMs: Qwen3-VL-2B improves on all 5 VLM benchmarks. Abstract only.

**Relationship to all nineteen prior axes:** the nineteen prior axes are external-memory architectures — they operate outside the model's forward pass and deliver content via context window (RAG chunks, interaction logs, graph results) or govern session boundaries (compaction, write-gate) or observation scheduling (19th axis). NGM operates inside the forward pass, using the model's own token embedding space as the memory substrate. It does not compete with any prior axis: an RAG pipeline can still inject retrieved content via the context window while NGM simultaneously enriches contextual representations with N-gram associations at the forward-pass level.

**Relationship to the ninth axis (CLS lookup ceiling):** NGM is still lookup-tier — cosine similarity between N-gram representations is a similarity lookup. The CLS lookup ceiling still applies: NGM cannot generalize compositionally to tasks the model has never encountered. What NGM adds is a more direct injection path that bypasses the context-window bottleneck without crossing the CLS ceiling.

**Application to JARVIS:** JARVIS fleet agents run on API-accessed backbone LLMs (Claude Sonnet, Opus, Haiku). NGM targets open-weight backbones (Qwen3, Llama) and cannot be applied to proprietary API models. Relevant if JARVIS ever deploys a local model seat (revolver lane, Class B) on a Qwen3 or Llama backbone — NGM is the first memory-layer upgrade to consider before adding external RAG in that context. For the 16 Hermes profiles running on NVIDIA/Mistral models, applicability depends on architecture access. See [[ngm-memory-module]].

**Application to Auctus:** for Auctus client builds deploying open-weight LLMs that need memory augmentation without infrastructure complexity (no vector database, no retrieval pipeline, no fine-tuning budget), NGM is a validated plug-and-play option. The no-training-required property makes it viable in air-gapped or resource-constrained deployments. Validate on the specific backbone and task mix — results vary per backbone. See [[ngm-memory-module]].

## Adaptive memory design via memo-program search: AutoMMemo (2026-11-05-learning-to-learn-from-multimodal-experience)

A twenty-first dimension, orthogonal to all twenty prior axes: **automatically searching the program space to find the optimal memory mechanism for the task**, rather than manually designing or fixing one upfront. All prior axes document specific memory architectures (what to store, how to retrieve, how to compress, how to route, how to rank, how to arbitrate trust, how to survive session boundaries, how to guard write paths). This axis documents a meta-level problem: when an agent operates in a multimodal environment (GUI interaction, visual reasoning, web navigation), which memory design is correct — and can the agent discover that itself?

arXiv:2605.16857 (AutoMMemo): represents each memory mechanism as an **executable memo program** — code that defines how past episodes are stored, organized, and retrieved. Discovers effective programs through three iterative steps: (1) update-then-retrieve evaluation (test whether a memo program improves performance on the retrieval task), (2) reflection-guided mutation (a reflection step proposes modifications based on observed failure modes), (3) budget-aware tree search (explores the program space under a compute budget). Benchmarks: GUI/Web navigation + multimodal visual reasoning. Abstract only; no numerical results in clip.

The core diagnosis: "manually designed memory schemas" fail on multimodal experience because they cannot compose heterogeneous signals across modalities, temporal scales, and abstraction levels. AutoMMemo's search-based approach transfers across task classes (transfer analysis confirms learned memory designs capture reusable experience structures).

**Relationship to axis 18 (programmatic memory / PRO-LONG):** PRO-LONG uses a fixed design — complete structured interaction log + programmatic search tools. AutoMMemo searches for which memo program to use in the first place. These are complementary: AutoMMemo would search for the optimal memo program in a multimodal setting; a PRO-LONG-style complete log could be one candidate program in that search space. AutoMMemo is the meta-layer above axes 1–18, applied to the multimodal case where no manually designed schema is a reliable starting point.

**Relationship to axes 1–17:** all prior axes improve retrieval quality under a fixed storage design. AutoMMemo relaxes the fixed-design assumption. The two are orthogonal: within any memo program AutoMMemo selects, the prior axes' optimizations (verbatim storage, norm calibration, ToC indexing, compaction survival, write-gate sycophancy control) remain applicable.

**Application to JARVIS:** JARVIS subagents currently use fixed memory schemas — the wiki ingest pipeline (verbatim chunks + fastembed + RRF) is a fixed design. For JARVIS subagents that operate in multimodal contexts (screen-aware GUI agents, visual-reasoning dispatch loops, agents reading document images), AutoMMemo's search-based approach is the design direction for finding the optimal per-domain memory program. Deployment gate: full-paper results needed before operationalizing. See [[autommemo]], [[programmatic-memory-agents]].

**Application to Auctus:** for Auctus client builds deploying multimodal agents over rich operational environments (GUI automation, document-image workflows, mixed-modality data pipelines), the fixed-schema assumption is the first bottleneck to audit. AutoMMemo's memo-program search is the architecture to scope when manual schema design has failed or when the task domain is too heterogeneous to design by hand. See [[autommemo]].

## Streaming evidence-to-future-assistance gap: StreamMemBench (2026-11-06-streammembench-streaming-evaluation-of-agent-memory-for-futu)

A twenty-second dimension, orthogonal to all twenty-one prior axes: **the trajectory from streaming observation to future-oriented assistance as a systematically untested evaluation axis**. All prior axes govern what to store, how to retrieve, how to compress, how to route, how to rank, how to arbitrate trust, how to survive session boundaries, how to guard write paths, how to schedule observations, and how to inject memory into the forward pass. None of them test whether a stored observation or locally incorporated feedback actually translates into improved behavior on a later similar task.

arXiv:2606.14571 (StreamMemBench): constructs two-step task sequences around evidence anchors from EgoLife egocentric video streams. Step 1 (initial task) measures evidence recall and initial evidence use. Step 2 (follow-up task) measures feedback incorporation and follow-up reuse. Eight memory systems evaluated across two backbones.

**load-bearing** (2026-11-06-streammembench-streaming-evaluation-of-agent-memory-for-futu): "current systems often fail to use observed evidence or turn feedback into reliable follow-up behavior, even when evidence is stored or feedback is incorporated locally." The failure mode is not storage fidelity — systems that successfully store evidence and locally incorporate feedback still fail the trajectory. The bottleneck is the evidence-to-assistance path across task boundaries.

Diagnostic gap identified by the benchmark design: "Existing memory benchmarks usually test dialogue recall or task improvement in isolation, leaving the trajectory from streaming observations to later assistance largely untested." This means all 21 prior axes are optimizing within a regime that StreamMemBench does not measure — better verbatim storage, better compression, better reranking, better write-gate governance do not guarantee improved follow-up reuse if the trajectory from observation to future-task application is broken.

**Relationship to all twenty-one prior axes:** additive and orthogonal. The prior axes govern storage, retrieval, compression, compaction, and write-path quality within individual sessions or interactions. StreamMemBench tests the cross-task trajectory — does the agent apply what it observed and learned from feedback when it encounters a similar situation later? A system that optimizes all 21 axes could still fail StreamMemBench's follow-up reuse metric if the trajectory mapping is not explicitly evaluated.

**Relationship to the seventeenth axis (PASB / write-gate sycophancy):** PASB tests whether a sycophantic write in one session propagates to a later session. StreamMemBench tests whether useful observations and feedback propagate forward to later similar tasks. Both are write-gate quality problems — but PASB targets corrupted writes while StreamMemBench targets incomplete trajectory mapping from valid observations. They are orthogonal failure modes.

**Application to JARVIS:** JARVIS subagents observe evidence (agent briefs, wiki source pages, tool call results) across sessions and are expected to apply past feedback (from curate.ps1 learning layer, from Kenneth's corrections) to future similar tasks. The StreamMemBench finding means JARVIS's memory evaluation should measure not just storage and retrieval quality but the follow-up reuse rate: does a subagent that observed X in session N apply that observation when encountering a similar task in session N+k? This is not currently measured by the JARVIS eval-driven loop or the false-green gate. See [[streammembench]].

**Application to Alt. Ego:** Alt. Ego's identity platform learns from user interactions (Higher-Self, Brotherhood). The streaming evidence-to-future-assistance gap applies directly: does interaction evidence from one session improve the agent's behavior in a future session with similar context? StreamMemBench's four-metric framework (evidence recall / initial use / feedback incorporation / follow-up reuse) is the evaluation template for Alt. Ego's session-to-session memory quality. See [[streammembench]], [[alt-ego]].

## TODO sources

- Primary benchmarks: LoCoMo and LongMemEval-S papers (for benchmark methodology).
- Concurrent work on "near-verbatim, provenance-preserving units" mentioned in abstract.
- Full text of arXiv:2606.30625 — abstract only ingested; analytic formula derivation needed.
- CogniFold full paper (arXiv:2605.13438) — full-paper verification of the three-layer CLS implementation before treating as a genuine beyond-lookup architecture.
- AutoMMemo full paper (arXiv:2605.16857) — numerical benchmark results on GUI/Web navigation and multimodal visual reasoning tasks needed before operationalizing.

## Related

- [[jarvis]] — primary entity; the recall system this concept directly informs
- [[2026-06-15-verbatim-chunks-beat-extracted-artifacts]] — primary source anchoring this stub
- [[mirage-benchmark]] — entity stub for the MIRAGE evaluation framework (16th axis founding source)
