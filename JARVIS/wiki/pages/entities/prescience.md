---
title: PreScience (Allen AI dataset + benchmark)
type: entity
created: 2026-07-03
last_updated: 2026-07-03
sources: [2026-07-03-prescience-a-dataset-and-benchmark-for-scientific-forecastin]
tags: [dataset, benchmark, scientific-forecasting, ai-research]
status: stub
---

# PreScience

Allen AI (allenai) dataset and benchmark for scientific forecasting. 98K recent AI research papers plus companion papers covering author publication histories and citation links — 502K papers total. Records include titles, abstracts, disambiguated author identities, influential references, topic labels, citation trajectories, and temporal-cutoff metadata.

Seven evaluation tasks: contribution generation, collaborator prediction, prior work selection, citation count prediction, future combination prediction, and two aggregate topic trend forecasting variants.

Key finding: composed task models produce a 12-month synthetic research corpus that is systematically less diverse and less novel than human-authored research from the same period.

Dataset: https://huggingface.co/datasets/allenai/prescience  
Code: https://github.com/allenai/prescience

## Connections

- [[jarvis]] — primary relevance hub; PreScience's diversity/novelty limitation finding applies to JARVIS research agents
- [[agentic-evaluation]] — the benchmark adds scientific research forecasting as an evaluation axis
- [[2026-07-03-prescience-a-dataset-and-benchmark-for-scientific-forecastin]] — founding source

# TODO: source needed
Full paper (arXiv:2602.20459) for task-level results, LACER methodology, and quantitative diversity/novelty metrics.
