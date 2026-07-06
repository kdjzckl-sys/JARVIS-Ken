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
1. **House + Archetype name** — the identity claim, large. House-forward (§4a). Drawn from the locked 12-archetype engine taxonomy — never invented.
2. **Cinematic archetype visual** — a symbolic, faceless emblem/scene generated for the archetype (Pollinations/FLUX-schnell, commercial-safe). Never the user's face. This is what makes it *cinematic* not *quiz-cheap*.
3. **The hard truth** — one line that makes the user feel *seen* ("You don't lack discipline. You lack a self worth being disciplined for."). This is the revelation that triggers the share.
4. **The shadow** — one line naming what holds this archetype back. **This is the credibility lever** — a card that only flatters reads as a horoscope (Barnum effect) and cheapens the brand. A little discomfort = it feels real = it gets posted *and believed*.
5. **The becoming** — one forward line ("who you're walking toward") + subtle brand mark + the reveal link/handle.

**Why it gets shared:** it's a status/identity signal (Cialdini: social identity), it's flattering-but-honest (share-worthy because it's *true*, not just nice), and it's face-free so the barrier to post is near-zero. The archetype name becomes the comment-bait ("which one did you get?").

---

## 4. The reveal mechanism (input → archetype) — TAXONOMY LOCKED

**The taxonomy is decided — it's the real Astra engine, not a marketing invention.** The reveal card MUST output the same 12 archetypes the beta product ships, or the free reveal and the app are two different products (fatal for an identity brand). Canonical source of truth: `Alt.-Ego-/alt-ego-app.html` → `const ARCHETYPES` (line ~7104) + `SHADOWS` (~7239). Locked reference below (§4a).

**What the reveal outputs (per the engine):** a `primary` archetype, a `secondary` (modulates the primary; never the primary's own shadow), and a `shadow` archetype — plus the primary's **House** + **house motto**, its **pathway** (the becoming arc), and an **`edtBand`** ego-development stage (Forming / Consolidating / Integrated, per Cook-Greuter/Daniels ego-development theory).

**Input — keep the *public* reveal trivial (the Nano-Banana lesson):** the in-app engine seeds from birth intake (date/time/place → mock chart → trait-graph prior) **then** 8 free-text prompts (`ENGINE.PHASE2_PROMPTS`). For the *public* loop, **run the prompt-only path** — a subset of the 8 language prompts, no birth intake. Reasons: (a) birth time/place is high friction and kills the loop; (b) the astrology framing collides with the "sounds culty / is this real or vibes" objection for a cold, finance-native audience. Same 12-archetype output, lighter door. Birth intake becomes an optional depth step *inside* beta.

**Engine:** Claude-backed interpretation mapping the prompt answers → primary/secondary/shadow + the card lines, using the engine's own essence/shadow_watch/pathway copy as the grounding (below) so the card language matches the app verbatim.

**Honesty gate:** the reveal must feel *specific and slightly uncomfortable*, not universally flattering. Generic = Barnum = dead loop. Each archetype already ships a bespoke **shadow_watch** line (§4a) — use it; it's the credibility defense (§3.4).

---

## 4a. Canonical archetype taxonomy (LOCKED — mirror of the Astra engine)

12 archetypes. Each has a **shadow** (its failure mode under pressure), a **pathway** (the becoming arc), and a **House** (the tribal/social unit — this is the Brotherhood bridge, §7). Do not add, rename, or drop archetypes here without changing the engine — this table mirrors code.

| Archetype | Essence (one-line) | Shadow | Pathway | House | Motto |
|---|---|---|---|---|---|
| **Sovereign** | Quiet authority; builds order where there was none | The Tyrant | The Builder | Iron Throne | Govern yourself first. |
| **Sage** | Drawn to the truth beneath the surface; understanding is power | The Cynic | The Seeker | Open Eye | See clearly. Speak truly. |
| **Warrior** | Moves forward when others freeze; difficulty is its form | The Destroyer | The Forged | Standing Spear | Carry the weight. |
| **Creator** | Sees what isn't there yet; the world feels incomplete until given form | The Perfectionist | The Maker | First Mark | Make it real. |
| **Magician** | Senses how systems behave and bends them precisely | The Manipulator | The Architect | Hidden Lever | Transform the rules. |
| **Lover** | Feels the world in high resolution; connection is the point | The Addict | The Devoted | Open Heart | Devote without dissolving. |
| **Explorer** | Belongs to the road, not the destination; stillness feels dangerous | The Lost Wanderer | The Free | Long Road | Move toward what calls. |
| **Rebel** | Sees the cage others don't; loyal to truth, not order | The Outlaw | The Disrupter | Broken Crown | Burn what shouldn't stand. |
| **Caregiver** | Holds others up; strength felt, not announced | The Martyr | The Steward | Steady Hand | Hold without breaking. |
| **Hero** | Rises when called; discipline as a practice actually done | The Striver | The Ascendant | Rising Sun | Rise. Again. Now. |
| **Innocent** | Believes the world can be good; a clarity cynics envy | The Naive | The Pure | First Light | Stay open. Stay strong. |
| **Jester** | Sees the absurdity and makes it bearable; levity as intelligence | The Fool | The Light | Glass Mirror | Laugh and see clearly. |

**Card mapping (which fields go on the shareable):**
- **Hero element = House + Archetype.** Lead the card with the **House** ("House of the Iron Throne") — it's the more postable, tribal, status object *and* the natural Brotherhood on-ramp (Houses are already the social unit in-app, with live member counts). The archetype name sits under it.
- **Hard truth line** ← derived from the archetype `essence`.
- **Shadow line** ← the archetype's `shadow` + its `shadow_watch` copy (the credibility beat).
- **Becoming line** ← the `pathway` + `pathway_line`.
- **Keep OFF the public card:** `edtBand` (ego-development *stage* reads as a "level"/ranking — too internal and faintly judgmental for a public share). Reserve it for the in-app/waitlist profile. Secondary archetype is optional on the card (adds nuance, costs simplicity) — A/B it.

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
3. **No fabricated psychology — taxonomy is locked to the engine (§4a).** The reveal outputs the same 12 archetypes / shadows / Houses the app ships, using the engine's own copy. Never invent, rename, or add an archetype in marketing; if the engine's taxonomy changes, this doc changes with it. The free reveal and the beta product must be the *same* system.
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
1. ~~**Archetype taxonomy**~~ — **DECIDED (2026-07-05): locked to the engine's 12-archetype system** (§4a). No open question; it mirrors `alt-ego-app.html`.
2. **Public-reveal input** — confirm the prompt-only path (no birth intake) for the cold funnel. *Recommend: yes — birth data is friction + culty-read risk; same archetype output.*
3. **How deep is the free reveal** — just the card, or a paragraph? (Deeper = better share, more product given away pre-beta.)
4. **Email-gate placement** — before the card (more emails, lower completion) or after (higher completion, fewer emails). *Recommend: after the card, gate only the "full profile."*
5. **v1 surface** — standalone reveal page now, or wait and build it into the app at beta. *Recommend: standalone page now — the loop is the acquisition engine the north-star needs before beta.*
6. **Card lead unit** — House-forward (recommended, tribal + Brotherhood bridge) vs archetype-forward. *Recommend: House-forward.*
