# Alt. Ego — IG Reel Format Spec

**Source:** Kenneth's Jul 3 feedback ("The reel formatting and content creation has to change before
posting. It needs to look at the IG account and adjust the reels & posts to them.") + Ferrari comp
research (Rosebud, Cal AI, Status AI, Momo — runs 2026-06-15 through 2026-07-01), + the reach-
mechanism layer (`2026-07-10-altego-spec-compliance-fix.md`), + the observed-grid reference
(`2026-07-28-finch-cross-platform-decode.md`), + the live owned-account baseline
(`2026-07-30-altdotego-owned-account-baseline.md`).
**Last updated:** 2026-08-06 by Ferrari — folded in the 07-10 mechanism layer (send-first outro,
6-archetype hook taxonomy, tag ladder) and the 07-30 grid-architecture decision. The 07-08 → 08-06
gap is the single cause of two consecutive batch failures (07-14, 07-15); see §Changelog.

---

## Hook card (first 1.5 seconds — the scroll decision)

**Non-negotiable: all hook text appears at 0s, instantly.** No animated-in text resolving over
1–2s. The Remotion `hook` field and `cards[0].text` are the same moment — both visible the
instant the reel starts. Hard-cut to card 1 immediately after.

- Correct: hook + card[0].text both at frame 0, simultaneous.
- Wrong: word-by-word fade-in, staggered lines, or text that resolves over 2.5s.

Hook length: ≤9 words. One tension, one line. No setup.

---

## Hook taxonomy — the 6 archetypes (added 2026-08-06, from the 07-10 mechanism layer)

The spec previously constrained hook *length* and *timing* but said nothing about hook *structure* —
which is where the reach actually comes from. Every hook must be classifiable as one of these six.

| # | Archetype | Pattern | Signal it drives |
|---|---|---|---|
| **A** | **Second-person accusation → reframe** | "You're not [self-blame]. You're [reframe]." ~6–8 words. | **SEND** + save |
| B | Self-revelation / secret | "This [thing] told me something true about myself." | SAVE + comment |
| C | Number / stat callout | "[N]% of [group] [fail to X]." | SAVE (reference-worthy) |
| D | POV / identity-fantasy | "POV: you [desirable identity state]." | COMMENT |
| E | Category-reframe / enemy-naming | "[Familiar category] doesn't work / is lying." | COMMENT (argue) + save |
| F | Future-pace | "What would your [higher self] look like?" | SAVE (aspiration) |

**The load-bearing read: sends come almost exclusively from Archetype A.** A is the only archetype
that implies a *relationship* — "a friend needs to hear this" is the psychology of a send. B/C/E/F
drive saves and comments; D drives comments. Nothing but A reliably drives the top ranking signal.

**Standing batch rules:**
- **≥1 send-native hook (A, or the Brotherhood send construction) in every batch.** Non-negotiable.
- **≤40% enemy-naming (E) per batch.** Alt. Ego's natural voice over-indexes hard here — the 07-10
  audit found **~9 of 18 hooks were E and 0 of 18 were send-native.** E hooks are on-brand and sharp;
  they are simply *off-signal* for the 0-follower problem.
- **≥3 distinct archetypes per batch.** No single-note batches.
- An accusation that accuses and *stops* is not Archetype A. A resolves toward relief.

---

## Caption structure

**Rule: hook line comes first, above the fold.**

A reader who doesn't tap "more" should still feel the tension. Above-fold target: ~110–118 chars.

Template:
```
[Hook line — same tension as the reel opener, ~60-80 chars]
[1–2 lines of context or tension escalation]
→ [Soft CTA: "Alt. Ego" / "waitlist in bio"]
```

Wrong pattern (current reels): opening with research attribution ("Loevinger's research ran for
50 years") or setup context. That's the second line, not the first.

---

## Hashtags — THE LADDER (1 tiny + 2 mid + 1 branded)

> **SUPERSEDED 2026-07-10, folded in 2026-08-06.** The old rule was a flat "3–5 tags, 1–2 branded +
> 2–3 niche." Directionally right, mechanically wrong, and it failed two batches.

**The mechanism.** A hashtag is no longer a followable feed (IG killed hashtag-following Dec 13
2024). It is now purely a **retrieval signal that tells the ranker which corpus to rank you inside.**
At 0 followers with no engagement history, you are ranked against the *entire* corpus of that tag.
On a mass tag you lose to millions of established posts with real velocity. On a thin tag the
competitive set is small enough that your first sends/saves register as high velocity and **win the
small pool** — which is what earns promotion out of it.

**Exactly 4 tags per post, in this ratio:**

| Slot | Count | Purpose | Use |
|---|---|---|---|
| **Tiny / ownable** | **1** | The pool you can actually WIN at 0 followers. Early velocity converts to rank here. | `#egodevelopment`, `#verticaldev` |
| **Mid** | **2** | The promotion target — you graduate here once the tiny pool gives you velocity. | `#selfdevelopment`, `#knowyourself` |
| **Branded** | **1** | Owns the search term, builds the eventual branded corpus. | `#altego` |

Canonical default set: `#egodevelopment #selfdevelopment #knowyourself #altego`

**Hard rules:**
- **Exactly ONE branded tag.** `#altego` and `#identityintelligence` together = 2 branded = off-ladder.
  `#identityintelligence` is the one to drop.
- **Never mass-generic:** `#motivation`, `#mindset`, `#success`, `#inspiration`. Also **`#brotherhood`
  — it is a large generic pool and fails this rule** despite being on-theme.
- Do not exceed 4. Padding to 5 dilutes the tiny-pool bet, which is the only slot that can win.

**Honest data gap:** exact corpus sizes are no longer recoverable (IG deprecated the public
post-count display in Dec 2024). The *relative* ordering is safe; any specific count would be
fabricated. Do not put tag volumes in a deck.

---

## Outro / end card (CTA) — SEND-FIRST, TWO-VERB

> **SUPERSEDED 2026-07-10, folded in 2026-08-06.** The old rule was save-first single-verb. It was
> wrong and it failed two batches. It is retained at the bottom of this section as a DEAD RULE so
> nobody re-derives it. Do not use it.

**The mechanism.** IG ranks cold reach on **sends-per-reach** — Mosseri (Jan 2025): *"One of the most
important signals we use in ranking is sends per reach."* A **save** is a private bookmark: one
person, no second human, a mid-funnel *return* signal. A **send** physically places the reel in a
non-follower's DM AND fires the top ranking signal. At 0 followers the binding constraint is cold
reach, not return — so the outro engineers a **send first, save second.**

**Format — two verbs, in this order:**
```
Send this to the [specific person] who [tension]. Save it for [the moment it applies]. Waitlist in bio.
```

**The two hard constraints on the send clause:**
1. **It must name a RELATIONSHIP, not a number.** "Send this to the one who'd notice" ✅ —
   "share with 5 friends" ❌ is engagement-bait and gets suppressed. Recipient-specificity is the
   whole conversion mechanic.
2. **The save clause is the fallback**, never the lead — it catches the viewer with no one to send
   to and still banks the return signal.

Correct examples (Alt. Ego voice):
- `Send this to the one you'd build with. Save it for the night you're doing it alone. Waitlist in bio.`
- `Send this · to the one who'd notice. Save it for the week you slip. Waitlist in bio.`
- `Send this to one of your five. Save it and name the other four. Waitlist in bio.`

**Why this is strategy, not a CTA preference:** Brotherhood is an invite-based accountability cell.
A viewer who sends a reel to "the one you'd build with" has just *rehearsed the product's core
action*, and the recipient is a pre-qualified Brotherhood lead. The send is simultaneously the
acquisition lever and the product-loop primer. A save can do neither.

Never: "Follow for more" (valueless at 0 followers), naked brand drop without a CTA, a send clause
that asks for a count instead of a person.

<details><summary>DEAD RULE — save-first single-verb (2026-07-08 → 2026-07-10). Do not use.</summary>

> ~~At 0-follower stage: save-bait before bio-link. Format: `"Save this · [one-word action].
> Waitlist in bio."`~~ Superseded — optimizes the mid-funnel return signal while the account's
> actual constraint is cold reach. Caused the 07-14 batch (5/5 reels) and the 07-15 batch (4/4 IG
> cuts) to fail the format gate.
</details>

---

## What NOT to use — Kenneth's explicit rejects

- **Gaming / D&D register**: "character sheet", "build sheet", "cheat code". Wrong brand tone.
  These appeared in the Jun-30 Midas batch. That batch must not post as-is.
- **Animated hook text** that resolves over time. Instant only.
- **Generic hashtag mass-targeting** (#motivation, #mindset, #success).
- **Talking-head, synthetic founder, selfie format.** Faceless is the brand rule.

---

## Brotherhood spec (Kenneth, Jul 3)

Brotherhood = connecting with like-minded people. Inner circle = invite your friends to it, post
on the feed space to build your score as a member of the community, network with people.

The inner circle is a **social accountability cell** with a feed, a score, and a network — not a
gamified quest tier. Every Brotherhood reel must use this language and no other.

---

## Grid architecture (added 2026-08-06 — the 07-30 decision)

Every rule above governs an **individual reel**. None governed what the **profile** looks like. At
0 posts the first ~9 posts ARE the grid, and the grid is where the follow decision happens after a
Reel drives a profile visit.

**Reference: Finch (@finchcare) — GRID ARCHITECTURE ONLY.** The only competitor grid the fleet has
ever actually observed (native fetch ×2, 2026-07-28: 498K followers, 2,157 posts, static text/illustrated
cards, bold text overlay on every tile, no product screens, no faces, no in-image CTA).

**The rule:**
- **One static text-card per tile.** Template-consistent so the grid reads as a deliberate system
  from post 1. (A Reels-thumbnail grid auto-selects mid-motion frames and reads as visual noise
  until ~post 30. Alt. Ego will be judged on its first nine.)
- **No faces. No product screens. No in-image CTA.**
- **The hook card doubles as each Reel's custom cover.** This is the whole trick and it costs
  nothing — the hook card is already produced as frame 0 of every reel. Export it as the cover and
  the grid coheres while every post remains a video.

⛔ **The Finch PALETTE is explicitly REJECTED.** Finch is pastel, warm, hand-illustrated, cartoon,
soft — the exact inverse of Alt. Ego. **Alt. Ego's default stands: dark, cinematic, premium, minimal,
near-black field, serif type, faceless.** We are copying the *structure* (one message per tile,
template-consistent, legible at thumbnail size), never the look, the illustration style, or the register.

**This does not conflict with video-primary.** Reels are the *reach* unit (they reach non-followers
via Reels feed and Explore); the grid is the *conversion* unit (what a visitor sees after a Reel sends
them there). Keep video-primary for reach; set the hook card as the custom cover for the grid.

---

## Owned account — VERIFIED BASELINE (2026-07-30, re-verified 2026-08-06)

The handle is **@altdotego**. Verified live and independently by Ferrari on 2026-07-30 and again on
2026-08-06 — page `<title>` returns `Alt. Ego (@altdotego) • Instagram photos and videos`.

| Field | Value (unchanged across both runs) |
|---|---|
| Status | **Real, public, resolving** |
| Posts | **0** |
| Followers / Following | **7 / 5** |
| Bio | `Know yourself. Build yourself. Prove Yourself. Beta launch Summer/Fall 2026` |
| Link in bio | `www.alt-ego.org` — live waitlist, independently confirmed |
| Highlights / category label | None |

**Other platforms are NOT unlocked by this.** YouTube `@altdotego` returns a hard **404 — the channel
does not exist**. TikTok, X and Reddit returned platform blocks on both runs — **unverified, which is
not the same as absent.** Do not schedule cuts against an unverified surface.

**Two open actions that gate the first post (Kenneth, ~1 min each):**
1. **Convert @altdotego to a Business or Creator account.** Alt. Ego's north-star is content
   reach/week. **Reach and saves are Insights-only, and Insights require Business/Creator.** If the
   account is Personal, the north-star metric is unmeasurable from post 1. (Sends are hand-counted
   either way — they are not in Insights.)
2. **Add an explicit waitlist line to the bio.** Every outro says "Waitlist in bio," but the bio never
   says "waitlist" — it lands the viewer on an unlabelled URL. Small fix, directly on the conversion path.

---

## Changelog

- **2026-08-06 (Ferrari)** — Folded in the 07-10 mechanism layer and the 07-30 grid decision. Four
  changes: (1) outro rewritten save-first → **send-first two-verb**, old rule retained as a marked
  DEAD RULE; (2) hashtags flat-set → **1 tiny + 2 mid + 1 branded ladder**, `#brotherhood` explicitly
  banned; (3) **6-archetype hook taxonomy added** (did not exist before) with per-batch quotas;
  (4) **grid architecture added** (did not exist before) — Finch structure, palette rejected, hook
  card = custom cover. Obsolete "IG handle status" section replaced with the verified baseline.
  **Cause of edit:** this file was never updated after 2026-07-10, and Midas correctly complied with
  it, so the 07-14 batch (5/5) and 07-15 batch (4/4 IG) both failed the format gate on the same two
  rules. Stale-artifact failure, not an execution failure.
- **2026-07-08 (Ferrari)** — Initial spec from competitor decode (Rosebud / Cal AI / Status AI / Momo).
