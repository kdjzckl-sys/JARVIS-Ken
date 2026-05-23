---
title: Compass (residential real estate brokerage)
type: entity
created: 2026-05-22
last_updated: 2026-05-22
sources: [2026-05-22-bmw-hudson-county-re-brokers-full]
tags: [auctus, real-estate, hudson-county, brokerage, franchise, w2]
status: stub
---

# Compass Realty

Publicly-traded residential real estate brokerage (NYSE: COMP). Material to [[auctus-systems-and-ops]] not because Compass itself is a buyer but because **its Hudson County agent roster is publicly enumerable and individually addressable** — collapsing the "Compass = franchise wall, sell Gap 13 only" assumption that was baked into the Mercedes wedge architecture before this run.

## Why this entity exists in the wiki

Compass appears in every Hudson County BMW run, but always as an opaque franchise. The 2026-05-22 run proved otherwise: Compass publishes every Hudson agent's name, phone, and verified `firstname.lastname@compass.com` email on its public office pages. Individual Compass team leaders own their own production stacks outside the Compass platform and are direct W2 Gap 2/4 buyers.

## Snapshot (per [[2026-05-22-bmw-hudson-county-re-brokers-full]])

- **Hudson presence**: ~370 agents across Hoboken (174) + JC (130) + sub-regional offices. ~30 agents dual-listed across Hoboken + JC — structurally one regional brokerage with two main addresses, single agent pool.
- **Primary source for the roster**: `compass.com/agents/locations/hoboken-nj/31282/` and `compass.com/agents/locations/jersey-city-nj/31167/`. Each page lists name + phone + email per agent. Email pattern `firstname.lastname@compass.com` is locked, verified across 80+ rows in the 2026-05-22 pull.
- **Regional phone line**: 201-627-4947 — routes via phone tree to specific managing brokers or team leaders. Email-first outreach beats phone-first.
- **Top JC team leaders** (same-day W2 targets, all `verified` emails): Joelle Chilazi Group, Eddie Perez Group, Gerard Mattera Group, Mumoli Collective, Pinto Group, Sutherlin Group, Rosenberg Real Estate Group, Rosen Team, Wil Parkerson Team, Bickoff Team.
- **Top Hoboken team leaders** (from first 40 of 174-agent roster; pages 2-5 still to pull): Matt Perasso (2-agent RealTrends Verified team), plus another 30+ named producers.

## Auctus implications

- **Mercedes wedge needs rewriting** — the "Compass = sell Gap 13 only" rule was the central exclusion in [[broker-back-office-bundle]]. With Compass team leaders directly addressable, the W2 addressable universe in Hudson is materially larger than the prior framework implied.
- **Worth a `/compass refresh`** (Kenneth's call — JARVIS rule 5; wiki pages never edit compass.md).
- **Worth a `/dispatch mercedes`** to formalize Compass team leaders as a distinct ICP segment within the W2 bundle.
- **The "publicly-publishes-its-own-directory" pattern likely repeats** at KW (verify), Sotheby's (verify), Christie's (verified — Team Francesco runs independently at teamfrancesco.com).

## Related

- [[auctus-systems-and-ops]] — venture hub; this entity is a W2 ICP source
- [[hudson-county-real-estate]] — sub-vertical context
- [[broker-back-office-bundle]] — W2 product hypothesis; this entity revises its addressable universe upward
- [[2026-05-22-bmw-hudson-county-re-brokers-full]] — primary source for the publicly-enumerable claim
- [[2026-05-20-bmw-hudson-county-real-estate]] — prior run; treated Compass as opaque franchise
- [[2026-05-21-bmw-hudson-county-real-estate-call-ready]] — prior run; carried the 201-627-4947 regional line only

# TODO: pull Compass Hoboken roster pages 2-5 (agents 41-174). Verify KW / Sotheby's / Christie's publish similar public rosters.
