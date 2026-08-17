---
agent: bugatti
query: Map the current state of proov (tryproov.com) — confirm it exists from a second independent primary source, identify who is behind it, its scale, and exactly how the group vote works; downgrade the 2026-07-28 finding if it cannot be re-sourced.
date: 2026-08-12
mode: default
scope: Single company (proov / tryproov.com) — existence verification, operator identity, funding state, scale signals, exact group-vote mechanic, and the two escalation tells (real-identity requirement; stake routed to the GROUP). Delta run against the 2026-07-28 verification-layer cohort sweep.
top_finding: proov EXISTS but is NOT a product — it is a 10-week-old single-page Vercel marketing site with one API route (/api/waitlist), run by one private German individual (Leopold Weise, mail-drop address, gmail, no company, no VAT ID), with no app on any store, a 6-member Discord, a TikTok account that does not exist, and a hero "product screenshot" that is a Strava screenshot with a mockup overlay composited on top. DOWNGRADE from "sharpest single threat" to pre-product solo landing page. Peer attestation at scale remains VACANT — the 07-29 positioning re-anchor survives the falsification test.
---

VERIFY: (1) "No proov habit/accountability app exists on the Apple App Store or Google Play as of 2026-08-12" — an absence claim that downgrades the board's top-ranked threat. (2) "proov's operator is a single private individual (Leopold Weise, Dietmannsried DE) with no registered company, no VAT ID, and no funding record" — a named-entity claim. (3) "proov's designed quorum is 2 approvals from a self-selected friend group, with no stake and no identity requirement" — the mechanic claim that determines whether the wedge is contested.

# proov (tryproov.com) — Teardown, Downgrade, and the Wedge That Held

## Restate

The board carried proov as the sharpest single competitive threat to Alt. Ego on the strength of one source: its own landing page, which describes peer-attested group voting on every proof with streaks counting only after group confirmation — Brotherhood's exact mechanic. That is the worst possible state for a threat to sit in: exact-mechanic overlap, single-sourced, unfalsified. The entire 2026-07-29 positioning re-anchor (verified → PEER-ATTESTED) rests on peer attestation at scale still being vacant, and proov was the one data point that could falsify it. This run's job, in priority order: (1) re-source proov from a second independent primary, or downgrade it; (2) if real, establish who is behind it, whether it is funded, its scale, and exactly how the group vote resolves; (3) check the two escalation tells — a real-identity requirement, and any stake or consequence routed to the GROUP rather than the platform. Scope is one company. Mode is **default** — findings plus Alt. Ego implications, per the dispatch.

**Headline:** proov is real in the narrow sense that a website, a legally-binding German Impressum, and a named human being all exist. It is not real in any sense that matters competitively. Every independent surface I could reach returns a floor value: zero apps in either store, zero archive snapshots, zero press, zero funding records, zero Product Hunt launch, a six-person Discord, and a TikTok handle its own footer links to that does not exist. Its GDPR privacy policy — a legally binding disclosure under German law — names exactly two data processors (Resend for email, Vercel for hosting) and states that the only personal data collected is an email address. A private beta with users uploading photos and casting votes cannot exist behind that disclosure. And its hero product screenshot is a **Strava run-detail screen with a translucent proov UI composited on top**. This is a designed landing page for an unbuilt app, ~10 weeks old, built by one person.

The finding is a clean negative and it is the valuable kind. Peer attestation at scale is still vacant. The re-anchor holds. But the teardown also handed over the one thing the 07-28 sweep could not get: **the actual mechanic spec**, extracted verbatim from proov's own JavaScript bundle and hero image. That spec is worth more to Alt. Ego than the threat ever was.

---

## Findings (sorted by bucket)

### Competitive threats

1. **DOWNGRADE — proov has no product. It is one Next.js page on Vercel with a single API route.** The compiled page bundle contains exactly one network call in the entire application: `fetch("/api/waitlist", {method:"POST"})`. Scans for Supabase, Firebase, RevenueCat, Stripe, S3, Cloudinary, Expo, Sentry, PostHog, Amplitude and Mixpanel return **zero hits each**. `app.tryproov.com`, `api.tryproov.com` and `beta.tryproov.com` do not resolve. The apex resolves to a single Vercel IP (216.198.79.1). There is no client, no backend, no auth, no storage, no payments, and no analytics — only an email-capture form. [refs 1,4,6]

2. **No app exists on either store.** The Apple iTunes Search API returns 21 results for "proov" across all US software; **none is a habit, accountability, or social-verification app.** The closest name matches are MFB Fertility's *Proov Fertility & Menopause* (Health & Fitness, released 2021-07-03), *Proove* (Shenzhen Anyway Technology, Music), *Inspector de Seguros Alianza* (publisher "Proov Group"), and *ToProovIt* (TOPROOVIT, LLC). On Google Play, `com.tryproov` returns **404**; `com.proov` returns 200 and is the unrelated MFB Fertility app. No TestFlight link, App Store badge, or Play badge appears anywhere in the site's HTML or bundle. [refs 4,8,10]

3. **The GDPR disclosure is the hardest single piece of counter-evidence, and it forecloses a live photo beta.** proov's privacy policy (last updated June 2026, German controller, GDPR-governed) states the only personal data collected is **"your email address"** via the waitlist form, names exactly two processors — **Resend Inc.** (email delivery) and **Vercel Inc.** (hosting) — and explicitly declares no automated decision-making or profiling. Under Art. 13/30 a controller running a beta in which users upload photographs of themselves and third parties vote on them would have to disclose a storage processor and a far broader data category. It discloses neither. `(inference)` The "private beta" language is aspirational marketing, not a description of a running cohort. [ref 3]

4. **Scale is at the floor on every independently measurable surface.** The Discord invite in proov's own footer resolves via Discord's API to a guild named **"PEEKABOO"** — not proov — with `approximate_member_count: 6` and `approximate_presence_count: 2`, and a message-activity histogram that is zero in 167 of 168 bins. The **TikTok account its footer links to (@tryproovapp) does not exist** — the profile returns "Couldn't find this account." The Wayback Machine holds **zero snapshots** of tryproov.com at any timestamp. There is no Product Hunt launch (the only Product Hunt "Proov" is an unrelated B2B pilot-as-a-service platform), no Hacker News or Reddit discussion, and no press coverage of any kind. The Instagram account could not be resolved either way behind Instagram's login wall — `(unverified)`. [refs 1,7,9,11,13]

5. **The whole thing is ~10 weeks old and the timeline is tightly clustered.** Verisign RDAP: `tryproov.com` registered **2026-03-08**, one-year term expiring 2027-03-08, Namecheap nameservers, last changed **2026-06-02T16:31:48Z**. Discord snowflake decoding puts the PEEKABOO guild's creation at **2026-06-02T17:08:48Z** and the invite at **2026-06-02T17:21:34Z** — DNS change, server creation, and invite generation all inside a 50-minute window on the same day. That is the launch. The site has been live approximately ten weeks. [refs 6,7]

6. **The residual threat is not proov — it is that the mechanic is independently occurring to multiple builders.** A completely separate `Proov` exists on GitHub (`MarvyNwaokobia/Proov`, last updated 2026-06-21): "a habit-tracking and personal accountability dApp built on Celo... log activities with AI verification, and build daily streaks. **Friends connect to form accountability circles.** Every action fires an onchain transaction — the proof is permanent and verifiable." Same name, same core idea, different builder, different stack, no connection to tryproov. Two unrelated people independently landed on the identical name *and* the identical group-attestation concept within weeks of each other. The idea is in the air; the execution is not. [ref 15]

7. **The name is already taken, three times over, by better-established parties.** MFB Fertility's Proov has held an App Store listing since 2021-07-03 and dominates every organic search result for the term. A separate B2B "prooV" (pilot-as-a-service) carries Tracxn and PitchBook profiles. `Proove`, `Proov Group` and `TOPROOVIT, LLC` also hold App Store real estate. Any consumer product launching as "proov" inherits a discoverability and trademark problem it cannot outspend. [refs 8,13,17]

### Fundraising data points

1. **proov is not funded and, in its current legal form, cannot be.** The Impressum — a legally mandated disclosure under German §5 DDG — names **Leopold Weise**, at `c/o MDC#814, Welserstraße 3, 87463 Dietmannsried, Germany`, contact `leoweise003@gmail.com`, `+49 1590 1800957`. It states **no VAT ID and no commercial register number**. German law requires both to be published *if they exist*; their absence is affirmative evidence that no registered company (no GmbH, no UG, no Handelsregister entry) stands behind proov. This is a private individual operating a website. There is no cap table to invest in. [ref 2]

2. **The disclosed address is a mail-drop, which caps how much the identity tells you.** `Welserstraße 3, 87463 Dietmannsried` with a `c/o MDC#<number>` suffix is MDC Management, a German Impressum-address service used by hundreds of solo freelancers and small e-commerce operators — the same address and format appears in the imprints of unrelated businesses (Hoodevi #—, RevGlow, and others, each with a different customer number). Weise is customer **#814**. This is the standard privacy shield for a German solo indie developer, not a company address. [refs 2,14]

3. **No funding record exists under any search.** Tracxn and PitchBook return profiles only for the unrelated `prooV` (B2B) and `Proov.ai`. There is no seed, pre-seed, angel, accelerator, or grant record for the habit app or for Leopold Weise. The founder's own GitHub account (`leopoldweise`, created 2023-12-02) has **0 public repositories** and links to a personal domain (`leopold-weise.tech`) that **no longer resolves (NXDOMAIN)**. [refs 12,16]

4. **The 07-28 "provable-group-status fundraising watch" stays EMPTY, and gets emptier.** proov was the only entry in that watch that looked like it might convert into a funded peer-attestation competitor. It is a hobby project. As of 2026-08-12 there is still **no venture round anywhere that has landed specifically on a peer-attested or verified group-accountability mechanic** — the closest remains Forfeit/Overlord (YC W23, ~$500K pre-seed, 2023 vintage, no follow-on). [refs 2,3,16 + prior brief 2026-07-28]

### Product / positioning insights

1. **The quorum is disclosed, and it is 2 — with a floor of one verifier.** The hero image renders a pill reading **"2 to confirm"** over the proof card. The FAQ, extracted verbatim from the page bundle, sets the floor: *"A group can be as small as two people. The whole point is that someone other than you verifies your proof. That's what makes it work. **Invite one friend and you're set.**"* So the designed mechanic is a 2-approval quorum where the minimum viable group is you plus one friend — meaning a single friendly verifier can carry every proof you ever post. [refs 4,5]

2. **The group is explicitly, deliberately stackable — there is no anti-collusion design at all.** proov's entire distribution model is "bring your crew" (*"we'll bring you and your group in early"*, *"a spot for your crew"*). Verifiers are self-selected friends, invited by the person being verified, with no independence requirement, no random assignment, no rotation, no reputation weighting, and no cost to approving. `(inference)` The mechanic is peer attestation in form and mutual-backscratching in equilibrium: the same failure mode the 07-28 sweep flagged as verification fatigue, arriving from the opposite direction — not "nobody wants to reject a friend," but "everybody approves everybody by default."

3. **Split votes and the third verb are undefined — and the third verb is the most interesting thing on the site.** The vote is three-way: **approve / question / reject** (rendered in the mockup as ✓ / ? / ✕). Nothing on the site, in the FAQ, or in the bundle defines what "question" *does*, how a split resolves, whether there is a time limit, or whether the poster can respond. But the design instinct is sharp: a **non-binary middle option that lets a group member push back without the social cost of rejecting a friend.** That is a real answer to the fatigue problem, and it is unbuilt everywhere else in the cohort. Borrow the verb, then actually specify the resolution rule proov never wrote down.

4. **ESCALATION TELL #1 — real identity: NOT FIRED.** The only personal data collected is an email address. No ID check, no phone number, no age gate, no real-name requirement, and no age-verification language anywhere on the site or in the policy. proov has no identity layer. [ref 3]

5. **ESCALATION TELL #2 — stake routed to the group: NOT FIRED, and it is not even contemplated.** The rejected/missed-proof consequence is disclosed verbatim: *"Your streak resets, and your group sees it. Everyone keeps their own streak, so it's your progress on the line, in front of the people who'll notice."* The consequence is **100% reputational and 100% individual**. There is no money, no forfeit, no pot, no group-routed stake, no shared penalty, and no group-level score. A rejected proof costs the user exactly one day of streak plus the visibility of that reset. **The mechanic the 07-28 sweep named unbuilt across the entire cohort is still unbuilt — including by the one company whose whole premise sits closest to it.** [ref 4]

6. **The hero "product screenshot" is a Strava screen with a mockup pasted on it — and that is a positioning tell, not just a credibility one.** At full resolution the background is unmistakably Strava's run-detail view: orange "Run" header, share glyph, truncated activity title, route polyline, and the stat grid *Distance 5.00 km / Avg Pace 8:15 /km / Moving Time 41:16 / Elevation Gain 61 m / Calories 498 Cal / Max Elevation 228 m*. Composited over it: the "2 to confirm" pill, a card reading *"kai did 5km run · gym bros · 17:10"*, three circular vote buttons, and a three-tab bottom nav (**home / feed / groups**). Two readings, both useful. Credibility: this is a designer's comp, not a running build. Positioning: the proof being voted on is **an already sensor-verified Strava activity** — peer attestation stacked *on top of* machine verification, not instead of it. Note also the internal inconsistency: the copy says "snap a photo of you doing the habit," the hero shows a GPS-tracked run. [ref 5]

7. **The copy is the sharpest articulation of the peer-attestation wedge found in any sweep to date, and it is free to study.** Three lines carry it: **"Habits, verified by your friends."** / **"No self check-ins"** / *"Self check-ins don't count here. Someone else has to confirm it."* And the differentiation FAQ: *"Most habit apps let you check a box yourself. Proov doesn't. Every habit needs a photo proof that your friends have to approve. **No verification, no streak.**"* Whatever else is absent, the naming and framing work is done well, in plain language, with no jargon and no "AI." [refs 1,4]

---

## Structured data

```json
{
  "rounds": [],
  "investor_moves": [],
  "ranks": [],
  "company_teardown": {
    "company": "proov",
    "url": "https://www.tryproov.com/",
    "existence_verdict": "EXISTS AS A WEBSITE ONLY — pre-product",
    "prior_threat_rank": "sharpest single threat on the board (watchlist 2026-07-29)",
    "new_threat_rank": "DOWNGRADED — pre-product solo landing page; monitor, do not prioritize",
    "operator_name": "Leopold Weise",
    "operator_type": "private individual / sole trader (no registered company)",
    "operator_address": "c/o MDC#814, Welserstrasse 3, 87463 Dietmannsried, Germany (mail-drop service)",
    "operator_email": "leoweise003@gmail.com",
    "operator_phone": "+49 1590 1800957",
    "vat_id": null,
    "commercial_register_number": null,
    "team_size_estimate": 1,
    "team_size_confidence": "inference — no team page, no co-founder named, sole natural person on the legally binding Impressum",
    "funded": false,
    "funding_records_found": 0,
    "domain_registered": "2026-03-08",
    "domain_expires": "2027-03-08",
    "domain_last_changed": "2026-06-02",
    "site_live_since_estimate": "2026-06-02",
    "age_weeks_at_run": 10,
    "privacy_policy_last_updated": "2026-06",
    "data_collected": ["email address"],
    "disclosed_processors": ["Resend Inc. (email)", "Vercel Inc. (hosting)"],
    "storage_or_media_processor_disclosed": false,
    "app_store_listing": null,
    "play_store_listing": null,
    "testflight_link": false,
    "app_subdomains_resolving": 0,
    "api_endpoints_in_bundle": ["/api/waitlist"],
    "third_party_sdks_detected": [],
    "hero_screenshot_is_mockup": true,
    "hero_screenshot_base_image": "Strava run-detail screen (Distance 5.00 km / Avg Pace 8:15 per km / Moving Time 41:16 / Elevation Gain 61 m / Calories 498 / Max Elevation 228 m)",
    "pricing_disclosed": false,
    "launch_date_disclosed": false,
    "launch_language_verbatim": "We're in active development and onboarding early groups now."
  },
  "scale_signals": [
    {"surface": "Discord (linked in official footer)", "metric": "approximate_member_count", "value": 6, "note": "guild is named PEEKABOO, not proov; presence 2; message-activity histogram zero in 167 of 168 bins; guild created 2026-06-02T17:08:48Z", "date": "2026-08-12", "tier": "primary (Discord API)"},
    {"surface": "TikTok @tryproovapp (linked in official footer)", "metric": "account_exists", "value": false, "note": "profile returns 'Couldn't find this account'", "date": "2026-08-12", "tier": "primary"},
    {"surface": "Instagram @tryproovapp", "metric": "followers", "value": null, "note": "UNVERIFIED — login-walled, could not resolve existence or count either way", "date": "2026-08-12", "tier": "primary (blocked)"},
    {"surface": "Wayback Machine", "metric": "snapshots", "value": 0, "note": "no archived capture at any timestamp — consistent with negligible inbound attention", "date": "2026-08-12", "tier": "primary"},
    {"surface": "Apple App Store (iTunes Search API)", "metric": "matching_habit_apps", "value": 0, "note": "21 results for 'proov', none a habit/accountability/social app", "date": "2026-08-12", "tier": "primary"},
    {"surface": "Google Play", "metric": "matching_habit_apps", "value": 0, "note": "com.tryproov returns 404", "date": "2026-08-12", "tier": "primary"},
    {"surface": "Product Hunt", "metric": "launches", "value": 0, "note": "only 'Proov' on PH is an unrelated B2B pilot-as-a-service platform", "date": "2026-08-12", "tier": "scraped"},
    {"surface": "Press / funding databases", "metric": "articles_or_rounds", "value": 0, "note": "Tracxn + PitchBook hits are unrelated companies (prooV B2B, Proov.ai)", "date": "2026-08-12", "tier": "scraped"},
    {"surface": "GitHub (leopoldweise)", "metric": "public_repos", "value": 0, "note": "account created 2023-12-02, 1 follower, linked personal site leopold-weise.tech is NXDOMAIN", "date": "2026-08-12", "tier": "primary"}
  ],
  "mechanic_spec": {
    "source": "tryproov.com landing copy, FAQ extracted verbatim from page bundle, and hero mockup",
    "verification_type": "peer attestation (human group vote) on a user-submitted photo proof",
    "vote_options": ["approve", "question", "reject"],
    "quorum_required": 2,
    "quorum_evidence": "'2 to confirm' pill rendered in the hero product mockup",
    "minimum_group_size": 2,
    "minimum_verifiers_in_practice": 1,
    "group_composition": "self-selected friends, invited by the user being verified",
    "verifier_independence_requirement": false,
    "anti_collusion_mechanism": null,
    "stackable_with_friends": true,
    "split_vote_resolution": "UNDEFINED — not published anywhere on the site or in the bundle",
    "question_verb_semantics": "UNDEFINED — third option exists in UI and copy, behaviour never specified",
    "vote_time_limit": null,
    "poster_right_of_reply": null,
    "cost_of_a_rejected_or_missed_proof": "streak resets and the group sees it — reputational only",
    "financial_stake": false,
    "stake_routed_to_group": false,
    "group_level_score_or_shared_penalty": false,
    "real_identity_requirement": false,
    "age_gate": false,
    "streak_ownership": "individual — 'everyone keeps their own streak'",
    "verbatim_faq": {
      "different_from_other_habit_apps": "Most habit apps let you check a box yourself. Proov doesn't. Every habit needs a photo proof that your friends have to approve. No verification, no streak.",
      "no_friends_yet": "A group can be as small as two people. The whole point is that someone other than you verifies your proof. That's what makes it work. Invite one friend and you're set.",
      "valid_proof": "A photo of you doing the thing. Your friends vote on whether it counts: approve, question, or reject. Simple, honest, and hard to fake.",
      "miss_a_day": "Your streak resets, and your group sees it. Everyone keeps their own streak, so it's your progress on the line, in front of the people who'll notice.",
      "launching": "We're in active development and onboarding early groups now. Join the waitlist and we'll reach out as soon as there's a spot for your crew."
    }
  },
  "escalation_tells": [
    {"tell": "real-identity requirement", "fired": false, "evidence": "privacy policy collects email address only; no ID, phone, real name, or age gate anywhere"},
    {"tell": "stake or consequence routed to the GROUP rather than the platform", "fired": false, "evidence": "consequence is streak reset + group visibility; no money, no pot, no shared penalty, no group score"},
    {"tell": "shipped app on a public store", "fired": false, "evidence": "zero listings on Apple App Store or Google Play; no TestFlight link"}
  ],
  "name_collisions": [
    {"name": "Proov Fertility & Menopause", "owner": "MFB Fertility, Inc.", "surface": "Apple App Store id1574349479", "first_release": "2021-07-03", "note": "dominates all organic search for 'proov'"},
    {"name": "prooV", "owner": "unrelated B2B", "surface": "Product Hunt / Tracxn / PitchBook", "note": "pilot-as-a-service platform, 'Secure a POC for your startup'"},
    {"name": "Proove", "owner": "Shenzhen Anyway Technology Co., Ltd", "surface": "Apple App Store id6739254730", "first_release": "2025-01-07"},
    {"name": "Proov", "owner": "MarvyNwaokobia (GitHub)", "surface": "github.com/MarvyNwaokobia/Proov", "last_updated": "2026-06-21", "note": "INDEPENDENT CONVERGENCE — habit accountability dApp on Celo with AI verification, 'friends connect to form accountability circles', onchain proof"},
    {"name": "ToProovIt", "owner": "TOPROOVIT, LLC", "surface": "Apple App Store id1465997482", "first_release": "2019-08-11"}
  ],
  "category_size": {
    "total_active_companies": null,
    "new_entrants_in_period": 1,
    "new_entrants_note": "MarvyNwaokobia/Proov (Celo dApp, accountability circles + AI verification) — not previously in any bugatti brief",
    "peer_attestation_products_shipped_at_scale": 0,
    "peer_attestation_products_shipped_at_scale_note": "Forfeit's friend-verify and Focusmate's live-witness model remain the only peer-attestation mechanics actually in production anywhere; neither is group-voted. proov is removed from this count.",
    "category_revenue_usd": null,
    "growth_yoy_pct": null
  },
  "regulatory_state": {
    "active_probes_or_inquiries": [],
    "enforcement_actions": [],
    "settlements": [],
    "mandatory_policies_effective": [],
    "note": "proov is GDPR-governed (German controller). Its own privacy disclosure is the load-bearing evidence in this brief — a controller running a live photo-upload beta could not lawfully disclose only Resend and Vercel as processors with 'email address' as the sole data category."
  }
}
```

---

## Implications for Alt. Ego

- **Threat — take proov off the top of the board, and do not replace it with anything.** It was ranked the sharpest single threat on the strength of copy alone. The teardown is unambiguous: one person, ten weeks, no company, no app, no backend, six people in a Discord that isn't even named after the product, and a hero image built on a competitor's screenshot. Downgrade it to a passive monitor with two specific triggers — an App Store or Play listing appearing under Leopold Weise, or any funding record. Neither is likely soon. **The competitive read that matters is the one that survived: peer-attested group status at scale is still vacant, and the 07-29 re-anchor (verified → PEER-ATTESTED) just passed its falsification test.** That is the highest-value output of this run — a load-bearing assumption tested against the one data point that could have broken it, and it held.

- **Threat — but update *why* it's vacant.** Do not read this as "nobody thought of it." Two unrelated builders independently shipped the name *and* the concept within weeks of each other in mid-2026 (tryproov and the Celo dApp), and the 07-28 sweep already found Forfeit's friend-verify and Focusmate's live-witness model in production. The idea is common; the *execution* is what's missing, and the reason is visible in proov itself — the moment you specify the mechanic you hit questions nobody has answered (what does a split vote do, what stops a friend group from rubber-stamping, what does the third option mean). **The wedge is not the idea. It is being the first to publish a resolution rule that survives contact with a real group.** Ship that spec and it becomes the reference implementation.

- **Fundraising — nothing here changes the raise path, and one thing tightens the narrative.** No round, no entity, no comp. The "provable-group-status" watch is now emptier than it was on 07-28, because its most promising entry turned out to be a hobby site. Keep the 07-28 posture intact: **do not build the raise on "we verify"** — that is commoditized and free — and do not build it on "we peer-attest" either, because an investor can pull up tryproov.com in ten seconds and see the mechanic described in plainer English than most decks manage. **Build it on the thing proov structurally cannot do: a real-identity group, a stake with somewhere to go, and a resolution rule.** proov is now a useful *slide*, not a threat: it is evidence that the mechanic is desired enough that solo builders keep reaching for it, and evidence that nobody has capitalized it.

- **Product — borrow two things, and take the third for free.** *(1) The three-way vote.* Approve / **question** / reject. The middle verb is the best idea on that site: it lets a group member express doubt without paying the social cost of rejecting a friend, which is the exact failure mode the 07-28 sweep flagged as fatal to peer attestation. Borrow the verb — then do the work proov didn't and define what it *does* (my read: "question" should open a reply thread and pause the streak clock rather than resolve the vote, so the cost lands on the poster's obligation to answer, not on the challenger's relationship). *(2) The copy.* "No self check-ins." "Self check-ins don't count here. Someone else has to confirm it." "No verification, no streak." That is the cleanest articulation of this wedge found across every sweep to date, and it is sitting unclaimed on a page with zero traffic and a name that will never rank against a fertility brand. *(3) The quorum warning, taken for free.* proov's floor is "invite one friend and you're set" — a single self-selected verifier. **Alt. Ego's Brotherhood must not ship that.** A quorum of 2 out of a friend group you personally invited is not attestation, it is a rubber stamp with extra taps. If Brotherhood's proof layer is going to mean anything, it needs at least one of: a minimum independent group size, rotating or randomly assigned verifiers, verifier reputation that decays when they approve everything, or a cost to approving. Pick one before the first invite goes out.

- **Product — the two escalation tells are still unfired across the entire cohort, and that is the actual headline.** No product anywhere in this or the 07-28 sweep requires real identity, and no product routes a stake or consequence to the **group** rather than the platform. Forfeit keeps the forfeited money. FineStreak's fines are self-set. proov's only consequence is a reset streak your friends can see. **Real identity + group-routed stake remains the last unbuilt piece of the wedge, now verified twice, two weeks apart, against the single closest competitor.** That combination is what Brotherhood should be pointed at, and it is the pair of sentences the raise narrative should be built on.

- **Product — the Strava composite is a warning about your own demos.** proov's most damaging self-inflicted wound is that its hero image is verifiably somebody else's app. Anyone who looks closely stops believing the private-beta claim. When Alt. Ego builds its beta landing page, every screenshot must come from the real build, even if the real build is uglier. The cost of being caught mocking up is the entire credibility of the "we shipped it" claim.

---

## Where I'm uncertain

- **A private TestFlight build is not strictly falsifiable and I did not find one.** TestFlight betas can run with no public link and no store listing. My counter-evidence is strong but circumstantial: no TestFlight URL in the HTML or bundle, no app/api/beta subdomain, zero third-party SDKs, a single `/api/waitlist` endpoint, and — the hardest piece — a GDPR privacy policy naming only Resend and Vercel with "email address" as the sole data category. A sloppy solo founder could run a small TestFlight cohort without updating that policy. I rate the probability low but not zero, and I could neither confirm nor refute it directly. **What I can state flatly: nothing publicly reachable indicates a working app, and the hero screenshot indicates the opposite.**
- **Instagram is the one surface I could not resolve.** `@tryproovapp` is login-walled; I could not confirm the account exists or read a follower count. Everything else in the scale picture is at or near zero, so I doubt it changes the read, but it is a genuine gap. `(unverified)`
- **The Discord/PEEKABOO association is inferred, not stated.** The invite in proov's footer resolves to a server named PEEKABOO. Two readings: the founder created a server that day and named it something else (supported by the 50-minute clustering of the DNS change, guild creation, and invite creation on 2026-06-02), or the footer links to an unrelated recycled server. Either reading yields the same conclusion — proov has no community — but I am inferring the ownership link, not observing it. The inviter account (`yokuking` / display name "yu") is not obviously Leopold Weise, which slightly weakens the tie.
- **"Team size 1" is an inference from the Impressum.** German law requires the responsible natural person, not a headcount. One named individual, a gmail address, a personal mobile number, a mail-drop, and no company page is a solo profile — but a second uncredited person could exist.
- **The "2 to confirm" quorum comes from a mockup, not a shipped build.** It is the product's own artwork and the best evidence available, but it describes an intended design, not observed behaviour. Treat the quorum number as *designed*, not *shipped*.
- **What could flip this read:** an App Store or Play listing appearing under Leopold Weise or a newly formed German entity, or any funding record. Both are cheap to re-check and neither requires a full run.

## Next pass

- **Set a lightweight recurring check, not a deep-map.** Three cheap probes, quarterly: iTunes Search API for a habit app under the seller name, `play.google.com/store/apps/details?id=com.tryproov`, and the Discord member count. All three are single-command checks. If the member count moves past ~100 or a store listing appears, re-run properly. Otherwise proov does not deserve another run.
- **Resolve the Instagram gap and, separately, get eyes on the actual product if it ever ships.** Joining the waitlist remains near-zero-cost and is the only way to see the resolution rule for a split vote — the one mechanic detail that would genuinely inform Brotherhood's design and that proov has never published.
- **Redirect the freed slot to the two funded entrants.** Tomo (#2 on the watchlist — $5M seed led by Bain Capital Ventures, 10,000+ paying customers pre-launch) is a materially bigger signal than proov ever was, and it sits on the same accountability axis with actual capital and actual users behind it. FineStreak (#3) is the one whose ladder Alt. Ego was about to borrow off a single-line sweep read. Both outrank a downgraded landing page.
- **Open the split-vote question as its own design problem.** No product in the cohort — proov included — has published what happens on a split vote or what a "question" does. That is a genuine unsolved design surface, and being the first to answer it publicly is cheap positioning. Worth a dedicated design pass, not a research run.
- **New structured-data keys this run:** `company_teardown` (single-company existence/identity/infrastructure verification), `scale_signals` (per-surface measured floor values with tier), `mechanic_spec` (full mechanic extraction including verbatim FAQ), `escalation_tells` (named tripwires with fired/not-fired and evidence), and `name_collisions`. Propose keeping `company_teardown` + `scale_signals` + `escalation_tells` as the standard shape for any future "confirm this threat exists" run — they force a falsifiable claim per surface rather than a narrative. `mechanic_spec` should supersede prose descriptions of competitor loops wherever the loop is the finding.

---

## Sources

Accessed 2026-08-12. Tiers: **primary** (company's own site/code/legal disclosures, registry records, platform APIs), **trade** (industry press), **scraped** (third-party aggregator).

1. **proov — landing page.** https://www.tryproov.com/ — full marketing copy, three-step mechanic, "No self check-ins," private-beta/waitlist status, footer social links (Instagram, TikTok, Discord), "© 2026 Proov." Tier: primary.
2. **proov — Imprint (§5 DDG disclosure).** https://www.tryproov.com/imprint — Leopold Weise; c/o MDC#814, Welserstraße 3, 87463 Dietmannsried, Germany; leoweise003@gmail.com; +49 1590 1800957; **no VAT ID, no commercial register number**; §7(1) TMG content-responsibility clause. Tier: primary (legally mandated).
3. **proov — Privacy Policy.** https://www.tryproov.com/privacy — controller Leopold Weise c/o MDC#814; sole data category "your email address" via waitlist form; processors **Resend Inc.** and **Vercel Inc.** only; no automated decision-making/profiling (GDPR Art. 22); last updated June 2026; German supervisory jurisdiction. Tier: primary (legally binding).
4. **proov — compiled page bundle.** https://www.tryproov.com/_next/static/chunks/app/page-beedbd5cdd63499d.js (37,974 bytes) — full FAQ question/answer pairs verbatim; single network call `fetch("/api/waitlist", {method:"POST"})`; zero matches for supabase/firebase/revenuecat/stripe/s3/cloudinary/expo/sentry/posthog/amplitude/mixpanel; footer social hrefs; hero image alt text "Proov app — kai's 5km run proof with vote buttons." Tier: primary (product's own source).
5. **proov — hero product images.** https://www.tryproov.com/screenshot.png (2.21 MB) and https://www.tryproov.com/proof-screenshot.png (614 KB) — inspected at full resolution: **Strava run-detail screen** (orange "Run" header, share glyph, route polyline, Distance 5.00 km / Avg Pace 8:15 /km / Moving Time 41:16 / Elevation Gain 61 m / Calories 498 Cal / Max Elevation 228 m) with composited proov overlay: **"2 to confirm"** pill, "kai did 5km run · gym bros · 17:10," three circular vote buttons (✕ / ? / ✓), bottom nav home / feed / groups. Tier: primary.
6. **Verisign RDAP — tryproov.com.** https://rdap.verisign.com/com/v1/domain/tryproov.com — handle 3074897422_DOMAIN_COM-VRSN; registration **2026-03-08T11:03:20Z**; expiration 2027-03-08; last changed **2026-06-02T16:31:48Z**; nameservers DNS1/DNS2.REGISTRAR-SERVERS.COM (Namecheap). DNS: apex → 216.198.79.1 (Vercel); app./api./beta. subdomains do not resolve. Tier: primary (registry).
7. **Discord Invite API — invite code 4YmDCEkuJT** (the code linked in proov's own footer). https://discord.com/api/v10/invites/4YmDCEkuJT?with_counts=true — guild id 1511416305851564124, **name "PEEKABOO"**, `approximate_member_count: 6`, `approximate_presence_count: 2`, message-activity histogram zero in 167 of 168 bins; snowflake decoding → guild created 2026-06-02T17:08:48Z, invite created 2026-06-02T17:21:34Z, inviter `yokuking`. Tier: primary (platform API).
8. **Apple iTunes Search API — term "proov", US software, limit 25.** https://itunes.apple.com/search?term=proov&entity=software&country=us — 21 results, **none a habit/accountability/social-verification app**; includes Proov Fertility & Menopause (MFB Fertility, 2021-07-03), Proove (Shenzhen Anyway Technology, 2025-01-07), Inspector de Seguros Alianza (Proov Group), ToProovIt (TOPROOVIT, LLC, 2019-08-11). Tier: primary (platform API).
9. **TikTok — @tryproovapp** (linked in proov's footer). https://www.tiktok.com/@tryproovapp — page returns **"Couldn't find this account."** oembed endpoint returns `{"message":"Something went wrong","code":400}`. Tier: primary.
10. **Google Play — package checks.** https://play.google.com/store/apps/details?id=com.tryproov → **404**; https://play.google.com/store/apps/details?id=com.proov → 200, resolves to the unrelated MFB Fertility app. Tier: primary.
11. **Internet Archive — Wayback availability + CDX.** http://archive.org/wayback/available?url=tryproov.com — `"archived_snapshots": {}`; CDX query returns no rows. **Zero captures ever.** Tier: primary.
12. **GitHub API — user and repo search.** https://api.github.com/users/leopoldweise — name "Leopold Weise," created 2023-12-02, **0 public repos**, 1 follower, blog `http://leopold-weise.tech/` (**NXDOMAIN — does not resolve**). Two other name-matching accounts checked and excluded (`LeoWeise`: one OCD-discourse master's-thesis repo; `leoweisee`: a Long Island basement-waterproofing business). Tier: primary (platform API).
13. **Product Hunt — search "proov".** https://www.producthunt.com/search?q=proov — one result, an unrelated B2B "Pilot-as-a-service platform — Secure a POC for your startup." No habit or accountability product. Tier: scraped.
14. **MDC Management address-service corroboration.** https://revglow.de/pages/impressum ; https://hoodevi.com/ (imprint page) — multiple unrelated German businesses publishing the identical `Welserstraße 3, 87463 Dietmannsried` address with distinct `c/o MDC Management#<n>` customer numbers (#448, #1179, #28, #551 observed), confirming the address is a shared mail-drop service and not proov's premises. Tier: scraped.
15. **GitHub — MarvyNwaokobia/Proov.** https://github.com/MarvyNwaokobia/Proov — "habit-tracking and personal accountability dApp built on Celo... AI verification... **Friends connect to form accountability circles.** Every action fires an onchain transaction"; last updated 2026-06-21. Unrelated to tryproov. Tier: primary.
16. **Funding-database sweep.** https://tracxn.com/d/companies/proov/... ; https://pitchbook.com/profiles/company/596934-55 — profiles exist only for the unrelated `prooV` (B2B) and `Proov.ai`. No record for the habit app or for Leopold Weise. Tier: scraped.
17. **MFB Fertility — Proov (name-collision incumbent).** https://apps.apple.com/us/app/proov-fertility-menopause/id1574349479 ; https://proovtest.com/pages/about-proov — App Store listing since 2021-07-03; founder Amy Beckley, PhD; dominates organic search for the term "proov." Tier: primary.
18. **Prior bugatti brief — Verification-Layer Cohort Sweep.** `JARVIS/wiki/raw/agents/bugatti/2026-07-28-verification-layer-cohort-sweep.md` — the single-sourced proov finding this run was dispatched to confirm or refute. Tier: primary (internal).

### Triangulation notes

- **"proov has no shipped product" (LOAD-BEARING):** triangulated across **five independent primary surfaces that do not share an origin** — (a) Apple's iTunes Search API returns zero matching apps [8]; (b) Google Play returns 404 for the expected package [10]; (c) DNS shows no app/api/beta subdomain and a single Vercel apex [6]; (d) the product's own compiled bundle contains exactly one endpoint, `/api/waitlist`, and zero third-party SDKs [4]; (e) the GDPR privacy policy names only Resend and Vercel as processors with "email address" as the sole data category [3]. Each of these could individually be explained away; together they converge. **Confirmed.** The one thing I could not falsify is an unlisted TestFlight cohort — stated as a limitation rather than resolved.
- **Operator identity (LOAD-BEARING):** dual-sourced within proov's own legally binding disclosures — the Impressum [2] and the privacy policy [3] independently name Leopold Weise at the same `c/o MDC#814` address with the same gmail contact. The mail-drop nature of that address is corroborated by unrelated third parties publishing the identical street address with different MDC customer numbers [14]. **Confirmed** that the disclosed operator is a private individual with no registered company; the absence of a VAT ID and Handelsregister number is affirmative evidence under §5 DDG, not merely missing data. `(unverified)` that no uncredited second person is involved.
- **Scale at the floor:** four independent platforms return floor values — Discord's API (6 members) [7], TikTok (account does not exist) [9], the Internet Archive (zero snapshots ever) [11], and Product Hunt (no launch) [13]. Four unrelated systems, four zeros. **Confirmed.** Instagram is the single unresolved surface [ref 1, login-walled] and is labeled `(unverified)`.
- **The launch-date cluster:** RDAP's "last changed" timestamp (2026-06-02T16:31:48Z) [6] and Discord's snowflake-encoded guild creation (2026-06-02T17:08:48Z) [7] are produced by two entirely unrelated systems and land 37 minutes apart. That is strong independent corroboration of a 2026-06-02 launch and of the Discord's association with proov. **Confirmed** on the date; the Discord *ownership* link remains an inference (the server is named PEEKABOO and the inviter handle is not obviously the founder's).
- **The mechanic spec:** extracted verbatim from the product's own JavaScript bundle [4] and independently corroborated by the rendered landing copy [1] and the hero mockup [5] — three views of the same artifact, so this is **internally consistent rather than independently triangulated**. Treat the spec as an accurate statement of *intended design* (the company's own words about its own product) and explicitly **not** as evidence of shipped behaviour. The quorum figure ("2 to confirm") comes only from the mockup.
- **The two escalation tells did not fire:** this is an absence claim resting on the completeness of proov's own disclosures. A real-identity requirement or a financial stake would necessarily surface in the GDPR data-category disclosure [3] (identity documents, payment data) and in the bundle (a payments SDK — none present) [4]. Both are absent from both. **Confirmed to the limit of a pre-product company** — a company with no app cannot be said to have shipped either mechanic. Re-test if a build ever appears.
- **Disagreement surfaced, not averaged:** the 07-28 brief characterized proov as "private beta." proov's own site says "private beta." This run's evidence [3][4][5][8][10] indicates there is no beta to be in. **I am not splitting the difference:** the company's self-description and the observable evidence conflict, and I am reporting the conflict and siding with the infrastructure evidence, which is not self-reported. The company's launch FAQ language — "We're in active development and onboarding early groups now" [4] — is notably weaker than "private beta" and is more consistent with the evidence.
