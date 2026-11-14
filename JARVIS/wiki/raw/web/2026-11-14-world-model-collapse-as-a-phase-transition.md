---
title: "World-Model Collapse as a Phase Transition"
source: "https://arxiv.org/abs/2606.31399"
author:
published:
created: 2026-11-14
description:
tags:
  - "clippings"
  - "auto-feed"
---

## World-Model Collapse as a Phase Transition

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2606.31399_

arXiv:2606.31399v3 Announce Type: replace 
Abstract: Water looks unchanged as it warms, then at a critical point it boils. We ask whether long-horizon language agents show an analogous transition in their ability to maintain an accurate representation of the evolving world state. In some parameter settings, a small change in a task parameter, or adding a single step to the task, leaves behavior nearly unchanged; near a critical boundary, the same small change causes a sudden collapse. We study this effect in a deterministic task family where the true world state is known at every step. A large grid search over state size, state dependency, horizon, number of available actions, observation mode, and frequency of state changes reveals a phase diagram: a low-stress region where the agent consistently succeeds, a narrow region where success drops sharply, and a high-stress region where the agent consistently fails. Step-by-step traces show the mechanism: the agent loses track of the true world before its actions become invalid, so the agent is not merely choosing a bad action; it is acting from a corrupted world. Stronger models reach the critical boundary later but do not eliminate the sharp transition. These results make world-model collapse a measurable bottleneck for long-horizon agents. Code will be made publicly available soon.
