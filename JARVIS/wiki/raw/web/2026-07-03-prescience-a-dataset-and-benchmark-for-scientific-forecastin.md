---
title: "PreScience: A Dataset and Benchmark for Scientific Forecasting"
source: "https://arxiv.org/abs/2602.20459"
author:
published:
created: 2026-07-03
description:
tags:
  - "clippings"
  - "auto-feed"
---

## PreScience: A Dataset and Benchmark for Scientific Forecasting

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2602.20459_

arXiv:2602.20459v2 Announce Type: replace 
Abstract: Can AI systems trained on the existing scientific record forecast the advances that will follow? We introduce PreScience, a dataset and benchmark for scientific forecasting built around 98K recent AI research papers, together with companion papers covering author publication histories and citation links, yielding 502K papers in total. The resulting paper records include titles, abstracts, disambiguated author identities, influential references, topic labels, citation trajectories, and metadata snapshotted to respect temporal cutoffs. We instantiate seven exemplar tasks: five paper-anchored tasks -- contribution generation, collaborator prediction, prior work selection, citation count prediction, and future combination prediction -- and two aggregate topic trend forecasting variants. We develop baselines ranging from simple heuristics and embedding methods to frontier language models and agentic systems, and introduce LACER, an LLM-based metric for evaluating similarity of generated contribution descriptions that agrees better with human judgments than existing metrics. Finally, we compose task models to generate a 12-month synthetic corpus and find that the resulting papers are systematically less diverse and less novel than human-authored research from the same period. We release the PreScience dataset (https://huggingface.co/datasets/allenai/prescience) and code (https://github.com/allenai/prescience).
