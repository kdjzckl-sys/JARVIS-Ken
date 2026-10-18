---
agent: bugatti
query: Map the current state of Habit Doom (Anti-Cheat) in the consumer AI / persona / gamified self-dev / creator-monetization landscape (watchlist #3, maybach 2026-08-16 / 2026-09-13)
date: 2026-10-18
mode: default
scope: Single company, product read. Habit Doom (Richard Andrews Thattil, Mumbai; iOS id 6757255783, Android com.unmanagedboy.habitdoom). Four questions from the watchlist entry: what Anti-Cheat checks and can't check; whether verification ever reaches another human; scale and why it's free; escalation tell (group tier, peer confirmation, real identity).
top_finding: Anti-Cheat is free at every tier, runs on-device, and has no account, server or peer surface. The vendor's own article says a mismatched photo passes if the user taps "stand by". Scale proxies are 1K+ Play downloads, 50 iOS ratings across six storefronts, and a founder-reported 726 installs / 205 active users through May 2026. Read in the implications section: confirming evidence for the peer-attested re-anchor.
---

VERIFY: (1) "726 installs through May 2026, 205 active users, D7 26.5%" is founder-reported, single source (habitdoom.com/blog/growth-mindset-habits). (2) "No social/peer layer" is absence-of-evidence across the site, App Store description and terms; it could ship in any release.

# Habit Doom (Anti-Cheat): deep map

## Restate
Habit Doom has been cited in two briefs as the thing that took habit verification to $0 (bugatti 2026-07-28 cohort sweep, ferrari 2026-08-03 brotherhood decode) and deep-mapped in neither. The watchlist asks for a product read, not a threat ranking: what Anti-Cheat checks, whether its result ever reaches another person, how big it is and why it's free, and whether it shows any move toward groups, peer confirmation or real identity. Default mode. The findings section reports what the sources say; every judgment about what it means for Alt. Ego is held for the implications section. No funding round was found, so the fundraising bucket has one entry.

## Findings (sorted by bucket)

### Competitive threats
1. **T1 — No peer, group or social surface appears in any first-party source.** The homepage feature list, the App Store description (v2.30, released 2026-10-18) and the Terms of Service name no friends, groups, partners, sharing or leaderboards. The one commitment mechanic is Hard Mode (Pro), which blocks undoing check-ins, deleting habits and removing blocked apps. [1][2][3][5]
2. **T2 — Its self-chosen comparison set is app blockers.** The homepage leads with "Your apps are using you", the product is built on Apple's Screen Time API, and the vendor blog publishes a head-to-head against Opal and one sec. US App Store ratings on 2026-10-18: one sec 23,718, Habit Doom 21. [2][3][6][7]

### Fundraising data points
1. **F1 — No external funding found.** The Terms list the developer as an individual ("owned and operated by Richard Andrews Thattil… Mumbai, Maharashtra, India"), with a gmail contact address. The founder's post describes four prior apps that failed and early testing on friends and family. No source searched mentions a round, accelerator or investor. Status: no round found; bootstrapping is not confirmed. [1][4][5]

### Product / positioning insights
1. **P1 — What Anti-Cheat checks.** Same-day check-ins require a live camera capture ("no picking from your camera roll"). An on-device model scores whether the photo matches the habit. The vendor gives under 0.5 s for clear matches and "a couple of seconds" for the first check after a cold launch. The model adds about 145 MB; the iOS binary is 172,059,648 bytes. Anti-Cheat is opt-in per habit and shipped 2026-06-06. [4][2]
2. **P2 — What the vendor says Anti-Cheat does not catch.** A borderline photo opens an override screen with three options: stand by it, retake, cancel. The founder's article states a user can pass an unrelated scene (its example is a ceiling) by choosing stand by, and that standing by an inaccurate photo "will poison future check-ins" because the choice trains that habit's model. If camera permission is denied or the model is unavailable, the check-in is recorded unverified. The article does not address photos of a screen or printout, re-used scenes, or staged scenes. [4]
3. **P3 — Data path: the result stays on the device.** Site and App Store copy: "No account. No servers. No data collection." The Terms state the app "Collects usage analytics via PostHog… includes your IP address and an approximate location." The two first-party statements conflict on data collection; neither describes any channel that sends a check-in result to another user. [2][3][5]
4. **P4 — Pricing: verification sits outside the paywall.** Free tier: up to 3 habits, app blocking, streaks, Anti-Cheat. Pro: $4.99/mo, $19.99/yr (7-day trial) or $29.99 lifetime; adds unlimited habits, Hard Mode, Vacation Mode and analytics. Anti-Cheat is not in the Pro unlock list. Inference runs on the user's phone, so the vendor pays no per-check server cost (inference from P1 + P3; the vendor does not state its costs). The 07-28 sweep recorded $2.99/mo and $49.99 lifetime. AlternativeTo lists $45 lifetime and $5–25/mo; its capture date is unknown. [3][5][8][11]
5. **P5 — Scale proxies.** Founder-reported: 726 installs through May 2026, 10,762 check-ins from 205 active users, an all-time-high D7 of 26.5%. Homepage: "200,000+ Habits Completed." Google Play: 1K+ downloads (a bucket covering 1,000–4,999), updated 2026-10-16. iOS ratings pulled 2026-10-18: US 21, IN 10, GB 6, CA 6, DE 5, AU 2, total 50, US average 4.86. Product Hunt: 22 upvotes, 26 comments, #67 on the day. iOS launch 2026-02-24, so roughly 8 months in market. [2][4][9][10]
6. **P6 — Escalation tell, checked against the three named signals.** Group tier: none listed. Peer confirmation: none listed. Real-identity requirement: the app has no account system. Latest release notes (v2.30): "Ultra app locking. iPhone Duo compatible." [2][3]

## Structured data

```json
{
  "rounds": [],
  "investor_moves": [],
  "ranks": [],
  "scale_snapshot": [
    {"metric": "installs_cumulative", "value": 726, "as_of": "2026-05-31", "source": "founder blog", "independent": false},
    {"metric": "active_users", "value": 205, "as_of": "2026-05-31", "source": "founder blog", "independent": false},
    {"metric": "check_ins", "value": 10762, "as_of": "2026-05-31", "source": "founder blog", "independent": false},
    {"metric": "d7_retention_pct_all_time_high", "value": 26.5, "as_of": "2026-05-31", "source": "founder blog", "independent": false},
    {"metric": "play_downloads_bucket", "value": "1,000+", "as_of": "2026-10-18", "source": "Google Play listing"},
    {"metric": "ios_ratings_6_storefronts", "value": 50, "breakdown": {"us": 21, "in": 10, "gb": 6, "ca": 6, "de": 5, "au": 2}, "avg_us": 4.86, "as_of": "2026-10-18", "source": "iTunes lookup API"},
    {"metric": "habits_completed_claimed", "value": "200,000+", "as_of": "2026-10-18", "source": "homepage", "independent": false}
  ],
  "verification_spec": {
    "product": "Habit Doom Anti-Cheat",
    "shipped": "2026-06-06",
    "capture": "live camera only, no camera roll",
    "inference": "on-device, ~145 MB model, <0.5s typical, cold start ~2s",
    "decision": "photo-matches-habit confidence; borderline -> override (stand by / retake / cancel)",
    "learning": "stand-by trains per-user per-habit appearance (self-poisoning risk acknowledged by vendor)",
    "known_bypasses": ["stand by a mismatched photo (vendor-stated)", "camera denied / AI unavailable -> unverified check-in"],
    "unaddressed": ["photo of screen/printout", "re-used scene", "staged scene"],
    "visible_to_others": false,
    "price": "free at every tier",
    "per_check_server_cost": "none stated; inference is on-device"
  },
  "pricing_history": [
    {"as_of": "2026-07-28", "monthly": 2.99, "annual": null, "lifetime": 49.99, "source": "bugatti 07-28 sweep (habitdoom.com via search)"},
    {"as_of": "2026-10-18", "monthly": 4.99, "annual": 19.99, "lifetime": 29.99, "source": "habitdoom.com terms §7.1 + homepage"}
  ]
}
```

## Implications for Alt. Ego
- **Threat: none today.** Habit Doom is fighting Opal and one sec for the anti-doomscroll buyer (T2), and it is small: 21 US ratings against one sec's 23,718, 205 active users in May (P5). Its latest release went deeper into app locking, not toward people (P6). To add a peer layer it would have to break its own headline promise, "No account. No servers." (P3). That is a rewrite plus a repositioning, not a feature flag, so treat it as a low-probability tripwire, not a competitor.
- **Fundraising: don't pitch "a competitor already gives verification away."** An investor who checks finds a one-person app with 50 ratings (F1, P5). The honest frame is feasibility: a solo developer in Mumbai shipped live-capture photo verification on-device at zero per-check cost (P1, P4). Pitch "machine verification is commodity infrastructure; the defensible layer is human attestation."
- **Why it's free: cost structure, not subsidy.** On-device inference means each check costs the vendor nothing, and the paywall sits on habit count and commitment severity instead (P4). That is the real answer to the watchlist's loss-leader question, and it means the price of solo AI verification is zero for anyone who wants to ship it, not just Habit Doom.
- **Product, the direction this cuts: CONFIRMING for the peer-attested re-anchor.** By the vendor's own account, Anti-Cheat proves a fresh photo was taken, not that the habit was done (P2). Every bypass it names ends with one user overriding a model while nobody else watches. Peer attestation closes exactly that gap: lying to a model is free, lying to people who know you costs status. The 07-28 conclusion stands. Alt. Ego can't charge for "AI checks your photo." It can charge for "people saw it and vouched."
- **Product, borrow:** live-capture-only (no camera roll) plus an on-device confidence score, as a free pre-filter before a proof reaches the group. It strips junk proofs at zero marginal cost.
- **Product, reject:** never let the submitter's override train the verifier. Habit Doom says in writing that it poisons the model (P2). In Alt. Ego the override belongs to the peers.

## Where I'm uncertain
- Every scale number is founder-reported (726 / 205 / D7 26.5%, as of May) or a coarse proxy (Play bucket, ratings counts). Ratings undercount users. No third-party download estimate (Sensor Tower, Appfigures) was available. A Wayback check of the founder's historical claims (les-00001) was not run and is the obvious next test of 726 / 205.
- The privacy conflict (P3) is first-party copy against first-party Terms. The App Store privacy nutrition label was not read directly.
- What the model matches against (zero-shot on the habit name, or a per-habit learned reference) is only implied by "trains the AI on that habit's appearance." No architecture is disclosed.
- "No social layer" is absence of evidence as of 2026-10-18 (VERIFY 2).

## Next pass
- **Falsifiable follow-up, 2026-11-18:** re-pull iTunes US ratings for id 6757255783 and the Play bucket. Re-open if US ratings pass 200, Play reaches 10K+, or any release note or homepage string mentions friends, partners, groups or sharing. If none of those, retire Habit Doom from the radar.
- Schema: this brief adds `scale_snapshot`, `verification_spec` and `pricing_history`. If the FineStreak deep map (#4) fits the same shape, promote `verification_spec` to a standing key.

## Sources

Accessed 2026-10-18. Tiers: **primary** (company site/terms, store listing, founder post), **trade**, **scraped** (third-party aggregator).

1. **Habit Doom Terms of Service.** https://habitdoom.com/terms — ownership (Richard Andrews Thattil, Mumbai), PostHog analytics incl. IP + approximate location, §7.1 pricing, third-party services list. Tier: primary.
2. **App Store lookup, id 6757255783 (US/GB/IN/CA/AU/DE).** https://itunes.apple.com/lookup?id=6757255783 — ratings per storefront, v2.30 released 2026-10-18, first release 2026-02-24, size 172,059,648 bytes, full description and release notes. Tier: primary.
3. **Habit Doom homepage.** https://habitdoom.com/ — feature list, free vs Pro, platforms, "200,000+ Habits Completed", 4.8 iOS / 4.9 Play claims, launch-directory badges. Tier: primary.
4. **"The Habit Tracker You Can't Lie To" (2026-06-06) and "4 Failed iPhone Apps. Then One Finally Worked."** https://habitdoom.com/blog/habit-tracker-you-cant-cheat · https://habitdoom.com/blog/growth-mindset-habits — Anti-Cheat mechanics, latency, model size, override and bypass statements; 726 installs / 205 active / D7 26.5% through May 2026. Tier: primary (founder).
5. **"How Habit Doom Works."** https://habitdoom.com/blog/how-habit-doom-works — Screen Time API basis, no account, current pricing, no ads. Tier: primary.
6. **"Habit Doom vs Opal vs One Sec."** https://habitdoom.com/blog/habit-doom-vs-opal-vs-one-sec — self-chosen comparison set. Tier: primary (title only; not read in full).
7. **App Store search "habit doom" (US).** https://itunes.apple.com/search?term=habit+doom&entity=software&country=us — one sec at 23,718 ratings as a category reference. Tier: primary.
8. **AlternativeTo — Habit Doom.** https://alternativeto.net/software/habit-doom/about/ — conflicting $45 / $5–25 pricing, capture date unknown. Tier: scraped.
9. **Google Play — com.unmanagedboy.habitdoom.** https://play.google.com/store/apps/details?id=com.unmanagedboy.habitdoom — 1K+ downloads, updated 2026-10-16, in-app purchases. Tier: primary.
10. **hunted.space — Habit Doom (Product Hunt mirror).** https://www.hunted.space/product/habit-doom — 22 upvotes, 26 comments, #67 daily. Tier: scraped (via search summary; not read in full).
11. **Internal:** `JARVIS/wiki/raw/agents/bugatti/2026-07-28-verification-layer-cohort-sweep.md` — prior pricing record and the "verification to zero" claim this brief re-scopes.

### Triangulation notes
- **Anti-Cheat is free at every tier:** homepage [3], Terms §7 (not in the Pro unlock list) [1] and vendor article [4] agree. All three are first-party, so they confirm the vendor's claim, not an independent observation.
- **No social layer:** homepage [3], App Store description [2] and Terms [1] agree. Three first-party surfaces, none independent.
- **Scale:** founder's 726 installs (May) and Play 1K+ (Oct, Android only) are directionally consistent but not independent. Ratings counts [2] are a separate axis. Per les-00002, the iOS ratings are one upstream figure per storefront, not six confirmations.
- **Pricing:** current Terms [1] and homepage [3] agree on $4.99 / $19.99 / $29.99. They differ from the 07-28 record [11] and AlternativeTo [8]. The Terms are taken as the current record.
