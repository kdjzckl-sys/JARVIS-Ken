# Astra Reveal — the transformation growth loop

**Owner:** Ferrari (concept/seed) → Midas (posting) → Pagani (card visual) → Stark (reveal page) → Ultron (data/privacy gate). **Kenneth:** owns the archetype taxonomy + publishes.
**Status:** DESIGN (2026-07-05). Pre-beta, free-stack, no full app required for v1.
**Grounds:** `docs/ugc-content-playbook.md` §1a Stage-0 (one-prompt self-transformation loop), `areas/alt-ego/marketing-stack.md`, `areas/alt-ego/state.md` (north-star = IG reach/wk from zero; Rosebud owns solo know-yourself; Brotherhood is the differentiator).

---

## 0. The one-line

**A free, cinematic "who you actually are" reveal whose output is a shareable Identity Card people post *of themselves* — the card carries the invite, so every share recruits the next reveal and feeds the beta waitlist. The artifact is the ad.**

This is the Nano-Banana figurine loop (drove 10M new Gemini users) **inverted for a faceless identity brand**: the shareable artifact is not the user's face — it's a premium archetype card that says something aspirational-and-true about them. Face-free is a *feature* here, not a constraint (it's on-brand and lowers the barrier to share).

---

## 1. Why this loop, and why now

- **Distribution = the product.** Alt. Ego starts at 0 followers; the north-star is reach/week. A loop where each user's *output* is itself a reach event (a Story post) turns acquisition into a compounding artifact instead of a content grind.
- **It attacks Rosebud where Rosebud is weak.** Rosebud (Bessemer/Ferriss-backed) owns *solo* "know-yourself" introspection — private, journal-shaped, unshareable. Astra's reveal is **social by design**: the identity result is a status object you post. That's the wedge, and it's the on-ramp to Brotherhood (know → build → *prove*).
- **It's the top of the Astra funnel, given away.** The reveal ("Know Yourself") is Astra's first world. Handing it out free, as the hook, is the honest version of "the demo is the campaign" — the reveal *is* the product's first hit, and it earns the waitlist for Build + Prove.

---

## 2. The loop (closed cycle)

```
        ┌─────────────────────────────────────────────────────────┐
        │                                                         │
        ▼                                                         │
  ① SEE a friend's Identity Card on a Story / feed / X            │
        │  ("wait — what would MINE say?")                        │
        ▼                                                         │
  ② TAKE the reveal  (60–120s: a few sharp prompts, no signup wall)│
        │                                                         │
        ▼                                                         │
  ③ GET your Identity Card  (archetype + one hard truth +          │
        │   your shadow + who you're becoming — cinematic, dark)  │
        ▼                                                         │
  ④ EMAIL-gate the *full* profile → JOIN WAITLIST                  │
        │   (card is free + instant; the deeper read opens in beta)│
        ▼                                                         │
  ⑤ SHARE the card  (Story-native 9:16, one tap; card carries      │
        │   the archetype + the reveal link + comment-bait) ──────┘
        │
        └──► feeds NORTH-STAR (reach/wk) AND the beta waitlist simultaneously
```

Two outputs from one action: **reach** (the shared card) and a **lead** (waitlist email). Cycle time is short (<2 min) → fast compounding.

---

## 3. The artifact — the "Identity Card" (the shareable)

The entire loop lives or dies on whether people *want to post this card*. Design target: it reads like a premium collectible / dossier, not a BuzzFeed result.

**Format:** 9:16 Story-native (primary share surface) + a 4:5 feed cut. Dark, cinematic, minimal, finance-native restraint. Screenshot-perfect *without* the app frame (people will screenshot, so the bare card must stand alone).

**Elements (5, in order):**
1. **Archetype name** — the identity claim, large. *(taxonomy comes from the real Astra engine — see §4; do not ship invented names as canon.)*
2. **Cinematic archetype visual** — a symbolic, faceless emblem/scene generated for the archetype (Pollinations/FLUX-schnell, commercial-safe). Never the user's face. This is what makes it *cinematic* not *quiz-cheap*.
3. **The hard truth** — one line that makes the user feel *seen* ("You don't lack discipline. You lack a self worth being disciplined for."). This is the revelation that triggers the share.
4. **The shadow** — one line naming what holds this archetype back. **This is the credibility lever** — a card that only flatters reads as a horoscope (Barnum effect) and cheapens the brand. A little discomfort = it feels real = it gets posted *and believed*.
5. **The becoming** — one forward line ("who you're walking toward") + subtle brand mark + the reveal link/handle.

**Why it gets shared:** it's a status/identity signal (Cialdini: social identity), it's flattering-but-honest (share-worthy because it's *true*, not just nice), and it's face-free so the barrier to post is near-zero. The archetype name becomes the comment-bait ("which one did you get?").

---

## 4. The reveal mechanism (input → archetype)

**Input — keep it trivial (the Nano-Banana lesson):** 60–120 seconds. A short set of sharp forced-choice + 2 open prompts, evocative not clinical (Astra voice, not a personality test). No signup wall *before* the result — friction before the payoff kills the loop.

**Engine:** Claude-backed interpretation mapping answers → the archetype + the four card lines, grounded in Astra's real basis (ego-development / Daniels 2018 / mimetic-theory / archetype matching per the product). 

> **Do not fabricate the taxonomy.** The canonical archetype set is defined by the real Astra engine / Kenneth — this spec builds the *loop around* that output, it does not invent the psychology. For prototyping, use a clearly-labeled placeholder set (e.g. "The Architect / The Flame / The Sentinel / The Seeker …") and swap in the real taxonomy before any public launch. Shipping invented archetypes as canon violates the no-fabrication rule and the "is this real or vibes" objection in the Alt. Ego profile.

**Honesty gate:** the reveal must feel *specific and slightly uncomfortable*, not universally flattering. Generic = Barnum = dead loop. The shadow line (§3.4) is the defense.

---

## 5. The share loop mechanics

- **One-tap Story share.** The result screen's primary CTA is "Share your card" → pre-rendered 9:16 image → native share sheet. Frictionless share is the single biggest K-factor lever.
- **The invite is baked into the artifact.** Every card carries the archetype + the reveal link/handle in-image, so a screenshot (which strips app UI) *still* carries the invite. Never rely on the caption to carry the link.
- **Comment-bait, on-brand.** "Which archetype did you get?" — curiosity, not "drop a 🔥 in the comments" (that violates the voice gate).
- **The pull is the friend's card, not an ad.** ① in the loop is a *peer's* result, which reads as discovery, not marketing (the Cal-AI stealth lesson from the pattern library).

---

## 6. Organic seeding (Stage 0 + Stage 3)

The loop needs a first cohort. Ferrari/Midas seed it with reveal content that shows the **card as the payoff**:

- **Stage-0 impossible-reveal hook** (`playbook §1a`): a shattering mask / forming emblem that resolves into an archetype card — cinematic, faceless, free-stack (Pollinations start frame → Colab-LTX). The weirdness is the hook; the card is the reveal.
- **"I did the Astra reveal and it said this" reels** — the card as the reveal beat, in the premium dark voice. Anchor-atomize one founder-captured riff on identity into several (playbook §4).
- **The "post your card" campaign** (Midas) — once the reveal page is live, the explicit prompt: take it, post your card, tag. This is the ignition.

---

## 7. Waitlist + Brotherhood handoff

- The **free reveal = Astra's first world (Know Yourself)**. To *Build* (Higher-Self) and *Prove* (Brotherhood) → **join the beta waitlist** — email-gated at the result, framed as "your card is free and instant; your full profile + the path opens in beta."
- **Brotherhood tie-in** (the differentiator, per Kenneth's Jul-3 spec): "your archetype is who you are — Brotherhood is where you prove you're becoming it." The card is the identity; Brotherhood is the witnessed record. This is the bridge Rosebud can't build.

---

## 8. Loop math + metrics

**K-factor** `K = i × c` — `i` = cards shared per reveal, `c` = reveals started per shared card seen.
- `K ≥ 1` = self-sustaining exponential. Realistically pre-beta `K ≈ 0.3–0.6` is already a strong amplifier (each cohort brings 30–60% more for free) on top of paid/organic seeding.
- Levers: **`i`** ← card shareability + one-tap share + in-image invite. **`c`** ← reveal appeal + zero pre-result friction + the hard-truth hook.

**Instrument (tie to north-star + waitlist):**

| Signal | What it tells you | Floor to act |
|---|---|---|
| Reveal completion % | is the input too long / not compelling | <60% → shorten input / stronger hook |
| **Share rate** (cards shared ÷ reveals done) | the core `i` lever — is the card post-worthy | <15% → the card isn't status-worthy; redesign |
| Card-share → reveal conversion (`c`) | is the in-image invite pulling | track via per-card UTM/ref code |
| **K-factor** (`i × c`) | is the loop compounding | <0.2 → loop is decorative, fix the card |
| Reach/wk from shared cards | north-star contribution | the point of the whole loop |
| Waitlist joins ÷ reveals | monetizable intent | the only metric that pays pre-beta |

**Decision rule:** the card's **share rate is the make-or-break number** — everything upstream (hook, reveal) only matters if the output gets posted. Optimize the card first, the funnel second.

---

## 9. Build plan (free stack, pre-beta, phased)

**v1 needs no finished app — a lightweight reveal page + a card generator.**

- **Phase 0 — Seed (now, no build):** Ferrari/Midas ship 3–5 reveal reels (Stage-0 + "card as payoff") to start the account and validate the *hook* before building the page. Card shown as a rendered concept.
- **Phase 1 — The reveal page (Stark + Pagani + Ultron):**
  - **Stark:** a single dark reveal page (Next.js, in the existing Alt. Ego repo `Alt.-Ego-`/Supabase `oinualxjxvyyysxypdfj`) → Claude-backed reveal → renders the card (Pollinations/FLUX archetype image composited into an HTML/Canva card template) → email capture → share sheet.
  - **Pagani:** the card visual system — archetype emblem generation (free stack), the 9:16/4:5 templates, the dark premium type treatment.
  - **Ultron (gate — mandatory):** identity answers are **sensitive personal data**. Store the **minimum** (email + archetype result + consent), **never raw introspection unless explicitly consented**; Supabase RLS + per-user isolation; email double-opt-in; rate-limit the reveal endpoint; the Anthropic key stays server-side. Ultron audits before it goes public.
- **Phase 2 — Ignite:** Midas runs the "post your card" campaign; instrument K-factor; A/B card designs + reveal hooks; kill the low-share-rate card variants.
- **Phase 3 — Fold into beta:** the reveal becomes Astra's real onboarding first-run in the app; the waitlist cohort converts; Brotherhood handoff goes live.

---

## 10. Guardrails (non-negotiable)

1. **Faceless holds — and helps.** The card is face-free by design (no user photo, no synthetic founder). On-brand *and* a lower share barrier.
2. **Premium, not quiz-cheap.** The cinematic card + the shadow-truth line are what separate this from a BuzzFeed quiz. If it reads as a personality test, it cheapens the brand and hands Rosebud the premium lane — kill it and redesign.
3. **No fabricated psychology.** Archetype taxonomy + interpretation come from the real Astra engine/Kenneth. Placeholder archetypes must be labeled as such and swapped before public launch.
4. **Privacy is the trust gate.** Sensitive introspective data → minimize, consent, RLS, Ultron-audited before public. A trust breach here poisons an *identity* brand more than most.
5. **Never auto-post.** Users share their own card; the brand account publishes seeds manually (org rule).
6. **Commercial-safe visuals.** FLUX.1-schnell / LTX only on anything published (marketing-stack rule).

---

## 11. Where it breaks (watch these)

- **Barnum effect** — if results feel generic, credibility dies and nobody shares. *Mitigation:* the hard-truth + shadow lines must be specific and a little uncomfortable. This is the #1 risk.
- **Share rate too low** — a beautiful card nobody posts is a dead loop. *Mitigation:* obsess over §8 share rate; the card is the product, not the reveal.
- **Premium cheapening** — a "quiz" can nick the positioning. *Mitigation:* cinematic execution + test the reveal's *perceived* premium against Rosebud, don't assume.
- **Privacy / trust** — an identity brand can't afford a data scare. *Mitigation:* §10.4, Ultron-gated, minimal storage.
- **Rosebud response** — they could bolt on sharing. *Mitigation:* the moat isn't the card, it's the **card → Brotherhood proof arc** (know → build → prove) they don't have. Lead the loop toward Brotherhood, not just the reveal.

---

## Decisions Kenneth owns before build
1. **Archetype taxonomy** — the real Astra set + the mapping logic (blocks the reveal engine).
2. **How deep is the free reveal** — just the card, or a paragraph? (Deeper = better share, more product given away pre-beta.)
3. **Email-gate placement** — before the card (more emails, lower completion) or after (higher completion, fewer emails). *Recommend: after the card, gate only the "full profile."*
4. **v1 surface** — standalone reveal page now, or wait and build it into the app at beta. *Recommend: standalone page now — the loop is the acquisition engine the north-star needs before beta.*
