---
agent: bugatti
query: Wishew 4.0 pre-launch VERIFY pass — close the 10-12 map's three open items ($10M gap, LMDV transfer, RP visibility) plus Terms/launch-config drift and any group construct
date: 2026-10-21
mode: default
scope: single company (WISHEW LTD / wishew.com / App Store id 6499011917) — filings, Luxembourg counterparty, live web bundle, Terms, store listings
top_finding: Wishew 4.0 SHIPPED 2026-10-19 (App Store v4.0.0), 16 days ahead of the 2026-11-04T23:00Z config default. RP IS displayed to other users (public per-user reputation page + "{{points}} RP" profile pill). Donations award 1 RP per $1 against a 300-RP funds gate. The 2025-11-12 LMDV transfer went to Red International Holding S.A., a Luxembourg vehicle one journalist reports as LMDV-controlled (unverified: single secondary). Zero group constructs in bundle or Terms.
---

**4.0 IS LIVE; THIS IS A LAUNCH-WEEK READ, NOT A PRE-LAUNCH READ.** App Store v4.0.0 released **2026-10-19T20:50Z** (iTunes lookup, US/IT/GB), the full 4.0 web bundle went live **2026-10-17** (Last-Modified), the waitlist endpoint `/api/subscribers` now 404s, and the homepage dropped the countdown for "Get the app". The watchlist's post-launch entry is dated off the config default ("do not run before 2026-11-05"); D+14 from the actual release is **2026-11-02**.

VERIFY: (1) Red International Holding S.A. "controlled by LMDV Capital" rests on one secondary source (Mincuzzi, 2025-12-30) — the entity's existence is registry-confirmed, the control relationship is not. (2) RP visibility is read from the shipped bundle's routes and strings; a server-side feature flag could still hide the reputation UI at runtime (the bundle has a `coming_soon` template). (3) Android 4.0 status unconfirmed (Play fetch truncated).

# Wishew 4.0 verify pass (launched mid-verification)

## Restate
Maybach queued five items off the 10-12 deep map (areas/alt-ego/bugatti/2026-10-12-wishew-deep-map/brief.md): (1) the $10M-announced vs ~$7.2M-filed gap; (2) whether LMDV's 2025-11-12 transfer to Red International Holding S.A. was an exit or a re-papering; (3) whether 4.0 Reputation Points are displayed to other users; (4) any Terms or launch-config change since 10-12; (5) whether any group construct appeared. Mode: **default**. Nothing was signed up for, joined, or contacted; all reads are filings, public registries, press, store APIs, and the publicly served web bundle.

## Findings (sorted by bucket)

### Competitive threats
1. **4.0 shipped early — 2026-10-19, not ~11-05.** iTunes lookup (us/it/gb) shows **v4.0.0, currentVersionReleaseDate 2026-10-19T20:50:36Z**. The web bundle at app.wishew.com was replaced (new hash `index-55e4c735…`, Last-Modified **2026-10-17 19:51Z**, 9.6MB) and contains the full app (community/goals/moves/wallet/messages/profile routes) with **zero prelaunch strings** — `prelaunch_opens_at`, "OPENS IN", "getting rebuilt", and the countdown are all gone. The homepage title is now "Wishew | Post a Move", hero "become your next self", no waitlist or countdown, CTA "Get the app" → app.wishew.com/get-app (QR code, no store badges). `wishew.com/api/subscribers` returns 404; the 188K waitlist counter is no longer served. Release vs config default: 2026-10-19T20:50Z vs 2026-11-04T23:00Z = 16 days. [1][2][3][4]
2. **VERIFY (3) ANSWERED: RP is displayed to other users.** The shipped bundle has a per-user public reputation surface: routes `./profile/[userId]/reputation.tsx` (another user's ledger) and `./profile/reputation.tsx` (own), a profile pill `reputation_pill: "{{points}} RP"`, an empty state for *other* people's pages (`"{{owner}} has no reputation yet"`), and a receipts ledger filtered **All / Comments / Moves / Funds** with a reversal state ("Taken back"). Tripwire (b) status moves from "announced" (10-12) to **shipped** (10-19). [2]
3. **RP now attaches to the achiever's own progress posts; no attestation mechanism exists.** The award config: `helpfulAwards: {commentByAuthor: 30, commentByThirdParty: 10, move: 10}`. A Helpful mark on a **Move** (the goal owner's own progress update) awards its *author* 10 RP. The UI copy defines RP on the helper axis: "Only other people can give you reputation — for help that actually worked". The Helpful control on a Move records that it helped the marker; it does not record that the Move happened. No verification of a Move's truth exists anywhere in the bundle or Terms. **Tripwire (b): FIRED, shipped form. Award is helper-axis, plus 10 RP to a Move's author. No "recognise as real" control on a Milestone appears in the bundle or Terms.** [2][5]
4. **VERIFY (5) ANSWERED: still no group construct.** Zero meaningful hits for group/circle/crew/squad/cohort/leaderboard/rank across the 9.6MB bundle (every regex hit is SVG markup, adblock selectors, or analytics boilerplate) and zero in the Terms. Tripwire (c) NOT fired. [2][5]
5. **No share-card generator in 4.0 either.** No view-shot/share-card/instagram-stories hits; every `captureRef` is list internals, same as v3. Share remains plain guest-mode links. Tripwire (a) NOT fired. [2]

### Fundraising data points
1. **VERIFY (2) ANSWERED (one secondary source): the 2025-11-12 transferee, Red International Holding S.A., is reported as LMDV-controlled, which makes the transfer intra-group rather than a sale to a third party.** Angelo Mincuzzi (investigative journalist, 2025-12-30) identifies Red International Holding as a **Luxembourg S.A., founded October 2023, "controlled by LMDV Capital"**, administered by **Nicolò Karim Forni** (b. 1988, officer across the Italian LMDV companies, "the trusted man of Leonardo Maria Del Vecchio in Luxembourg"), **Patrick Wilwert** (founder of fiduciary W-Conseil, where RIH is domiciled) and **Xavier Soulard**. Datocapital.lu confirms the entity (Luxembourg société anonyme, articles modified Nov 2024 — the month before the Wishew transfer window; accounts filed Aug 2025); its detail page 403'd from here. **(unverified: control claim is single-secondary.)** If the claim holds, the Del Vecchio position moved from an LMDV holding into a Luxembourg structure LMDV controls; the filing shows the shares moved, not the consideration paid. [6][7]
2. **VERIFY (1): the $10M gap stands — no new instrument visible, and no new filings at all since the Aug allotment.** Companies House shows nothing after the 2026-08-14 RES10/RES11 (the authorization pair for the 08-04 allotment). No MR01/charge is registered against the company, so no secured debt instrument exists on the record; any ASA/loan would only surface in the Dec-2025 accounts, **due 2026-12-31**. The next CS01 (Vose's inferred transfer + Red International's current holding) is **due 2026-11-28**. Filed equity remains ~$7.2M against the $10M announcement. [8]
3. **The 300-RP funding gate is purchasable for $300.** Bundle config: `fundraisingReputationThreshold: 300` and `reputationPointsPerDollar: 1` — Support Payments award the *donor* 1 RP per dollar. Terms §6.2 says RP "cannot be purchased"; on the default config, $300 of donations (3 × the $100 preset) crosses the 300-RP Funds-Function threshold with zero Helpful marks. [2][5]

### Product / positioning insights
1. **Launch sequencing was web-first, with no announcement found.** Countdown bundle (09-07) → full app bundle (10-17) → App Store release (10-19) → homepage flip. No "4.0 is live" copy on the homepage, no store badges (QR + web funnel only). Published countdown target 11-04; actual release 10-19. [1][2][3]
2. **No launch spike in ratings at D+2.** US ratings **144 (unchanged since 10-12)**; IT 16→18; GB 1. [3]
3. **The RP economy is a graded helper ladder**: goal author's Helpful on your comment = 30 RP, a third party's = 10, a Helpful on your Move = 10, $1 donated = 1 RP; plus anonymous backing ("The owner won't see your name") and RP reversals. [2]
4. **Five locales shipped** (EN/IT/FR/DE/ES) — a European consumer launch, consistent with the Del Vecchio/Italian capital base. [2]
5. **New "shake" anticipation mechanic** ("Waiting for Move {{number}}", "Curious…"): a viewer-side prompt on others' Journeys awaiting the next Move. [2]

## Structured data

```json
{
  "rounds": [],
  "investor_moves": [
    {"investor": "Red International Holding S.A. (Luxembourg, RCS entity; administrators Forni/Wilwert/Soulard)", "action": "identified as controlled by LMDV Capital (single secondary source) — reclassifies the 2025-11-12 LMDV transfer as intra-orbit re-papering, not an exit", "company": "Wishew", "date": "2026-10-21"}
  ],
  "ranks": [],
  "store_metrics": [
    {"store": "App Store US", "ratings": 144, "avg": 4.08, "version": "4.0.0", "version_date": "2026-10-19T20:50:36Z", "note": "ratings unchanged vs 2026-10-12"},
    {"store": "App Store IT", "ratings": 18, "avg": 5.0, "version": "4.0.0", "note": "+2 vs 10-12"},
    {"store": "App Store GB", "ratings": 1, "avg": 5.0, "version": "4.0.0"}
  ],
  "app_config_4_0": {
    "fundraisingReputationThreshold": 300,
    "reputationPointsPerDollar": 1,
    "helpfulAwards": {"commentByAuthor": 30, "commentByThirdParty": 10, "move": 10},
    "withdrawal_min_cents": 10000,
    "donation_predefined_amounts": [5, 10, 15, 20, 25, 50, 100],
    "source": "DEFAULT_APP_CONFIG in bundle index-55e4c735, server-overridable"
  },
  "tripwires": {
    "a_public_legible_proof_artifact_leaves_app": "NOT FIRED: guest-mode share links only; no share-card/export generator in the 4.0 bundle",
    "b_peer_attested_or_verified_status": "FIRED (SHIPPED 2026-10-19): RP is peer-awarded AND publicly displayed (per-user reputation page, RP profile pill, Comments/Moves/Funds ledger). Semantics remain helper-axis ('help that actually worked'); a Helpful on a Move gives its author 10 RP (partial achiever-artifact lean); NO attestation that a Move/Milestone is true",
    "c_real_identity_group_status": "NOT FIRED: zero group/circle/cohort/leaderboard constructs in bundle or Terms"
  },
  "verify_items_closed": {
    "1_funding_gap": "stands at ~$7.2M filed vs $10M announced; no new filings since 2026-08-14, no MR01 charges; Dec-2025 accounts due 2026-12-31",
    "2_lmdv_transfer": "re-papering, not exit (unverified: single secondary — Mincuzzi 2025-12-30)",
    "3_rp_visibility": "DISPLAYED — public per-user reputation page + RP pill, from shipped bundle",
    "4_terms_launch_drift": "Terms unchanged ('October 2026', same RP/300/10% clauses); launch config superseded by actual release 2026-10-19",
    "5_group_construct": "none"
  }
}
```

## Implications for Alt. Ego
- **Threat: Wishew is live inside Alt. Ego's beta window ~2.5 weeks earlier than planned-for.** The speedrun (10-30) and YC (10-31) competitor answers should describe Wishew as shipped (v4.0.0, 2026-10-19), not upcoming.
- **Threat: the re-check clock moved up ~2 weeks.** The watchlist's post-launch re-check entry says "do not run before 2026-11-05" — that date is stale; 4.0 released 10-19, so D+14 = **2026-11-02** and ratings velocity is readable from ~10-26. Maybach should promote the post-launch entry on the 10-25/11-01 weekly, not 11-08.
- **Threat: visible peer-awarded status is now live in-market, but the Prove wedge holds.** What shipped is *reputation for helping, visible on profiles*. What did NOT ship: any attestation that a Milestone/Move actually happened, any group, any share card, any real-identity status outside payout KYC. The specific merge to watch is unchanged and now cheap for them: a "recognise as real" control on a Milestone. Watch strings in release notes and bundle diffs, not announcements: they shipped 16 days ahead of their own countdown with no announcement found. Their published dates are theater.
- **Positioning: their status has a $300 backdoor.** $1 = 1 RP on donations means the funding gate is purchasable despite Terms §6.2, and "Forget followers. Build reputation" quietly monetizes reputation itself. Status-for-money survived the v3→4.0 pivot in a quieter form. Alt. Ego's contrast line writes itself: **status you cannot buy — only prove.**
- **Fundraising: withdraw the 10-12 "headline investor is out" limiter.** On the Mincuzzi evidence the LMDV transfer was a re-papering, not an exit: Del Vecchio capital moved into Luxembourg and stayed. Wishew should be treated as a still-family-office-backed entrant with ~$7.2M in, launching wide (5 locales) off a 144-US-ratings base. The severity limiters that remain: no chart presence, flat ratings at launch, £554 year-end cash at the last filed accounts.
- **Compass:** no change to the bet. Nothing written to `areas/alt-ego/state.md`.

## Where I'm uncertain
- **Red International control** is one journalist's claim (Mincuzzi 2025-12-30). It is detailed, names the fiduciary chain, and is consistent with the Nov-2024 articles-modification timing, but the Luxembourg RCS extract itself was not read (datocapital 403; LBR not queried). An intra-orbit transfer at an undisclosed price could still carry an economic exit for LMDV via consideration — the filing shows the shares moved, not what was paid.
- **Bundle strings are not runtime behavior.** The reputation UI, award values, and $1=1RP are `DEFAULT_APP_CONFIG` values that the server can override, and a `coming_soon` gate template exists in the bundle. Code-level confirmed, in-the-wild unobserved (no account was created, per standing rule).
- **Wayback is still unreachable from this box** (fetch blocked), so the homepage flip can't be dated more precisely than between 10-12 (waitlist live) and 10-21 (gone); bundle Last-Modified 10-17 and the 10-19 store release bracket it.
- **Android**: Play fetch truncated; whether 4.0 shipped on Android is unconfirmed.
- **Ratings** read from 3 storefronts only (us/it/gb), vs 7 on 10-12.

## Next pass
- **Post-launch re-check (already queued at watchlist bottom): run on/after 2026-11-02** (D+14 from the real release, not 11-05 from the config default); ratings velocity is first readable ~10-26. Pull ratings across all 7 storefronts + Play band, observe RP visibility in the wild via guest-mode share links, re-grep the live bundle for Milestone-attestation and group strings; product-read the "shake" mechanic in guest mode.
- **After 2026-11-28 / 2026-12-31:** new CS01 (Vose transfer, Red International holding) and the Dec-2025 accounts (any non-SH01 instrument behind the $10M claim; cash runway post-launch). Try the Luxembourg RCS/LBR extract for Red International Holding S.A. directly.

## Sources

Accessed 2026-10-21. Tiers: **primary** (filing, company site/app/store API, company terms), **trade** (press), **scraped** (aggregator).

1. **wishew.com homepage.** https://wishew.com — title "Wishew | Post a Move", hero "become your next self", "Get the app" CTA, no waitlist/countdown; `/api/subscribers` → 404. Tier: primary.
2. **Wishew 4.0 web bundle.** https://app.wishew.com/_expo/static/js/web/index-55e4c735641f51f04af5e4d703c7cfda.js (Last-Modified 2026-10-17 19:51:56 GMT, 9,608,737 bytes, downloaded and grepped locally) — reputation routes/strings, helpfulAwards, RP-per-dollar, threshold 300, absence of prelaunch/group/share-card strings. Tier: primary.
3. **iTunes lookup API (us/it/gb).** https://itunes.apple.com/lookup?id=6499011917&country=us — v4.0.0, released 2026-10-19T20:50:36Z; ratings 144/18/1. Tier: primary.
4. **app.wishew.com HTML.** https://app.wishew.com — bundle hash change vs 10-12 (`index-29400492…` → `index-55e4c735…`). Tier: primary.
5. **Wishew Terms & Conditions.** https://wishew.com/terms — still "Last updated: October 2026"; RP §6.2 (peer-awarded, no self-award), 300 RP §6.3, 10% fee §9.2; no visibility clause, no group terms, no Milestone attestation. Tier: primary.
6. **Angelo Mincuzzi, "La Dynasty dei Del Vecchio…", 2025-12-30.** https://angelomincuzzi.com/2025/12/30/la-dinasty-dei-del-vecchio-holding-italiana-per-nicoletta-zampillo-gli-affari-degli-eredi-in-lussemburgo/ — Red International Holding S.A.: Luxembourg, founded Oct 2023, "controlled by LMDV Capital", administrators Forni/Wilwert/Soulard, domiciled at W-Conseil. Tier: trade (investigative).
7. **Datocapital.lu listing for Red International Holding S.A.** https://www.datocapital.lu/companies/Red-International-Holding-Sa.html — entity exists as Luxembourg S.A.; articles modified Nov 2024, accounts filed Aug 2025 (seen via search result; detail page returned 403). Tier: scraped.
8. **Companies House filing history, WISHEW LTD (14614244).** https://find-and-update.company-information.service.gov.uk/company/14614244/filing-history — newest filing 2026-08-14 RES10/RES11; no CS01/SH01/MR01 since; AA01 year-end change to 31 Dec 2025. Tier: primary.

### Triangulation notes
- **4.0 shipped 2026-10-19**: iTunes lookup [3] (release timestamp) + bundle replacement [2][4] + homepage/waitlist removal [1]. Three independent company surfaces. Confirmed.
- **RP displayed to others**: bundle routes + localized strings in 5 languages [2], all one artifact — code-level confirmed, runtime unobserved. The Terms [5] are silent on visibility, so the bundle is the only source; labeled accordingly in VERIFY.
- **Red International = LMDV orbit**: Mincuzzi [6] is the sole source for control; datocapital [7] independently confirms only existence/jurisdiction/timing. Not triangulated — carried as (unverified) and it does not yet drive a decision beyond withdrawing the "investor exited" limiter.
- **No group construct**: Terms [5] and bundle [2] agree (two artifacts, same author — company-internal convergence, not independent). Consistent with every prior pass since 06-29.
