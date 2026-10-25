---
agent: bugatti
query: Wishew 4.0 VERIFY pass. Close the 10-12 map's three open items ($10M gap, LMDV transfer, RP visibility), plus Terms/launch-config drift and any group construct
date: 2026-10-21
mode: default
scope: single company (WISHEW LTD, Companies House 14614244 / wishew.com / App Store id 6499011917). Sources are filings, the Luxembourg counterparty, the live web bundle, Terms and store listings. Store and bundle re-read 2026-10-23 for this autoresearch rewrite.
top_finding: Wishew 4.0 shipped on the App Store 2026-10-19 (v4.0.0), 16 days before its own config default, and 4.0.1 followed 2026-10-23 06:43Z. The shipped app shows peer-awarded Reputation Points on public profiles. The default config lets a donor earn the 300-RP Funds gate for $300. The 4.0.1 build adds react-native-view-shot 6.1.1, the usual library for share cards, but no share-card UI string was found. There is still no group construct. The LMDV share transfer went to a Luxembourg vehicle that one journalist says LMDV controls.
---

**4.0 IS LIVE AND ITERATING. THIS IS A LAUNCH-WEEK READ.** App Store v4.0.0 released **2026-10-19T20:50Z**, and v4.0.1 released **2026-10-23T06:43Z** (IT/GB/DE/FR/ES/CH storefronts; the US storefront still showed 4.0.0 at read time). That is two releases in four days. **Three dated actions follow from it** (details in Implications):
1. **Kenneth, by 10-30/10-31:** describe Wishew as *shipped* in the speedrun and YC competitor answers. Drop-in text is in Implications §1.
2. **Maybach, on the 10-25 weekly:** move the post-launch re-check from "not before 2026-11-05" to **2026-11-02**.
3. **ANVIL, proposed, Class C:** a bundle-diff tripwire watcher. The 4.0.1 dependency change is the kind of signal Wishew does not announce.

VERIFY: (1) "Red International Holding S.A. is controlled by LMDV Capital" has one secondary source (Mincuzzi, 2025-12-30). (2) RP visibility and the RP config are read from shipped code. A server override could change them at runtime, and no account was created. (3) react-native-view-shot appears in the 4.0.1 **licenses** chunk. Nothing read here shows a UI that uses it. (4) Android 4.0 status is unconfirmed.

# Wishew 4.0 verify pass (launched mid-verification)

## Restate
Maybach queued five items off the 10-12 deep map (`areas/alt-ego/bugatti/2026-10-12-wishew-deep-map/brief.md`):
1. The $10M-announced vs ~$7.2M-filed gap.
2. Who received LMDV's shares on 2025-11-12, and whether it is an exit.
3. Whether 4.0 RP is displayed to other users.
4. Any Terms or launch-config drift.
5. Any group construct.

Mode: **default**. Nothing was signed up for, joined or contacted. All reads are filings, registries, press, store APIs and the publicly served web bundle.

Bucket rules for this brief:
- **Competitive threat:** Wishew moving into Alt. Ego's wedge (achiever-side proof, a public proof artifact, real-identity group status) or gaining speed or scale.
- **Fundraising data point:** capital, investors, filings, runway.
- **Product/positioning insight:** how the product works, what it lacks, and how it is sold.

Missing features are filed as product facts, not threats. Interpretation is kept in **Implications**. Findings carry tags (T#/F#/P#) so the implications can cite them.

## Findings (sorted by bucket)

### Competitive threats
- **T1. Wishew ships ahead of its own dates and doesn't announce it.**
  - v4.0.0 released **2026-10-19T20:50:36Z**. The config default was `2026-11-04T23:00Z`, so it shipped 16 days early.
  - v4.0.1 released **2026-10-23T06:43:16Z**.
  - Web bundles: `index-29400492…` (10-12) → `index-55e4c735…` (Last-Modified 2026-10-17 19:51Z, 9.6MB, single file) → `index-c14576c8…` (Last-Modified **2026-10-22 22:18Z**, 1.26MB entry plus 63 lazy route chunks).
  - No release announcement was found on the homepage or store listing. The homepage swapped its countdown for "Get the app", and `wishew.com/api/subscribers` (the 188K waitlist counter on 10-12) returns 404 on both 10-21 and 10-23. [1][2][3][4]
- **T2. Peer-awarded status is on public profiles in shipped code.** Profile routes are `./profile/[userId]/reputation.tsx` (another user's ledger) and `./profile/reputation.tsx` (your own). Strings: `reputation_pill: "{{points}} RP"` and the empty state `"{{owner}} has no reputation yet"`. The ledger filters by **All / Comments / Moves / Funds** and has a reversal state ("Taken back"). The strings ship in EN/IT/FR/DE/ES. On 10-12 this was announced only. The 4.0.1 split build ships `reputation-*.js` route chunks and still reads `fundraisingReputationThreshold` in the Move screen (`hasFundraisingReputation(…, threshold)`). [2][9]
- **T3. Goal owners now earn status for their own progress.** The config has `helpfulAwards.move: 10`. A Move is the goal owner's own progress update, so a Helpful mark on it gives the *achiever* 10 RP. This is the first achiever-side status credit in any Wishew build since 06-29. It measures whether a viewer found the Move helpful, not whether the Move happened. No string, route or Terms clause confirms that a Move or Milestone is real (searched: attest, recognis, verify-move, confirm). [2][5][9]
- **T4. The 4.0.1 build adds the standard capture library behind share cards.** `react-native-view-shot` v6.1.1 (MIT) appears in the 4.0.1 `licenses-*.js` chunk. On 10-21 the 4.0.0 bundle had zero view-shot hits. No share-card, story-export or "share to Instagram" UI string was found in the 63 fetched chunks. The library ships; a feature using it is not observed. [9]

### Fundraising data points
- **F1. The LMDV transferee is reported as LMDV-controlled; the price is undisclosed.**
  - Companies House records that LMDV's A shares moved to **Red International Holding S.A.** on 2025-11-12. No consideration is shown.
  - Angelo Mincuzzi (investigative, 2025-12-30) describes RIH as a Luxembourg S.A. founded Oct 2023, "controlled by LMDV Capital". He names its administrators as **Nicolò Karim Forni** (an officer across the Italian LMDV companies), **Patrick Wilwert** (founder of fiduciary W-Conseil, RIH's domicile) and **Xavier Soulard**.
  - Datocapital.lu confirms the entity exists (articles modified Nov 2024, accounts filed Aug 2025). The detail page returned 403. The Luxembourg RCS/RBE extract was not read. **(unverified: one secondary source for control.)** [6][7][8]
- **F2. Filed equity is about $7.2M against $10M announced, with no new filings since 2026-08-14.**
  - Latest filings: the RES10/RES11 pair (2026-08-14) authorizing the 08-04 allotment.
  - No MR01 (charge) is registered.
  - Next hard dates: **CS01 due 2026-11-28** (it will show the current holder table, including RIH), and **Dec-2025 accounts due 2026-12-31** (cash after the build, any non-SH01 instrument).
  - The last filed accounts (FY Apr-2025, per the 10-12 map): cash £554, net liabilities £866K, loss £2.39M, going concern on shareholder support. [8]

### Product / positioning insights
- **P1. Under default config, status can be bought.** Config: `reputationPointsPerDollar: 1`, `fundraisingReputationThreshold: 300`. Support Payments award the **donor** 1 RP per dollar. Three donations at the $100 preset = 300 RP, which is the Funds-Function gate, with zero Helpful marks. Terms §6.2 says RP "cannot be purchased". All values are `DEFAULT_APP_CONFIG` and server-overridable. The `reputationPointsPerDollar` string was not found in the 63 fetched 4.0.1 chunks, so whether it moved or was removed is open. [2][5][9]
- **P2. Full RP award schedule (default config).**
  - Goal author's Helpful on your comment: 30 RP.
  - Third party's Helpful on your comment: 10 RP.
  - Helpful on your Move: 10 RP.
  - $1 donated: 1 RP.
  - RP can be reversed. Backing can be anonymous ("The owner won't see your name").
  - Payout rails: `coinflow-withdraw` route chunk (Coinflow), withdrawal minimum $100 (`10000` cents), donation presets $5–$100, platform fee 10% (Terms §9.2). [2][5][9]
- **P3. No group construct.** No group, circle, crew, squad, cohort, rank or leaderboard construct appears in the 4.0.0 bundle, the 4.0.1 chunks or the Terms. Both 4.0.1 "leaderboard" hits are adblock selectors in a vendored list. Every pass since 06-29 agrees. [2][5][9]
- **P4. No share artifact.** No share-card or story-export UI string was found. Sharing is through guest-mode links only. See T4 for the dependency that could change this. [2][9]
- **P5. Distribution surface.** The homepage reads "Wishew | Post a Move", hero "become your next self", CTA → app.wishew.com/get-app (a QR code, no store badges). Five locales. A "shake" viewer prompt ("Waiting for Move {{number}}" / "Curious…") nudges people watching someone's Journey to ask for the next Move. [1][2]
- **P6. No early traction in ratings.** iTunes lookup counts by storefront:

| Storefront | 10-12 | 10-21 | 10-23 |
|---|---|---|---|
| US | 144 | 144 | **144** (avg 4.08) |
| IT | 16 | 18 | 17 |
| GB | — | 1 | 2 |
| ES | — | — | 1 |
| CH | — | — | 1 |
| DE | — | — | 0 |
| FR | — | — | 0 |

US ratings have not moved in 11 days, across a relaunch. IT reads 17 after reading 18, which looks like a per-version or regional count artifact, not a real drop. [3]

## Structured data

```json
{
  "rounds": [],
  "investor_moves": [
    {"investor": "Red International Holding S.A. (Luxembourg S.A., founded Oct 2023; admins Forni/Wilwert/Soulard; domiciled W-Conseil)", "action": "transferee of LMDV's Wishew A shares 2025-11-12; reported 'controlled by LMDV Capital' by one secondary (Mincuzzi 2025-12-30); consideration undisclosed", "company": "Wishew", "date": "2026-10-21"}
  ],
  "releases": [
    {"version": "4.0.0", "date": "2026-10-19T20:50:36Z", "vs_config_default_days": -16},
    {"version": "4.0.1", "date": "2026-10-23T06:43:16Z", "storefronts": ["it","gb","de","fr","es","ch"], "note": "US still 4.0.0 at read; bundle code-split 2026-10-22 22:18Z; adds react-native-view-shot 6.1.1 to licenses"}
  ],
  "store_metrics_2026_10_23": {"us": [144, 4.08], "it": [17, 5.0], "gb": [2, 5.0], "es": [1, 5.0], "ch": [1, 5.0], "de": [0, null], "fr": [0, null]},
  "app_config_4_0": {
    "fundraisingReputationThreshold": 300,
    "reputationPointsPerDollar": 1,
    "helpfulAwards": {"commentByAuthor": 30, "commentByThirdParty": 10, "move": 10},
    "withdrawal_min_cents": 10000,
    "donation_predefined_amounts": [5, 10, 15, 20, 25, 50, 100],
    "platform_fee_pct": 10,
    "payout_provider_route": "coinflow-withdraw",
    "source": "DEFAULT_APP_CONFIG in bundle index-55e4c735 (4.0.0), server-overridable; threshold still referenced in 4.0.1 chunks"
  },
  "tripwires": {
    "a_public_proof_artifact": "NOT FIRED; leading indicator: view-shot dependency added in 4.0.1",
    "b_peer_attested_status": "FIRED, shipped, helper-axis; partial achiever credit via helpfulAwards.move",
    "c_real_identity_group_status": "NOT FIRED"
  },
  "next_hard_dates": {"post_launch_recheck": "2026-11-02", "cs01_due": "2026-11-28", "accounts_due": "2026-12-31"}
}
```

## Implications for Alt. Ego

**Tripwire calls**

| Tripwire | Status | Basis |
|---|---|---|
| (a) a public, legible proof artifact that leaves the app | **NOT FIRED, closer than on 10-21** | P4: no share UI. T4: the capture library shipped in 4.0.1. |
| (b) peer-attested or verified status | **FIRED in shipped form, helper axis** | T2: public RP. T3: 10 RP to a Move's author is the first achiever credit, but nothing attests that a Move is true. |
| (c) real-identity group status | **NOT FIRED** | P3 |

**1. Competitor answer for speedrun (due 10-30) and YC (due 10-31). Owner: Kenneth.** Both 10-18 drafts (`2026-10-18-yc-speedrun-drafts-retention-benchmarks`) were written while Wishew was pre-launch. Replace the Wishew line with this (58 words, facts from T1/T2/P1/P3/P6/F2):

> Wishew (UK, ~$7.2M raised) relaunched Oct 19 as a "social network for becoming": public goals, with peer-awarded reputation for being *helpful*. Its reputation is partly bought (a $300 donation unlocks fundraising) and is solo-only. Nothing attests that a goal was actually hit. Alt. Ego is the proof layer: status you can't buy, only prove, earned inside a real-identity Brotherhood.

Don't cite "144 US ratings" in a YC answer. It reads as punching down, and it isn't needed to make the point.

**2. Move the re-check up. Owner: Maybach, on the 10-25 weekly.** Watchlist line 51 says "do not run before 2026-11-05 … Maybach promotes it to the top on the 11-08 weekly". Rewrite it to "run on or after **2026-11-02** (D+14 from the 10-19 release); promote on the **11-01** weekly". Add two questions to it: did `react-native-view-shot` get a caller (`captureRef(` outside list internals), and is `reputationPointsPerDollar` still present.

**3. Watch the code, not the announcements. Proposed to ANVIL, Class C, no model.** Wishew shipped 4.0 sixteen days early with no announcement, and added a capture library four days later. Every move that matters to the wedge showed up in the bundle first. Proposed spec for a weekly watcher:
- Fetch `app.wishew.com`, parse the entry `index-*.js`, crawl `_expo/static/js/web/*.js` chunk references recursively. The single-pass crawl got 63 chunks, 1.9MB of a ~9.6MB app.
- Grep for: `captureRef(`, `share.*story|instagram`, `attest|recogni[sz]e|verified.*(move|milestone)|confirm.*(move|milestone)`, `group|circle|crew|squad|cohort`, `reputationPointsPerDollar`.
- On a new hit since the last run, write one line to `inbox.md`.

This replaces a bugatti run (~150K tokens) with a curl loop, and catches tripwire (a) or achiever attestation the week it ships.

**4. Positioning: "status you can't buy" is now a contrast that holds up (P1).** Under Wishew's shipped defaults, $300 in donations equals the RP needed to unlock fundraising, while its own Terms §6.2 say RP "cannot be purchased". This is our reading of the config, not a claim Wishew makes, and a server override could close it. Two calls:
- **(a) Write "no money → status path, ever" into the Prove spec as a hard rule.** That covers paid boosts, donor badges and tip-weighted rank. It is the one thing Wishew's model can't copy without unwinding its 10% fee economics (P2).
- **(b) Assume Wishew ships a share card within weeks (T4).** If it does, Alt. Ego's proof artifact can't be differentiated by being a card. It has to be differentiated by what the card *certifies*: who attested, how many real-identity peers, from which Brotherhood. Wishew has no attestation primitive (T3) and no groups (P3), so it can't put either on a card without building two new systems.

**5. Fundraising: Wishew is a funded comp, not a scale comp (F1/F2/P6).** If an investor asks "isn't this Wishew?", the defensible line is: a Del Vecchio-orbit family-office-backed UK company has spent ~$7.2M over 30 months on this category and holds 144 US ratings. The category is fundable, and nobody has won it. Keep the "investor exited" limiter withdrawn while Mincuzzi's claim stands. **Reinstate it** if either of these shows a third party:
- the **2026-11-28 CS01** shows a cash consideration or a non-LMDV holder;
- an LBR (lbr.lu) RCS/RBE read on Red International Holding S.A. shows a third-party beneficial owner.

The next pass should pull that LBR read.

**6. No change to the bet.** Nothing was written to `areas/alt-ego/state.md` or `compass.md`.

## Where I'm uncertain
- **Who controls Red International** rests on one journalist (F1). Even an intra-group transfer could carry an economic exit through the consideration, and no filing read here discloses one.
- **Code is not runtime.** RP values, the $1 = 1 RP rate and the reputation UI are server-overridable defaults. No account was created (standing rule). The 4.0.1 crawl reached 63 first-level chunks (1.9MB). Strings absent from those chunks, such as `reputationPointsPerDollar` and `reputation_pill`, may sit in deeper chunks, so absence in 4.0.1 is not evidence of removal.
- **react-native-view-shot** is in a licenses manifest, which proves the dependency ships, not that a share feature exists (T4).
- **Android** 4.0 status is unconfirmed. The Play fetch was truncated.
- **Homepage change date** can only be bracketed to 10-12 → 10-21. Wayback is unreachable from this box.

## Next pass
- **2026-11-02 post-launch re-check** (after Maybach's date fix): all storefronts plus the Play band, RP visibility via guest-mode links, a deep chunk crawl for the item 3 strings, and the "shake" mechanic in guest mode.
- **After 2026-11-28 / 2026-12-31:** read the CS01 (RIH holding, Vose's transfer) and the Dec-2025 accounts. Pull the LBR extract for Red International Holding S.A.

## Sources

Accessed 2026-10-21; [3] and [9] re-read 2026-10-23. Tiers: **primary** (filing, company site/app/store API, company terms), **trade** (press), **scraped** (aggregator).

1. **wishew.com homepage.** https://wishew.com. Title "Wishew | Post a Move", "Get the app" CTA; `/api/subscribers` → 404 (10-21 and 10-23). Tier: primary.
2. **Wishew 4.0.0 web bundle.** https://app.wishew.com/_expo/static/js/web/index-55e4c735641f51f04af5e4d703c7cfda.js (Last-Modified 2026-10-17 19:51:56 GMT, 9,608,737 bytes, grepped locally). Reputation routes/strings, helpfulAwards, RP-per-dollar, threshold 300, no group/share strings. Tier: primary.
3. **iTunes lookup API, id 6499011917** (us/it/gb on 10-21; us/it/gb/de/fr/es/ch on 10-23). https://itunes.apple.com/lookup?id=6499011917&country=us. v4.0.0 2026-10-19T20:50:36Z; v4.0.1 2026-10-23T06:43:16Z; ratings per P6. Tier: primary.
4. **app.wishew.com HTML.** Entry-bundle hash history `index-29400492…` → `index-55e4c735…` → `index-c14576c8…`. Tier: primary.
5. **Wishew Terms & Conditions.** https://wishew.com/terms. "Last updated: October 2026"; RP §6.2 (peer-awarded, no self-award, "cannot be purchased"), 300 RP §6.3, 10% fee §9.2; no visibility, group or attestation clause. Tier: primary.
6. **Angelo Mincuzzi, "La Dynasty dei Del Vecchio…", 2025-12-30.** https://angelomincuzzi.com/2025/12/30/la-dinasty-dei-del-vecchio-holding-italiana-per-nicoletta-zampillo-gli-affari-degli-eredi-in-lussemburgo/. RIH: Luxembourg, Oct 2023, "controlled by LMDV Capital", administrators, W-Conseil domicile. Tier: trade (investigative).
7. **Datocapital.lu, Red International Holding S.A.** https://www.datocapital.lu/companies/Red-International-Holding-Sa.html. Entity exists; articles modified Nov 2024; accounts filed Aug 2025 (search snippet; detail page 403). Tier: scraped.
8. **Companies House filing history, WISHEW LTD (14614244).** https://find-and-update.company-information.service.gov.uk/company/14614244/filing-history. Newest filing 2026-08-14 RES10/RES11; no CS01/SH01/MR01 since; year-end moved to 31 Dec 2025. Tier: primary.
9. **Wishew 4.0.1 web bundle (code-split).** https://app.wishew.com/_expo/static/js/web/index-c14576c84a9bf34dc73a37c253d78080.js (Last-Modified 2026-10-22 22:18:09 GMT, 1,261,674 bytes) plus 63 referenced chunks (1,884,774 bytes), including `reputation-*.js`, `coinflow-withdraw-*.js` and `licenses-*.js` (react-native-view-shot 6.1.1). Tier: primary.

### Triangulation notes
- **4.0 shipped 10-19, 4.0.1 on 10-23:** store API [3], bundle replacements [2][4][9] and waitlist removal [1]. These are separate company surfaces. Confirmed.
- **RP shown to others:** one artifact [2] in five locales, with route chunks persisting in [9]. Confirmed in code; runtime unobserved.
- **RIH controlled by LMDV:** Mincuzzi [6] alone. [7] confirms only that the entity exists. Unverified.
- **No groups / no share UI:** [2], [5] and [9] agree, but they are all company documents, so the company is agreeing with itself. The view-shot dependency [9] is the first contrary leading signal.
