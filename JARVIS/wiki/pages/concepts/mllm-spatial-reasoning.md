---
title: MLLM Spatial Reasoning
type: concept
created: 2026-08-11
last_updated: 2026-11-14
sources: [2026-11-14-synthesizing-human-trajectory-anomalies-an-llm-driven-framew, 2026-11-11-mmcomet-a-large-scale-multimodal-commonsense-knowledge-graph, 2026-11-06-can-linguistic-reasoning-vectors-enhance-multimodal-reasonin, 2026-11-03-fine-tuning-vlm-for-enhancing-ais-spatial-intelligence-under, 2026-08-11-lego-puzzles-how-good-are-mllms-at-multi-step-spatial-reason, 2026-08-19-ha-vln-2-0-an-open-benchmark-and-leaderboard-for-human-aware]
tags: [mllm, spatial-reasoning, benchmarking, planning]
status: stub
---

# MLLM Spatial Reasoning

The capability of Multimodal Large Language Models (MLLMs) to understand and reason about spatial relationships — both in elementary (single-step) and multi-step planning contexts.

## Capability ceiling (as of 2026-08-11)

Two independent benchmarks in the wiki document MLLM spatial reasoning failures:

1. **NeSy-Route** (D14 in [[agentic-evaluation]], arXiv:2603.16307): MLLMs show "significant deficiencies in perception and planning capabilities" in constrained geospatial route planning (satellite imagery, 10,821 tasks). No numeric human-gap in the clipping; treat as preliminary.

2. **LEGO-Puzzles** (D24 in [[agentic-evaluation]], arXiv:2503.19990): 29 MLLMs evaluated on tabletop object assembly. **load-bearing**: ≥20% gap from human performance on elementary spatial tasks; planning accuracy drops to 0% as the number of planning steps increases. Human participants solve all planning tasks perfectly. Image generation output format → zero accuracy even for 3-step planning.

The convergence of two independent benchmarks across different spatial domains (geospatial routing and tabletop assembly) indicates the MLLM spatial reasoning deficit is domain-general, not benchmark-specific.

3. **HA-VLN 2.0** (D33 in [[agentic-evaluation]], arXiv:2503.14229): human-aware Vision-and-Language Navigation benchmark with 16,844 socially grounded instructions. **load-bearing**: "sharp performance drops of leading agents under human dynamics and partial observability." Sim-to-real transfer validated via real robot experiments. Extends the spatial deficit finding to dynamic environments: VLN agents fail not only under multi-step constraint (NeSy-Route, LEGO-Puzzles) but also under dynamic human presence, even when goal-reaching is the metric.

Three independent benchmarks across geospatial routing, tabletop assembly, and crowded social navigation now converge on the same finding: MLLM and VLN agent spatial competence degrades under real-world complexity, across different complexity axes (constraint count, dynamic environment, partial observability).

## Remediation: fine-tuning MoE models (2026-11-03)

arXiv:2610.04206 (Google DeepMind Gemma-4 study) adds a remediation path for the rotation sub-task:

- Fine-tuned **Gemma-4 MoE** models significantly outperformed fine-tuned Gemma-4 generalist models on 2D/3D rotation detection (axes + angles).
- Fine-tuning recovered 2D angle estimation without an explicit coordinate system.
- Objects with **prominent linear features** (not identifiable objects) drove accuracy gains.

Scope note: This remediation applies specifically to rotation detection, not to multi-step planning or navigation tasks documented in the failure ceiling above. Fine-tuning on task-specific rotation datasets is the mechanism — not zero-shot improvement. The MoE architecture advantage over the generalist is the novel claim.

Source: [[2026-11-03-fine-tuning-vlm-for-enhancing-ais-spatial-intelligence-under]]. See [[google-deepmind]] for the Gemma-4 model family.

## Adjacent failure axis: reasoning degradation during multimodal alignment (2026-11-06)

arXiv:2609.31140 adds a distinct VLM failure mode: multimodal alignment does not merely fail to teach spatial skills — it actively degrades the language-side reasoning capability the base LLM originally had. The aligned VLM cannot reliably access reasoning it previously possessed.

Proposed fix: LIFT (Language-side reasonIng Facilitation and Transfer — [[lift-method]]) injects Reasoning Vectors (base LLM hidden-state differences between CoT and no-CoT paths) into the aligned VLM at inference time, recovering degraded reasoning without backbone retraining. Evaluated on 2 VLMs across 6 benchmarks; LLM-derived vectors outperform VLM-derived vectors.

**Scope distinction**: this axis is about language-side reasoning recovery, not spatial competence recovery. The spatial deficits documented above (NeSy-Route, LEGO-Puzzles, HA-VLN 2.0) arise from task difficulty; reasoning degradation arises from the alignment process itself. See [[vlm-reasoning-degradation]] for the concept page.

Source: [[2026-11-06-can-linguistic-reasoning-vectors-enhance-multimodal-reasonin]].

## Commonsense grounding axis (2026-11-11)

arXiv:2603.01055 (MMCOMET) adds a third distinct failure axis: text-only commonsense knowledge graphs are architecturally mismatched to multimodal reasoning because they lack visual grounding. Using them causes "semantically related but visually misaligned knowledge" retrieval — the system finds conceptually related facts but ones that don't fit the visual context.

MMCOMET addresses this by extending ATOMIC2020 with 900K+ visually grounded tuples across 19 relation types. The key empirical claim: multimodal grounding outperforms text-only KGs and LLM-generated knowledge on reasoning-intensive vision-language tasks, but naive knowledge integration degrades perception-dominated tasks. An adaptive knowledge router is required to decide per-task whether to inject or bypass the external knowledge.

**Scope distinction from prior axes**: this is not about the model's internal spatial or reasoning capabilities — it's about the external knowledge source quality. Even a spatially capable model suffers if the retrieved commonsense is visually misaligned. See [[adaptive-knowledge-routing]] for the router pattern and [[mmcomet]] for the dataset.

Source: [[2026-11-11-mmcomet-a-large-scale-multimodal-commonsense-knowledge-graph]].

## LLM-data-synthesis axis: neuro-symbolic decomposition for spatial datasets (2026-11-14)

arXiv:2606.10314 ([[2026-11-14-synthesizing-human-trajectory-anomalies-an-llm-driven-framew]]) adds a design-pattern axis to this page: a framework for generating human trajectory anomaly datasets where LLM agents handle semantic behavioral anomaly injection while a separate map-constrained routing module enforces spatial physical validity.

This is a successful deployment of LLMs in a spatially constrained domain — not via end-to-end LLM route planning (which [[neuro-symbolic-planning]] documents as a failure mode), but by limiting the LLM to its area of competence (behavioral semantics) and delegating spatial constraint satisfaction to a symbolic routing layer. The paper is evidence that the MLLM spatial deficit is avoidable by decomposition, not a reason to avoid spatial applications entirely.

See [[human-trajectory-anomaly-synthesis]] for the full concept page. See [[neuro-symbolic-planning]] for the decomposition principle.

## Connections

- [[agentic-evaluation]] — D14 (NeSy-Route) and D24 (LEGO-Puzzles) are the primary evaluation anchors
- [[neuro-symbolic-planning]] — NeSy-Route's neuro-symbolic methodology for provably-correct spatial benchmark generation
- [[jarvis]] — capability ceiling for any JARVIS agent dispatched on spatial or multi-step sequential planning tasks
- [[auctus-systems-and-ops]] — multi-step workflow sequencing under physical or spatial constraints faces this ceiling
- [[ha-vln]] — founding entity for D33 (HA-VLN 2.0); VLN benchmark adding social-awareness constraints
- [[vision-language-navigation]] — concept hub for the VLN domain; social-awareness gap as the third axis of spatial failure
- [[google-deepmind]] — Gemma-4 MoE as evaluated remediation substrate (rotation sub-task)
- [[vlm-reasoning-degradation]] — adjacent failure axis: reasoning degradation during multimodal alignment
- [[lift-method]] — vector-injection method for recovering degraded VLM reasoning
- [[mmcomet]] — multimodal commonsense KG; founding source for commonsense grounding axis
- [[adaptive-knowledge-routing]] — task-conditional knowledge bypass pattern
- [[human-trajectory-anomaly-synthesis]] — LLM-data-synthesis application; demonstrates decomposition-based spatial AI design
- [[neuro-symbolic-planning]] — shared design principle: LLM-semantic + symbolic-spatial decomposition
