---
agent: bugatti
query: Wishew 4.0 pre-launch VERIFY pass — close the 10-12 map's three open items ($10M gap, LMDV transfer, RP visibility) plus Terms/launch-config drift and any group construct
date: 2026-10-21
mode: default
scope: single company (WISHEW LTD / wishew.com / App Store id 6499011917) — filings, Luxembourg counterparty, live web bundle, Terms, store listings
top_finding: Wishew 4.0 released on the App Store 2026-10-19T20:50Z (v4.0.0); the bundle config default was 2026-11-04T23:00Z. The shipped bundle contains a public per-user reputation page and a "{{points}} RP" profile pill. Default config awards donors 1 RP per $1 and sets the Funds threshold at 300 RP. The 2025-11-12 transferee of LMDV's shares, Red International Holding S.A., is described by one journalist as "controlled by LMDV Capital" (single secondary source). No group, cohort or leaderboard strings in the bundle or Terms.
---

**4.0 IS LIVE; THIS IS A LAUNCH-WEEK READ, NOT A PRE-LAUNCH READ.** App Store v4.0.0 released **2026-10-19T20:50Z** (iTunes lookup, US/IT/GB). The full 4.0 web bundle went live **2026-10-17** (Last-Modified). The waitlist endpoint `/api/subscribers` now returns 404, and the homepage replaced the countdown with "Get the app". The watchlist's post-launch entry is dated off the config default ("do not run before 2026-11-05"); D+14 from the actual release is **2026-11-02**.

VERIFY: (1) The only source for "Red International Holding S.A. is controlled by LMDV Capital" is one secondary (Mincuzzi, 2025-12-30). A registry aggregator confirms the entity exists; nothing read here confirms who controls it. (2) RP visibility is read from the shipped bundle's routes and strings. A server-side flag could still hide the reputation UI at runtime (the bundle contains a `coming_soon` template). (3) Android 4.0 status is unconfirmed (Play fetch truncated).

# Wishew 4.0 verify pass (launched mid-verification)

## Restate
Maybach queued five items off the 10-12 deep map (areas/alt-ego/bugatti/2026-10-12-wishew-deep-map/brief.md): (1) the $10M-announced vs ~$7.2M-filed gap; (2) who received LMDV's shares in the 2025-11-12 transfer to Red International Holding S.A., and whether that party is related to LMDV; (3) whether 4.0 Reputation Points are displayed to other users; (4) any Terms or launch-config change since 10-12; (5) whether any group construct appeared. Mode: **default**. Nothing was signed up for, joined, or contacted. All reads are filings, public registries, press, store APIs, and the publicly served web bundle.

The findings below report what each source shows and nothing more. Interpretation, tripwire calls and recommendations are in **Implications for Alt. Ego**.

## Findings (sorted by bucket)

### Competitive threats
1. **4.0 released 2026-10-19, 16 days before the config default.** iTunes lookup (us/it/gb): **v4.0.0, currentVersionReleaseDate 2026-10-19T20:50:36Z**. The app.wishew.com bundle hash changed from `index-29400492…` (10-12) to `index-55e4c735…` (Last-Modified **2026-10-17 19:51Z**, 9,608,737 bytes). The new bundle contains community, goals, moves, wallet, messages and profile routes. It contains none of the prelaunch strings present on 10-12 (`prelaunch_opens_at`, "OPENS IN", "getting rebuilt", the countdown). Homepage title: "Wishew | Post a Move"; hero: "become your next self"; CTA: "Get the app", linking to app.wishew.com/get-app (QR code, no store badges). `wishew.com/api/subscribers` returns 404, so the 188K waitlist counter shown on 10-12 is no longer served. The prior config default was `2026-11-04T23:00Z`; release minus default = −16 days. [1][2][3][4]
2. **VERIFY (3): the bundle contains a reputation surface for viewing other users.** Routes: `./profile/[userId]/reputation.tsx` (another user's ledger) and `./profile/reputation.tsx` (own). The profile pill string is `reputation_pill: "{{points}} RP"`. The empty state on another user's page reads `"{{owner}} has no reputation yet"`. The receipts ledger has four filters (**All / Comments / Moves / Funds**) and a reversal state ("Taken back"). The strings ship in five locales. On 10-12 this was announced, not shipped. [2]
3. **The Helpful award config includes a Move award; the bundle and Terms contain no control for marking a Move as true.** Config: `helpfulAwards: {commentByAuthor: 30, commentByThirdParty: 10, move: 10}`. A Move is a goal owner's own progress update, so a Helpful mark on it awards 10 RP to the goal owner. UI copy: "Only other people can give you reputation — for help that actually worked." The Helpful control on a Move is labeled as recording that the Move helped the person marking it. Searches of the bundle and Terms found no string, route or clause for confirming that a Move or Milestone happened. [2][5]
4. **VERIFY (5): no group construct found.** Searched across the 9.6MB bundle: group, circle, crew, squad, cohort, leaderboard, rank. Every regex hit was SVG markup, adblock selectors or analytics boilerplate. The Terms had zero hits. [2][5]
5. **No share-card or export generator found.** Searches for view-shot, share-card and instagram-stories returned nothing. Every `captureRef` hit is list internals, the same as v3. Sharing is through guest-mode links only. [2]

### Fundraising data points
1. **VERIFY (2): the 2025-11-12 transferee is Red International Holding S.A. One journalist reports it is "controlled by LMDV Capital"; the transfer price is not disclosed.** Angelo Mincuzzi (investigative journalist, 2025-12-30) describes Red International Holding as a **Luxembourg S.A., founded October 2023, "controlled by LMDV Capital"**. Per Mincuzzi, its administrators are **Nicolò Karim Forni** (b. 1988; an officer across the Italian LMDV companies, called "the trusted man of Leonardo Maria Del Vecchio in Luxembourg"), **Patrick Wilwert** (founder of fiduciary W-Conseil, where RIH is domiciled) and **Xavier Soulard**. Datocapital.lu lists the entity as a Luxembourg société anonyme, with articles modified Nov 2024 and accounts filed Aug 2025; the detail page returned 403 from here. The Companies House record shows that shares moved. It does not show any consideration paid. The Luxembourg RCS extract was not read. **(unverified: the control claim has one secondary source.)** [6][7]
2. **VERIFY (1): filed equity is ~$7.2M against a $10M announcement; no new filings since 2026-08-14.** The latest Companies House filings are the 2026-08-14 RES10/RES11 pair, which authorized the 08-04 allotment. No MR01 (charge) is registered against WISHEW LTD. The Dec-2025 accounts are **due 2026-12-31**. The next confirmation statement (CS01) is **due 2026-11-28**. [8]
3. **The default config sets the donation-to-RP rate and the Funds threshold. Terms §6.2 says RP "cannot be purchased."** Config values: `fundraisingReputationThreshold: 300`, `reputationPointsPerDollar: 1`. Support Payments award the *donor* 1 RP per dollar. Under these defaults, 3 donations at the $100 preset = 300 RP, which equals the Funds-Function threshold, with no Helpful marks. All values are `DEFAULT_APP_CONFIG` and can be overridden by the server. [2][5]

### Product / positioning insights
1. **Release sequence and dates.** Countdown bundle (09-07) → full app bundle (10-17) → App Store release (10-19) → homepage changed (between 10-12 and 10-21). No "4.0 is live" announcement was found on the homepage or the store listing. The homepage has a QR code and web funnel, with no store badges. [1][2][3]
2. **Ratings at D+2:** US **144 (same count as 10-12)**, avg 4.08; IT 16 → 18; GB 1. Three storefronts were read, against seven on 10-12. [3]
3. **RP award schedule (default config):** the goal author's Helpful on your comment = 30 RP; a third party's Helpful on your comment = 10; a Helpful on your Move = 10; $1 donated = 1 RP. Two related features: anonymous backing ("The owner won't see your name") and RP reversals ("Taken back"). [2]
4. **Locales shipped:** EN, IT, FR, DE, ES. [2]
5. **"Shake" mechanic:** strings "Waiting for Move {{number}}" and "Curious…". It is a prompt shown to viewers on another user's Journey while they wait for the next Move. [2]

## Structured data

```json
{
  "rounds": [],
  "investor_moves": [
    {"investor": "Red International Holding S.A. (Luxembourg S.A., founded Oct 2023; administrators Forni/Wilwert/Soulard; domiciled W-Conseil)", "action": "transferee of LMDV's Wishew shares 2025-11-12; reported 'controlled by LMDV Capital' by one secondary source (Mincuzzi 2025-12-30); consideration undisclosed", "company": "Wishew", "date": "2026-10-21"}
  ],
  "ranks": [],
  "store_metrics": [
    {"store": "App Store US", "ratings": 144, "avg": 4.08, "version": "4.0.0", "version_date": "2026-10-19T20:50:36Z", "note": "ratings count unchanged vs 2026-10-12"},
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
  "verify_items_closed": {
    "1_funding_gap": "~$7.2M filed vs $10M announced; no filings since 2026-08-14; no MR01; Dec-2025 accounts due 2026-12-31; CS01 due 2026-11-28",
    "2_lmdv_transfer": "transferee = Red International Holding S.A.; LMDV control reported by one secondary source (unverified); consideration undisclosed",
    "3_rp_visibility": "bundle contains public per-user reputation route + RP profile pill (code-level; runtime unobserved)",
    "4_terms_launch_drift": "Terms still 'Last updated: October 2026', RP §6.2 / 300 RP §6.3 / 10% fee §9.2 unchanged; release 2026-10-19 vs config default 2026-11-04",
    "5_group_construct": "none found in bundle or Terms"
  }
}
```

## Implications for Alt. Ego

**Tripwire calls (from the findings above):**

| Tripwire | Status | Basis |
|---|---|---|
| (a) public, legible proof artifact leaves the app | **NOT FIRED** | Threat 5: guest links only, no share card |
| (b) peer-attested or verified status | **FIRED, shipped form, helper-axis** | Threats 2–3: peer-awarded RP displayed on public profiles; 10 RP to a Move's author leans partly toward the achiever, but nothing attests that a Move or Milestone is true |
| (c) real-identity group status | **NOT FIRED** | Threat 4 |

- **Threat: Wishew went live about 2.5 weeks before the date Alt. Ego had planned around, and inside the beta window.** The speedrun (10-30) and YC (10-31) competitor answers should describe Wishew as shipped (v4.0.0, 2026-10-19), not upcoming.
- **Threat: move the re-check up from 11-05 to 2026-11-02.** Ratings velocity is readable from about 10-26. Maybach should promote the post-launch entry on the 10-25 or 11-01 weekly, not 11-08.
- **Threat: visible, peer-awarded status is now in market, but Alt. Ego's Prove wedge holds.** What shipped is reputation for *helping*, shown on profiles. Not shipped: attestation that an achievement is real, groups, share cards, or real-identity status beyond payout KYC. The merge to watch has not changed and is now cheap for them to build: a "recognise as real" control on a Milestone. Track it through bundle diffs and release strings, not announcements. They released 16 days ahead of their own countdown and announced nothing.
- **Positioning: under default config, Wishew's status can be bought.** Fundraising 3 sets $1 = 1 RP against a 300-RP Funds gate, which conflicts in practice with the Terms §6.2 line that RP "cannot be purchased". Status-for-money survived the v3 → 4.0 pivot in quieter form, under the tagline "Forget followers. Build reputation". This is our reading of the config, not a claim Wishew makes. A server override could close the path; no runtime check was possible. Alt. Ego's contrast line: **status you cannot buy, only prove.**
- **Fundraising: drop the 10-12 limiter that said the headline investor is out, pending registry confirmation.** If Mincuzzi's control claim holds, the 2025-11-12 transfer was a re-papering within the Del Vecchio orbit (Italy → Luxembourg), not an exit. Treat Wishew as an entrant still backed by a family office: ~$7.2M filed, launching across five European locales (Italian capital base, Italian second storefront) from a base of 144 US ratings. Limiters that remain: no chart presence, flat ratings at D+2, and £554 cash at year-end in the last filed accounts. If the RCS extract shows a third-party controller, or the CS01/accounts show a cash consideration, put the "investor exited" limiter back.
- **Compass:** no change to the bet. Nothing written to `areas/alt-ego/state.md`.

## Where I'm uncertain
- **Who controls Red International** rests on one journalist's claim (Mincuzzi 2025-12-30). The claim is detailed and names the fiduciary chain. The Luxembourg RCS extract was not read (datocapital returned 403; LBR not queried). Even an intra-group transfer could carry an economic exit for LMDV through the consideration, which no filing read here discloses.
- **Bundle strings are not runtime behavior.** The reputation UI, award values and $1 = 1 RP are `DEFAULT_APP_CONFIG` values the server can override, and the bundle contains a `coming_soon` gate template. Confirmed in code, not observed live; no account was created, per standing rule.
- **Wayback is unreachable from this box.** The homepage change can only be dated to between 10-12 (waitlist live) and 10-21 (gone). The 10-17 bundle and the 10-19 store release bracket it.
- **Android:** the Play fetch was truncated, so whether 4.0 shipped on Android is unconfirmed.
- **Ratings** were read from 3 storefronts (us/it/gb), not the 7 read on 10-12.

## Next pass
- **Post-launch re-check (already queued at the bottom of the watchlist): run on or after 2026-11-02.** Pull ratings across all 7 storefronts plus the Play band. Observe RP visibility in the wild through guest-mode share links. Re-grep the live bundle for Milestone-attestation and group strings. Read the "shake" mechanic in guest mode.
- **After 2026-11-28 / 2026-12-31:** read the new CS01 (Vose's transfer, Red International's holding) and the Dec-2025 accounts (any non-SH01 instrument behind the $10M claim; cash runway after launch). Pull the Luxembourg RCS/LBR extract for Red International Holding S.A. directly.

## Sources

Accessed 2026-10-21. Tiers: **primary** (filing, company site/app/store API, company terms), **trade** (press), **scraped** (aggregator).

1. **wishew.com homepage.** https://wishew.com — title "Wishew | Post a Move", hero "become your next self", "Get the app" CTA, no waitlist/countdown; `/api/subscribers` → 404. Tier: primary.
2. **Wishew 4.0 web bundle.** https://app.wishew.com/_expo/static/js/web/index-55e4c735641f51f04af5e4d703c7cfda.js (Last-Modified 2026-10-17 19:51:56 GMT, 9,608,737 bytes, downloaded and grepped locally) — reputation routes/strings, helpfulAwards, RP-per-dollar, threshold 300, absence of prelaunch/group/share-card strings. Tier: primary.
3. **iTunes lookup API (us/it/gb).** https://itunes.apple.com/lookup?id=6499011917&country=us — v4.0.0, released 2026-10-19T20:50:36Z; ratings 144/18/1. Tier: primary.
4. **app.wishew.com HTML.** https://app.wishew.com — bundle hash change vs 10-12 (`index-29400492…` → `index-55e4c735…`). Tier: primary.
5. **Wishew Terms & Conditions.** https://wishew.com/terms — still "Last updated: October 2026"; RP §6.2 (peer-awarded, no self-award, "cannot be purchased"), 300 RP §6.3, 10% fee §9.2; no visibility clause, no group terms, no Milestone attestation. Tier: primary.
6. **Angelo Mincuzzi, "La Dynasty dei Del Vecchio…", 2025-12-30.** https://angelomincuzzi.com/2025/12/30/la-dinasty-dei-del-vecchio-holding-italiana-per-nicoletta-zampillo-gli-affari-degli-eredi-in-lussemburgo/ — Red International Holding S.A.: Luxembourg, founded Oct 2023, "controlled by LMDV Capital", administrators Forni/Wilwert/Soulard, domiciled at W-Conseil. Tier: trade (investigative).
7. **Datocapital.lu listing for Red International Holding S.A.** https://www.datocapital.lu/companies/Red-International-Holding-Sa.html — entity exists as Luxembourg S.A.; articles modified Nov 2024, accounts filed Aug 2025 (seen via search result; detail page returned 403). Tier: scraped.
8. **Companies House filing history, WISHEW LTD (14614244).** https://find-and-update.company-information.service.gov.uk/company/14614244/filing-history — newest filing 2026-08-14 RES10/RES11; no CS01/SH01/MR01 since; AA01 year-end change to 31 Dec 2025. Tier: primary.

### Triangulation notes
- **4.0 released 2026-10-19**: iTunes lookup [3] (release timestamp), bundle replacement [2][4] and homepage/waitlist removal [1]. Three separate company surfaces. Confirmed.
- **RP shown to others**: bundle routes plus localized strings in 5 languages [2], all from one artifact. Confirmed in code, runtime unobserved. The Terms [5] say nothing about visibility, so the bundle is the only source.
- **Red International controlled by LMDV**: Mincuzzi [6] is the only source for control. Datocapital [7] independently confirms only the entity's existence, jurisdiction and filing dates. Not triangulated, so carried as (unverified).
- **No group construct**: the Terms [5] and bundle [2] agree. Both are company documents, so this is the company agreeing with itself, not independent confirmation. Consistent with every prior pass since 06-29.
