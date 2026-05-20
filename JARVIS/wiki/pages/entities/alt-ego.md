---
title: Alt. Ego
type: entity
created: 2026-05-18
last_updated: 2026-05-20
sources: [2026-05-18-waiting-for-motivation-rethink, 2026-05-19-cook-greuter-edt-summary, 2026-05-19-loevinger-ego-development-wiki, 2026-05-19-daniels-2018-enneagram-ego-development]
tags: [alt-ego, venture, product, gamified-app, ego-development]
status: draft
---

# Alt. Ego

AI-powered, gamified app platform for persona/character development. Beta launch target: summer or fall 2026.

Role in Kenneth's thesis: the biggest bet. The venture the long-term holding company is built around.

## Theoretical anchor (added 2026-05-19)

Alt. Ego operates in the territory of **adult ego development** — the same domain mapped by [[ego-development-theory]] (Loevinger / Cook-Greuter, 50 years of empirical work). Three ingested sources hand the product an explicit design spec:

- 2026-05-19-cook-greuter-edt-summary
- 2026-05-19-loevinger-ego-development-wiki
- 2026-05-19-daniels-2018-enneagram-ego-development

The literature distinguishes **horizontal** (skills, content, achievement) from **vertical** (stage of meaning-making) development — see [[vertical-development]]. "Persona/character development" can mean either; Alt. Ego has to decide which.

## Four design constraints from the literature

From Manners et al. (2004), validated empirically by Daniels et al. (2018) (2026-05-19-daniels-2018-enneagram-ego-development):

Effective vertical-development interventions are:

1. **Structurally disequilibrating** — present the user with information their current paradigm can't easily absorb
2. **Personally salient** — about *them*, not abstract
3. **Interpersonal** — real other humans, not just AI
4. **Emotionally engaging** — felt sense / body, not just cognition

**Pure AI-chat persona prompting hits 1 and 2; misses 3 and 4.** This is the most concrete strategic implication the ingest produced.

## Dose-response

In the Daniels 2018 study, **40-50h of structured training produced statistically significant ego-stage advancement; sub-20h did not** (2026-05-19-daniels-2018-enneagram-ego-development). Sample was self-selected and skewed female/middle-aged so be cautious about generalization — but the order of magnitude is real and matches the broader contemplative-practice literature.

**Implication for Alt. Ego:** a 5-minute-per-day journaling app cannot honestly claim vertical effects. Either reposition as horizontal (persona content + self-knowledge), or commit to a 40+ hour deep engagement loop.

## What [[enneagram]] adds

A **content** model of personality (9 type patterns) that pairs cleanly with EDT's **structure** model (stages of meaning-making). Type is stable; stage develops. Alt. Ego may want both axes — the persona system as type-like content, plus level-up mechanics that reflect actual stage development if vertical effects are claimed.

The **Narrative Tradition's "type panels"** — live interviews with real representatives of each type — are hypothesized as the active mechanism in the empirical study. Translation for a digital product: there may need to be a real-human storytelling layer (curated user-generated content, live panels, peer interviews), not only AI-generated personas.

## Measurement

If Alt. Ego wants to claim "you advanced one stage," it has to measure stage. The **WUSCT** (Washington University Sentence Completion Test) is the validated instrument — sentence-completion stems scored by trained raters against published manuals (2026-05-19-loevinger-ego-development-wiki; 2026-05-19-daniels-2018-enneagram-ego-development). Asymmetric: users can fake lower, not higher.

Building a WUSCT-style assessment into Alt. Ego (LLM-scored, with calibration against human raters) is a viable feature. **Without it, "ego development" claims are unmeasurable.**

## Goal-setting check (per [[goal-setting]])

Beta plan against SMART (2026-05-18-waiting-for-motivation-rethink):

- **S**pecific: ❌ "beta launch" is undefined. What ships? Closed alpha to N users? Public TestFlight? Web waitlist?
- **M**easurable: ❌ no success criteria. # signups? retention curve? persona-completion rate? **Now also**: any planned stage-measurement against EDT?
- **A**chievable / **R**ealistic: unknown until S/M are set.
- **T**ime-bound: partial — "summer or fall 2026" is a six-month window, not a deadline.

This gap remains. Per [[goal-setting]] this is the "exercise more" failure mode.

## Open product questions the ingest opened

- **Position**: vertical-development product (high bar, ≥40h, measurable on WUSCT, real-human layer required) vs. horizontal product (persona content, self-knowledge, lower bar)? The middle position — marketing vertical, delivering horizontal — is the dangerous one (see [[vertical-development]]).
- **Type system**: borrow Enneagram, invent a custom one, or hybrid? Borrowing brings 50 years of body-of-work; inventing risks pseudoscience.
- **Real-human layer**: are type panels viable in app form (curated UGC + livestreams)? Or is this where the product should differentiate by combining AI-generated diverse-perspective synthesis with real testimonials?
- **Stage assessment**: ship a WUSCT-style measure? Or refuse to make stage claims and stay in the horizontal lane?
- **Where would Kenneth himself score on the WUSCT?** Worth knowing. Founder mismatch with target user matters here.

## Agent research feeds

Alt. Ego is the hub of one of the two wiki webs (see `wiki/CLAUDE.md` §7a). Two subagents feed this page; every brief they produce is ingested as a source page that links back here.

| Agent | Role | Pending briefs in `raw/agents/<agent>/` |
|---|---|---|
| `bugatti` | Research — startup + VC landscape, funding rounds, new entrants, competitor moves, structured data (cap tables, term sheets, comparable rounds). | _(none yet)_ |
| `ferrari` | Marketing — multimodal, lives inside Instagram. Hook structure, content cadence, founder-led patterns, growth loops. Knows GTM theory cold. | _(none yet)_ |

When the first Bugatti/Ferrari briefs land, they get ingested as source pages with `[[alt-ego]]` as the first connection.

## Related

- [[kenneth]]
- [[auctus-systems-and-ops]] — sister venture, cashflow (separate wiki web)
- [[gtm]] — relevant patterns: PLG, community-led, founder-led
- [[psychology]] — informs the persona/character mechanics
- [[goal-setting]] — gap currently load-bearing on the beta plan
- [[ego-development-theory]] — **operating theory of the product**
- [[cook-greuter-stages]] [[loevinger-stages]] — the maps
- [[enneagram]] — content model
- [[postconventional-development]] [[vertical-development]]
- [[meaning-making]]
- [[jane-loevinger]] [[susanne-cook-greuter]] [[david-daniels]] [[terry-saracino]] — researchers behind the theoretical anchor
