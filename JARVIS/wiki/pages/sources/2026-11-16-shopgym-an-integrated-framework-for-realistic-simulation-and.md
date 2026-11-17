---
title: "ShopGym: An Integrated Framework for Realistic Simulation and Scalable Benchmarking of E-Commerce Web Agents"
type: source
created: 2026-11-16
last_updated: 2026-11-16
sources: []
tags: [llm-agents, benchmark, e-commerce, web-agents, simulation, agentic-evaluation]
status: stub
raw: raw/web/2026-11-16-shopgym-an-integrated-framework-for-realistic-simulation-and.md
source_id: 2026-11-16-shopgym-an-integrated-framework-for-realistic-simulation-and
author: unknown
published: unknown
url: https://arxiv.org/abs/2605.16116
---

## Summary

ShopGym is an integrated framework for realistic simulation and scalable benchmarking of e-commerce web agents. The core problem it solves: live storefronts provide realism but are non-stationary, difficult to inspect, and irreproducible; hand-built sandbox benchmarks provide control but cover only a narrow range of layouts, catalogs, policies, and interaction patterns. ShopGym has two layers. ShopArena converts live seed storefronts into self-contained sandbox shops through anonymized shop specifications and a staged, validated generation process. ShopGuru synthesizes benchmark tasks across seven skill categories, grounding each task in the shop's catalog, navigation structure, policies, and interaction affordances. Together they produce self-contained, resettable, inspectable, and stable evaluation artifacts. Validation used 224 generated tasks across six sandbox shops (three with synthetic data, three with real data). Generating ten shops scales at approximately $60 per shop with declining human effort as the pipeline matures.

## Key claims

- **load-bearing**: "agent success rates on synthetic twins closely track live storefronts, with matching per-skill profiles and failure modes" — synthetic shop evaluation is a valid proxy for live storefront evaluation.
- Synthetic shops preserve key structural properties of live storefronts as confirmed by graph-based structural analysis.
- ShopGuru synthesizes benchmark tasks across seven skill categories grounded in each shop's actual catalog, navigation structure, policies, and interaction affordances.
- ShopArena uses anonymized shop specifications and a staged, validated generation process to convert live seed storefronts into sandbox shops.
- Pipeline scaling cost: approximately $60 per shop with declining human effort (from abstract; no confidence interval given).

## Connections

- [[auctus-systems-and-ops]] — simulation-to-production correlation at scale is directly applicable to Auctus client builds in e-commerce automation: when a client's live storefront cannot be used for agent evaluation (non-stationary, risk of real transactions), the ShopArena pipeline is the design pattern for constructing a valid evaluation environment; $60/shop scaling makes this feasible for mid-market clients. D148 in [[agentic-evaluation]]. Paper #238 in JARVIS cluster. Auctus delivery surface #163.
- [[jarvis]] — web agent simulation-to-production methodology is a reference point for JARVIS agentic evaluation design when live environments are unavailable or risky.
- [[shopgym]] — primary entity page for this framework.
- [[agentic-evaluation]] — D148 entry; e-commerce web agent simulation-to-production correlation axis.
