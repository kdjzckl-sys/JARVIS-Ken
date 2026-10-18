---
agent: bugatti
query: Map the current state of Habit Doom (Anti-Cheat) in the consumer AI / persona / gamified self-dev / creator-monetization landscape (watchlist #3, maybach 2026-08-16 / 2026-09-13)
date: 2026-10-18
mode: default
scope: Single company, product read. Habit Doom (Richard Andrews Thattil, Mumbai; iOS id 6757255783, Android com.unmanagedboy.habitdoom). Four questions from the watchlist entry: what Anti-Cheat checks and can't check; whether verification ever reaches another human; scale and why it's free; escalation tell (group tier, peer confirmation, real identity).
top_finding: Anti-Cheat is free, on-device, solo-only and architecturally walled from any peer layer (no account, no server). It ships from a one-person app with about 1K installs, so it proves free machine verification is FEASIBLE, not that the market has priced it to zero. Its own docs admit a determined user passes a mismatched photo by "standing by" it. Net: CONFIRMING evidence for the peer-attested re-anchor. Scale is a proxy (founder-reported installs + ratings counts), not a measured user base.
---

VERIFY: (1) "726 installs through May 2026, 205 active users, D7 26.5%" is founder-reported, single source (habitdoom.com/blog/growth-mindset-habits). (2) "No social/peer layer" is absence-of-evidence across the site, App Store description and terms; it could ship in any release.

# Habit Doom (Anti-Cheat): deep map

## Restate
Habit Doom has been cited in two briefs as the thing that took habit verification to $0 (bugatti 2026-07-28 cohort sweep, ferrari 2026-08-03 brotherhood decode) and deep-mapped in neither. The watchlist asks for a product read, not a threat ranking: what Anti-Cheat actually checks, whether its result ever reaches another person, how big it is and why it's free, and whether it shows any move toward groups, peer confirmation or real identity. Default mode (findings + Alt. Ego implications). Scope is the single company. No funding round was found, so the fundraising bucket is thin by nature.

## Findings (sorted by bucket)

### Competitive threats
1. **T1 — No peer, group or social surface exists anywhere in the product.** The homepage feature list, the App Store description (v2.30, 2026-10-18) and the Terms of Service name no friends, groups, partners, sharing or leaderboards. The only "accountability" mechanic is Hard Mode, where you can't undo check-ins, delete habits or remove blocked apps. [1][2][3][5]
2. **T2 — Its competitive frame is app blockers, not identity or self-development.** It sells itself on screen-time addiction ("Your apps are using you"), uses Apple's Screen Time API and publishes head-to-heads against Opal and one sec. one sec has 23,718 US ratings; Habit Doom has 21. [2][3][6][7]

### Fundraising data points
1. **F1 — No external funding found.** The developer is an individual ("owned and operated by Richard Andrews Thattil… Mumbai, Maharashtra, India"; contact is a gmail address). The founder post describes four failed apps before this one and testing on friends and family. None of the sources searched mentions a round, accelerator or investor. That means no round was found, not that bootstrapping is confirmed. [1][4][5]

### Product / positioning insights
1. **P1 — What Anti-Cheat checks.** Same-day check-ins require a live camera capture ("no picking from your camera roll"), and an on-device model judges whether the photo matches the habit. Clear matches take under half a second; the first check after a cold launch takes "a couple of seconds" while the model warms up. The model adds about 145 MB, and the iOS binary is 172,059,648 bytes. It is opt-in per habit and was shipped 2026-06-06. [4][2]
2. **P2 — What Anti-Cheat cannot check, by its own account.** A borderline photo goes to an override screen with three choices: stand by it, retake, or cancel. The founder's article says a determined user can pass an unrelated scene (example given: a ceiling) by standing by it, and that standing by an inaccurate photo "will poison future check-ins" because it trains the per-habit model for that user. If camera permission is denied or the AI is unavailable, the check-in goes through unverified. The article says nothing about photos of a screen or printout, re-used scenes or staged scenes. Anti-Cheat proves a fresh photo was taken, not that the habit was done. [4]
3. **P3 — Verification is solo by design: the result never leaves the device.** The site and App Store copy say: "No account. No servers. No data collection." Anything that could be shown to another person would first need an account and a server, which would reverse the product's main privacy promise. One conflict: the Terms say the app "Collects usage analytics via PostHog… includes your IP address and an approximate location", which contradicts "No data collection". [2][3][5]
4. **P4 — Free because marginal cost is about zero, not because it's a loss leader.** Inference runs on the user's phone, so each verification costs the developer nothing. The cost is one fixed piece of engineering plus 145 MB of app size (inference). Free gets you up to 3 habits, app blocking, streaks and Anti-Cheat. Pro is $4.99/mo, $19.99/yr (7-day trial) or $29.99 lifetime and adds unlimited habits, Hard Mode, Vacation Mode and analytics. The paywall sits on habit count and commitment severity, never on verification. **Prices have moved since the 07-28 sweep, which recorded $2.99/mo or $49.99 lifetime.** AlternativeTo shows a third set ($45 lifetime, $5–25/mo), which is probably stale. [3][5][8]
5. **P5 — Scale is tiny on every proxy available.** Founder-reported: 726 installs through May 2026, 10,762 check-ins from 205 active users, all-time-high D7 of 26.5%. Homepage: "200,000+ Habits Completed." Google Play: 1K+ downloads, updated 2026-10-16. iOS ratings pulled 2026-10-18 by storefront: US 21, IN 10, GB 6, CA 6, DE 5, AU 2, so 50 across six storefronts. Product Hunt: 22 upvotes, #67 for the day. Launch was 2026-02-24 (iOS), so it is about 8 months old. [2][4][9][10]
6. **P6 — The escalation tell is negative on all three axes.** There is no group tier and no peer confirmation, and real identity is the opposite of the design (no account at all). The latest release notes ("Ultra app locking. iPhone Duo compatible.") point further into blocking, not toward social features. [2][3]

## Structured data

```json
{
  "rounds": [],
  "investor_moves": [],
  "ranks": [],
  "scale_snapshot": [
    {"metric": "installs_cumulative", "value": 726, "as_of": "2026-05-31", "source": "founder blog", "independent": false},
    {"metric": "active_users", "value": 205, "as_of": "2026-05-31", "source": "founder blog", "independent": false},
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
    "learning": "stand-by trains per-user per-habit appearance (self-poisoning risk acknowledged)",
    "known_bypasses": ["stand by a mismatched photo (vendor-admitted)", "camera denied / AI unavailable -> unverified check-in"],
    "unaddressed": ["photo of screen/printout", "re-used scene", "staged scene"],
    "visible_to_others": false,
    "price": "free at every tier",
    "marginal_cost_to_vendor": "~0 (inference)"
  },
  "pricing_history": [
    {"as_of": "2026-07-28", "monthly": 2.99, "annual": null, "lifetime": 49.99, "source": "bugatti 07-28 sweep (habitdoom.com via search)"},
    {"as_of": "2026-10-18", "monthly": 4.99, "annual": 19.99, "lifetime": 29.99, "source": "habitdoom.com terms §7.1 + homepage"}
  ]
}
```

## Implications for Alt. Ego
- **Threat:** None today (T1, T2, P6). Habit Doom competes for the anti-doomscroll buyer against Opal and one sec. Adding a peer layer would mean breaking its own "no account, no server" promise (P3). (inference) The cost of a pivot is a rewrite plus repositioning, not a feature flag, so this is a low-probability tripwire.
- **Fundraising:** "AI verification is free now" is a feasibility argument, not a market-price argument (P4, P5). A solo developer shipped it at about 1K installs. Pitch it as "machine verification is commodity infrastructure; the defensible layer is human attestation," not as "a competitor already gives this away." An investor who checks will find a 50-rating app.
- **Product (the direction this cuts): CONFIRMING for the peer-attested re-anchor.** Habit Doom's verification is free and solo-only, and by its maker's own admission it proves capture, not completion (P2). Every bypass it names ends in a single user overriding a model with no other person watching. That is exactly the gap peer attestation fills: lying to a model costs nothing, while lying to people who know you costs status. The 07-28 conclusion that Alt. Ego can't charge for "AI checks your photo" holds. What Alt. Ego can charge for is "people saw it and vouched."
- **Product, borrow:** Use live-capture-only (no camera roll) and a confidence score as a cheap pre-filter before a proof reaches peers. It cuts junk sent to the group at no marginal cost if run on-device. (inference)
- **Product, reject:** Don't let the user's own override train the verifier. Habit Doom admits it poisons the model. Inside Alt. Ego the override belongs to the peers, not the submitter.

## Where I'm uncertain
- Every scale number is either founder-reported (726 / 205 / D7 26.5%, as of May) or a coarse proxy (Play bucket, ratings counts). Ratings undercount users, and the 1K+ Play bucket covers anything from 1,000 to 4,999. No third-party download estimate (Sensor Tower, Appfigures) was available. I didn't run a Wayback check of the founder's own historical claims (les-00001), which is the obvious next test of the 726/205 figure.
- The privacy conflict (P3) comes from first-party copy against first-party Terms. I didn't read the App Store privacy nutrition label directly. The "zero collected data" label claim comes from the vendor article, single source.
- What the model matches against (zero-shot on the habit name, or a per-habit learned reference) is only implied by "trains the AI on that habit's appearance." No model or architecture is disclosed.
- "No social layer" is absence of evidence as of 2026-10-18 (VERIFY 2).

## Next pass
- **Falsifiable follow-up, 2026-11-18:** re-pull iTunes US ratings for id 6757255783 and the Play bucket. Re-open this entry if US ratings pass 200, Play reaches 10K+, or any release note or homepage string mentions friends, partners, groups or sharing. Without one of those, retire Habit Doom from the radar for good.
- Schema: this brief adds `scale_snapshot`, `verification_spec` and `pricing_history`. If the next verification-layer comp (FineStreak, #4 on the queue) uses the same shape, promote `verification_spec` to a standing key.

## Sources

Accessed 2026-10-18. Tiers: **primary** (company site/terms, store listing, founder post), **trade**, **scraped** (third-party aggregator).

1. **Habit Doom Terms of Service.** https://habitdoom.com/terms — ownership (Richard Andrews Thattil, Mumbai), PostHog analytics incl. IP + approximate location, §7.1 pricing, third-party services list. Tier: primary.
2. **App Store lookup, id 6757255783 (US/GB/IN/CA/AU/DE).** https://itunes.apple.com/lookup?id=6757255783 — ratings per storefront, v2.30 released 2026-10-18, first release 2026-02-24, size 172,059,648 bytes, full description and release notes. Tier: primary.
3. **Habit Doom homepage.** https://habitdoom.com/ — feature list, free vs Pro, platforms, "200,000+ Habits Completed", 4.8 iOS / 4.9 Play claims, launch-directory badges. Tier: primary.
4. **"The Habit Tracker You Can't Lie To" (2026-06-06) and "4 Failed iPhone Apps. Then One Finally Worked."** https://habitdoom.com/blog/habit-tracker-you-cant-cheat · https://habitdoom.com/blog/growth-mindset-habits — Anti-Cheat mechanics, latency, model size, override and bypass admissions; 726 installs / 205 active / D7 26.5% through May 2026. Tier: primary (founder).
5. **"How Habit Doom Works."** https://habitdoom.com/blog/how-habit-doom-works — Screen Time API basis, no account, current pricing, no ads. Tier: primary.
6. **"Habit Doom vs Opal vs One Sec."** https://habitdoom.com/blog/habit-doom-vs-opal-vs-one-sec — self-chosen competitive set. Tier: primary (title only; not read in full).
7. **App Store search "habit doom" (US).** https://itunes.apple.com/search?term=habit+doom&entity=software&country=us — one sec at 23,718 ratings as a category reference. Tier: primary.
8. **AlternativeTo — Habit Doom.** https://alternativeto.net/software/habit-doom/about/ — conflicting $45 / $5–25 pricing (likely stale). Tier: scraped.
9. **Google Play — com.unmanagedboy.habitdoom.** https://play.google.com/store/apps/details?id=com.unmanagedboy.habitdoom — 1K+ downloads, updated 2026-10-16, in-app purchases. Tier: primary.
10. **hunted.space — Habit Doom (Product Hunt mirror).** https://www.hunted.space/product/habit-doom — 22 upvotes, 26 comments, #67 daily. Tier: scraped (via search summary; not read in full).
11. **Internal:** `JARVIS/wiki/raw/agents/bugatti/2026-07-28-verification-layer-cohort-sweep.md` — prior pricing record and the "verification to zero" claim this brief re-scopes.

### Triangulation notes
- **Anti-Cheat is free at every tier:** confirmed across homepage [3], Terms §7 (verification isn't in the Pro unlock list) [1], and the vendor article [4]. These are all first-party, so they agree on the vendor's claim, not on independent observation.
- **No social layer:** consistent across homepage [3], App Store description [2] and Terms [1]. Three first-party surfaces, none independent.
- **Scale:** the founder's 726 installs (May) and the Play 1K+ bucket (Oct) are directionally consistent but not independent. The Play bucket covers Android only. Ratings counts [2] are a separate axis and agree that it's tiny. Per les-00002, the iOS ratings are one upstream figure per storefront, not six independent confirmations.
- **Pricing:** current Terms [1] and homepage [3] agree on $4.99 / $19.99 / $29.99. They disagree with the 07-28 record and with AlternativeTo [8]. Read: prices have changed, and the Terms are the current record.
