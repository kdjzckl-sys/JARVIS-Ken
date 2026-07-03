---
title: "Conformal Policy Control"
source: "https://arxiv.org/abs/2603.02196"
author:
published:
created: 2026-07-03
description:
tags:
  - "clippings"
  - "auto-feed"
---

## Conformal Policy Control

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2603.02196_

arXiv:2603.02196v3 Announce Type: replace 
Abstract: An agent must try new behaviors to explore and improve. In high-stakes environments, an agent that violates safety constraints may cause harm and must be taken offline, curtailing any future interaction. Imitating old behavior is safe, but excessive conservatism discourages exploration. How much behavior change is too much? We show how to use any safe reference policy as a probabilistic regulator for any optimized but untested policy. Conformal calibration on data from the safe policy determines how aggressively the new policy can act, while provably enforcing the user's declared risk tolerance. Unlike conservative optimization methods, we do not assume the user has identified the correct model class nor tuned any hyperparameters. Unlike previous conformal methods, our theory provides finite-sample guarantees even for non-monotonic bounded loss functions, and it introduces a new policy control setting. Our experiments on applications ranging from natural language question answering to biomolecular engineering show that safe exploration is not only possible from the first moment of deployment, but can also improve performance.
