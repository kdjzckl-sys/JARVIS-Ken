---
title: AI chatbot regulation (companion / character / mental-health)
type: concept
created: 2026-05-20
last_updated: 2026-09-15
sources: [2026-05-20-bugatti-alt-ego-landscape-map, 2026-07-28-regulating-for-ai-legitimacy, 2026-09-15-k-bench-a-clinically-calibrated-benchmark-for-evaluating-lar]
tags: [alt-ego, regulation, consumer-ai, compliance]
status: stub
---

# AI chatbot regulation

The regulatory wall built around the AI companion / character / mental-health chatbot category in 2025–2026. Defines what [[alt-ego]] must sit outside of.

## Active enforcement vectors (per [[2026-05-20-bugatti-alt-ego-landscape-map]])

### Statutes effective

- **California SB 243** (effective Jan 1, 2026) — companion chatbot disclosures and safety protocols. *The definitional boundary determines whether Alt. Ego falls inside or outside.*
- **Utah HB 452** — mental health chatbots must disclose AI status.
- **New York** — AI companions must contain suicide-ideation detection protocols and non-human-status reminders.

### Federal probes / orders

- **FTC 6(b) order Sept 2025** — to Alphabet, Character Technologies, Instagram, Meta, OpenAI, Snap, xAI re: minor safety in chatbots.

### State AG actions

- **Kentucky AG** — first lawsuit filed Jan 2026.
- Multiple state AGs investigating Character.ai.

### Enforcement actions

- **Italy DPA** fined Luka (Replika) €5M for GDPR violations (April 2025).
- **App Store / Play Store** globally delisted Talkie, LiveMe, Tango mid-2025.

### Settlements

- **Character.ai + Google** agreed to settle Garcia and related teen-suicide lawsuits (Florida, Texas, Colorado, New York), Jan 2026.

### Self-imposed actions (regulatory pressure response)

- **Character.ai**: banned U18 from open-ended chats Oct 2025.

## Implications for [[alt-ego]]

> "Building Alt. Ego with U18 in scope is a regulatory minefield. Building Alt. Ego as 18+ only, with explicit non-companion / non-mental-health positioning, sidesteps most of the live enforcement vectors." — Bugatti

The product disciplines this forces:

1. **18+ only.**
2. **Not a companion.** Not a friend, not a romantic partner, not a therapist.
3. **Not mental health treatment.** Identity-development / aspirational, not clinical.
4. **Pull through CA SB 243 implementation guidance** (next-pass action) to confirm the definitional boundary of "companion chatbot."

The Bugatti brief frames it tighter: *"Positioning discipline matters more than product detail in the deck."*

## Next-pass action (from Bugatti)

> "California SB 243 implementation guidance (effective Jan 1, 2026). Legal disclosure language, age-verification requirements, and 'companion chatbot' definition specifically. The definitional boundary determines whether Alt. Ego falls inside or outside the regulation."

## Legitimacy-theory layer (added 2026-07-28)

The enumerated statutes above answer *what* is regulated. The paper [[2026-07-28-regulating-for-ai-legitimacy]] (arXiv:2607.24391) answers *why* — the underlying regulatory objective is **sociological legitimacy**: the belief among those subject to AI power that it is exercised rightfully. Performance and safety (alignment) do not produce that belief.

Social media proved the concept: platforms delivered enormous metric gains and still triggered a legitimacy crisis because publics questioned who authorized a handful of firms to set the rules of speech, visibility, and knowledge. AI companion and identity platforms face the same structural risk.

The three portable regulatory principles from that paper bear on Alt. Ego specifically:
- **Integration** — seat AI identity-rule-setting in venues users already treat as authoritative (not just an opaque proprietary model)
- **Familiarity** — present identity conclusions and reasoning in locally credible forms
- **Contestation** — guarantee users a credible second look at their identity profile, with real remedies if they dispute it

"Thin legality" (privacy disclosures, age gates) buys some recognition — but invites legitimacy-washing if the form (disclosure) drifts from practice (black-box outcome). "Thick legality" requires public authorship of the rules that bind. See [[ai-governance-legitimacy]] for the full framework.

## Sources

- [[2026-05-20-bugatti-alt-ego-landscape-map]] — primary source; enumerated statutes; Alt. Ego positioning constraints
- [[2026-07-28-regulating-for-ai-legitimacy]] — legitimacy-theory layer; arXiv:2607.24391; sociological legitimacy as the regulatory objective
- [[2026-09-15-k-bench-a-clinically-calibrated-benchmark-for-evaluating-lar]] — K-Bench (arXiv:2609.15855); first empirical benchmark grounding for the NY suicide-protocol regulation and CA SB 243 compliance surface; 125 LLM configurations evaluated against 200 multi-turn mental health vignettes; clinician-calibrated; load-bearing: elevated reasoning = no average improvement; the K-Bench leaderboard (www.k-bench.ai) is the live compliance reference for LLM mental health safety; Auctus delivery surface #60; paper #134 in JARVIS cluster; D61 in [[agentic-evaluation]]

## Related

- [[alt-ego]] — venture; positioning constraint
- [[llm-mental-health-safety]] — evaluation domain this compliance surface defines; K-Bench is the benchmark
- [[character-ai]] — canonical regulated target
- [[replika]] — canonical regulated target
- [[ai-governance-legitimacy]] — legitimacy-theory framework explaining why this regulation exists
- [[2026-05-20-bugatti-alt-ego-landscape-map]] — primary source (enumerated statutes)
- [[2026-07-28-regulating-for-ai-legitimacy]] — legitimacy-theory layer source
