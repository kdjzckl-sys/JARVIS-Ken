---
title: "The Hitchhikers Guide to Rubric Quality Understanding and Enrichment"
source: "https://arxiv.org/abs/2604.01375"
author:
published:
created: 2026-10-05
description:
tags:
  - "clippings"
  - "auto-feed"
---

## The Hitchhikers Guide to Rubric Quality Understanding and Enrichment

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2604.01375_

arXiv:2604.01375v4 Announce Type: replace 
Abstract: Rubrics distill notions of expert quality and measure agent performance. However, the quality of rubrics themselves have not been systematically measured and are often left to downstream performance. We import apparatuses from measurement theory built for exactly this: quantitative signals based on the rubric's content, and introduce the RubrIc-Failure Taxonomy (RIFT), of nine possible ways a rubric fails, organized under reliability and content validity. Every mode leaves a distinct signature. To show the signals track failure causally, we seed 720 corruptions, injecting each RIFT mode into clean rubrics at known severity levels. A linear probe over the signals identifies which mode was injected at $75.0\%$ accuracy, beating $56.7\%$ for a frontier model asked to name the failure directly. Surprisingly across GDPval and Terminal-Bench, 10 of 48 expert-authored rubrics weight their criteria backwards, putting more of the score on requirements an expert panel judged less essential. This means a response can fail what matters most and still be graded well. This paper serves as a comprehensive guide on how to understand failure modes in rubrics and create better versions using quality signals, causal experiments, and provides a taxonomy with its rules and examples.
