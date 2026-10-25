---
agent: bugatti
query: Wishew 4.0 VERIFY pass. Close the 10-12 map's three open items ($10M gap, LMDV transfer, RP visibility), plus Terms/launch-config drift and any group construct
date: 2026-10-21
mode: default
scope: single company (WISHEW LTD, Companies House 14614244 / wishew.com / App Store id 6499011917; founders Giacomo Vose, Vincenzo De Caro, Antonino Risicato). Sources are filings, the Luxembourg counterparty, the live web bundle, Terms and store listings. Store and bundle re-read 2026-10-23; no new reads in this rewrite.
top_finding: Wishew 4.0 hit the App Store 2026-10-19 (v4.0.0), 16 days before its own config default, and v4.0.1 followed 2026-10-23 06:43Z. The shipped code renders peer-awarded Reputation Points on other users' profiles. Under DEFAULT_APP_CONFIG, $300 of donations clears the 300-RP Funds gate with zero Helpful marks. v4.0.1 adds react-native-view-shot 6.1.1 to its licenses manifest; no share-card UI string was found. No group construct appears in any build. LMDV's shares went to a Luxembourg vehicle that one journalist reports LMDV controls.
---

**4.0 IS LIVE AND ITERATING. THIS IS A LAUNCH-WEEK READ.** App Store v4.0.0 released **2026-10-19T20:50Z**; v4.0.1 released **2026-10-23T06:43Z** on the IT/GB/DE/FR/ES/CH storefronts (US still served 4.0.0 at read time). Two releases in four days. **Three dated actions** (details in Implications):
1. **Kenneth, by 10-30 (speedrun) / 10-31 (YC):** describe Wishew as *shipped*. Drop-in text in Implications §1.
2. **Maybach, on today's 10-25 weekly:** rewrite watchlist line 51 from "not before 2026-11-05" to **on or after 2026-11-02**.
3. **ANVIL, proposed, Class C:** a weekly bundle-diff watcher. Wishew's last three product changes surfaced in its JS bundle before anywhere else.

VERIFY: (1) "Red International Holding S.A. is controlled by LMDV Capital" rests on one secondary source (Angelo Mincuzzi, 2025-12-30). (2) RP visibility and RP values are read from shipped code; a server override could change them, and no account was created. (3) react-native-view-shot appears in the 4.0.1 **licenses** chunk only; no caller was found. (4) Android 4.0 status is unconfirmed.

# Wishew 4.0 verify pass (launched mid-verification)

## Restate
Maybach queued five items off the 10-12 deep map (`areas/alt-ego/bugatti/2026-10-12-wishew-deep-map/brief.md`):
1. The $10M-announced vs ~$7.2M-filed gap.
2. Who received LMDV's shares on 2025-11-12, and whether it is an exit.
3. Whether 4.0 RP is displayed to other users.
4. Any Terms or launch-config drift.
5. Any group construct.

Mode: **default**. Nothing was signed up for, joined or contacted. All reads are Companies House, a Luxembourg registry aggregator, press, the iTunes lookup API and the publicly served web bundle at app.wishew.com.

The company being read: WISHEW LTD, incorporated 2023-01-24. Directors are **Giacomo Vose** (b. 1984, director since incorporation), **Vincenzo De Caro** and **Antonino Risicato** (both b. 1994, appointed directors 2026-03-01; De Caro is "COO" in LaPresse 2026-02-19). At the 2025-11-14 CS01 the three held **74.12%** (Vose 29.11%, De Caro 22.51%, Risicato 22.51%). Vose's PSC status ceased 2026-08-05, the day after the last allotment. Source: the 10-12 deep map [10].

Bucket rules:
- **Competitive threat:** Wishew moving into Alt. Ego's wedge (achiever-side proof, a public proof artifact, real-identity group status) or gaining speed or scale.
- **Fundraising data point:** capital, investors, filings, runway.
- **Product/positioning insight:** how the product works, what it lacks, and how it is sold.

Each finding is stated once, in one bucket. Headings state what was observed; interpretation is held for **Implications**. Tags (T#/F#/P#) let the implications cite findings.

## Findings (sorted by bucket)

### Competitive threats
- **T1. v4.0.0 shipped 16 days before the config date, with no release announcement found.**
  - v4.0.0 released **2026-10-19T20:50:36Z**. The 4.0.0 bundle's launch default was `2026-11-04T23:00Z`.
  - v4.0.1 released **2026-10-23T06:43:16Z**.
  - Entry-bundle hashes on app.wishew.com: `index-29400492…` (10-12) → `index-55e4c735…` (Last-Modified 2026-10-17 19:51Z, 9.6MB, single file) → `index-c14576c8…` (Last-Modified **2026-10-22 22:18Z**, 1.26MB entry plus 63 lazy route chunks).
  - The homepage and store listing carry no release note. The homepage countdown became "Get the app". `wishew.com/api/subscribers` (the 188K waitlist counter on 10-12) returned 404 on 10-21 and 10-23. [1][2][3][4]
- **T2. Shipped code renders a user's RP total and ledger on profiles other users can open.** Routes: `./profile/[userId]/reputation.tsx` (another user's ledger) and `./profile/reputation.tsx` (your own). Strings: `reputation_pill: "{{points}} RP"` and the empty state `"{{owner}} has no reputation yet"`. The ledger filters **All / Comments / Moves / Funds** and has a reversal state ("Taken back"). Strings ship in EN/IT/FR/DE/ES. On 10-12 this existed only as an announcement. The 4.0.1 split build still ships `reputation-*.js` chunks and still calls `hasFundraisingReputation(…, threshold)` on the Move screen. [2][9]
- **T3. A Helpful mark on a goal owner's own Move pays the owner 10 RP.** Config: `helpfulAwards.move: 10`. A Move is the owner's progress update, so this is the first RP credit to the *achiever* in any Wishew build read since 06-29. The award is triggered by a viewer marking the Move helpful. No string, route or Terms clause records that a Move or Milestone actually happened (searched: `attest`, `recognis`, `verify-move`, `confirm`). [2][5][9]
- **T4. v4.0.1 adds the capture library most React Native share cards use; no share UI was found in any build.**
  - `react-native-view-shot` v6.1.1 (MIT) appears in the 4.0.1 `licenses-*.js` chunk. The 4.0.0 bundle had zero `view-shot` hits on 10-21.
  - No share-card, story-export or "share to Instagram" string was found in the 4.0.0 bundle or the 63 fetched 4.0.1 chunks. Sharing today is through guest-mode Journey links.
  - The dependency is present; a caller (`captureRef(`) was not found. [2][9]

### Fundraising data points
- **F1. LMDV's A shares went to Red International Holding S.A. (Luxembourg) on 2025-11-12, consideration not disclosed; one journalist reports RIH is LMDV-controlled.**
  - Companies House records the transfer to **Red International Holding S.A.** (6.13% of the 2025-11-14 share count) with no consideration shown.
  - Mincuzzi (2025-12-30) describes RIH as a Luxembourg S.A. founded Oct 2023, "controlled by LMDV Capital" (Leonardo Maria Del Vecchio's family office). He names its administrators as **Nicolò Karim Forni** (an officer across the Italian LMDV companies), **Patrick Wilwert** (founder of fiduciary W-Conseil, RIH's domicile) and **Xavier Soulard**.
  - Datocapital.lu confirms the entity exists (articles modified Nov 2024, accounts filed Aug 2025); the detail page returned 403. The Luxembourg RCS/RBE extract was not read. **(unverified: one secondary source for control.)** [6][7][8]
- **F2. Filed equity totals ~$7.2M against $10M announced; the newest filing is dated 2026-08-14.**
  - Latest filings: the RES10/RES11 pair (2026-08-14) authorizing the 08-04 allotment (69,424 shares at ~$42.80, flat-to-down vs Dec 2025, post-money ~$50.6M per the 10-12 map).
  - No MR01 (charge) is registered.
  - Next hard dates: **CS01 due 2026-11-28** (current holder table, including RIH and any Vose transfer) and **Dec-2025 accounts due 2026-12-31** (cash after the build, any non-SH01 instrument).
  - Last filed accounts (FY Apr-2025): cash £554, net liabilities £866K, loss £2.39M, going concern on shareholder support. [8][10]

### Product / positioning insights
- **P1. Default config awards donors 1 RP per dollar, so three $100 donations reach the 300-RP Funds gate; Terms §6.2 says RP "cannot be purchased".** Config: `reputationPointsPerDollar: 1`, `fundraisingReputationThreshold: 300`. Support Payments credit the **donor**. Three donations at the $100 preset = 300 RP, the Funds-Function gate, with zero Helpful marks. All values are `DEFAULT_APP_CONFIG` and server-overridable. `reputationPointsPerDollar` was not found in the 63 fetched 4.0.1 chunks; whether it moved deeper or was removed is open. [2][5][9]
- **P2. RP award schedule and payout rails (default config).**
  - Goal author's Helpful on your comment: 30 RP. Third party's Helpful on your comment: 10 RP. Helpful on your Move: 10 RP. $1 donated: 1 RP.
  - RP can be reversed. Backing can be anonymous ("The owner won't see your name").
  - Payouts: `coinflow-withdraw` route chunk (Coinflow), withdrawal minimum $100 (`10000` cents), donation presets $5 / $10 / $15 / $20 / $25 / $50 / $100, platform fee 10% (Terms §9.2; the 2024 Business Wire release said 12%). [2][5][9]
- **P3. Zero group, circle, crew, squad, cohort, rank or leaderboard constructs in 4.0.0, 4.0.1 or the Terms.** Both 4.0.1 "leaderboard" hits are adblock selectors in a vendored list. Every pass since 06-29 returns the same result. [2][5][9]
- **P4. The homepage sells "Post a Move" behind a QR code; the app nudges viewers to request the next Move.** Title "Wishew | Post a Move", hero "become your next self", CTA → app.wishew.com/get-app (QR, no store badges), five locales. A "shake" prompt ("Waiting for Move {{number}}" / "Curious…") lets someone watching a Journey ask the owner for the next update. [1][2]
- **P5. US ratings held at 144 (avg 4.08) from 10-12 through 10-23, across the relaunch.** iTunes lookup counts:

| Storefront | 10-12 | 10-21 | 10-23 |
|---|---|---|---|
| US | 144 | 144 | **144** (avg 4.08) |
| IT | 16 | 18 | 17 |
| GB | — | 1 | 2 |
| ES | — | — | 1 |
| CH | — | — | 1 |
| DE | — | — | 0 |
| FR | — | — | 0 |

IT read 18 then 17, most likely a per-version or regional count artifact rather than a deleted rating. [3]

## Structured data

```json
{
  "company": {"name": "WISHEW LTD", "ch_number": "14614244", "founders": [{"name": "Giacomo Vose", "pct_2025_11_14": 29.11, "director_since": "2023-01-24", "psc_ceased": "2026-08-05"}, {"name": "Vincenzo De Caro", "pct_2025_11_14": 22.51, "role_press": "COO (LaPresse 2026-02-19)", "director_since": "2026-03-01"}, {"name": "Antonino Risicato", "pct_2025_11_14": 22.51, "director_since": "2026-03-01"}]},
  "rounds": [],
  "investor_moves": [
    {"investor": "Red International Holding S.A. (Luxembourg S.A., founded Oct 2023; admins Forni/Wilwert/Soulard; domiciled W-Conseil)", "action": "transferee of LMDV's Wishew A shares (6.13%) 2025-11-12; reported 'controlled by LMDV Capital' by one secondary (Mincuzzi 2025-12-30); consideration undisclosed", "company": "Wishew", "date": "2026-10-21"}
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
    "b_peer_attested_status": "FIRED, shipped, helper axis; partial achiever credit via helpfulAwards.move",
    "c_real_identity_group_status": "NOT FIRED"
  },
  "next_hard_dates": {"post_launch_recheck": "2026-11-02", "cs01_due": "2026-11-28", "accounts_due": "2026-12-31"}
}
```

## Implications for Alt. Ego

**Tripwire calls**

| Tripwire | Status | Basis |
|---|---|---|
| (a) a public, legible proof artifact that leaves the app | **NOT FIRED, closer than on 10-21** | T4: capture library shipped in 4.0.1, no caller found. |
| (b) peer-attested or verified status | **FIRED in shipped form, helper axis** | T2: public RP. T3: 10 RP to a Move's author is the first achiever credit, but nothing attests the Move is true. |
| (c) real-identity group status | **NOT FIRED** | P3 |

**1. Competitor answer for speedrun (due 10-30) and YC (due 10-31). Owner: Kenneth.** Both 10-18 drafts (`2026-10-18-yc-speedrun-drafts-retention-benchmarks`) describe Wishew as pre-launch. Replace the Wishew line with this (61 words; facts from T1/T2/T3/P1/P3/F2):

> Wishew (London, ~$7.2M raised from Italian family offices) relaunched Oct 19 as a "social network for becoming": public goals, with reputation points awarded for being *helpful*. $300 in donations unlocks its fundraising tier, and there are no groups. Nothing attests that a goal was hit. Alt. Ego is the proof layer: status you can't buy, only prove, earned inside a real-identity Brotherhood.

Leave the 144 US ratings out of the YC answer. It reads as punching down, and the contrast lands without it.

**2. Move the re-check up. Owner: Maybach, on the 10-25 weekly.** Watchlist line 51 says "do not run before 2026-11-05 … Maybach promotes it to the top on the 11-08 weekly". Rewrite to "run on or after **2026-11-02** (D+14 from the 10-19 release); promote on the **11-01** weekly". Add two questions: does `captureRef(` now have a caller outside list internals, and is `reputationPointsPerDollar` still present.

**3. Watch the bundle, not the press. Proposed to ANVIL, Class C, no model.** 4.0 shipped 16 days early with no announcement (T1), the view-shot dependency appeared four days later (T4), and the RP-for-dollars rate is visible only in config (P1). All three surfaced in `app.wishew.com` JS first. Spec for a weekly watcher:
- Fetch `app.wishew.com`, parse the entry `index-*.js`, crawl `_expo/static/js/web/*.js` chunk references recursively. The single-pass crawl reached 63 chunks, 1.9MB of a ~9.6MB app.
- Grep: `captureRef(`, `share.*story|instagram`, `attest|recogni[sz]e|verified.*(move|milestone)|confirm.*(move|milestone)`, `group|circle|crew|squad|cohort`, `reputationPointsPerDollar`.
- On a hit that wasn't there last run, write one line to `inbox.md`.

Cost: a curl loop instead of a ~150K-token bugatti run, and it catches tripwire (a) or achiever attestation the week it ships.

**4. Positioning: "status you can't buy" now has a named counterexample (P1).** Under Wishew's shipped defaults, $300 in donations equals the RP that unlocks fundraising, while its own Terms §6.2 say RP "cannot be purchased". This is our reading of the config, not a Wishew claim, and a server override could close it. Two calls:
- **(a) Write "no money → status path, ever" into the Prove spec as a hard rule:** no paid boosts, no donor badges, no tip-weighted rank. Wishew can't copy it without unwinding the 10% fee that is its only revenue line (P2).
- **(b) Plan as if Wishew ships a share card by the 11-02 re-check (T4).** Alt. Ego's artifact then can't win on being a card. It wins on what the card certifies: who attested, how many real-identity peers, from which Brotherhood. Wishew has no attestation primitive (T3) and no groups (P3), so matching that means building two systems, not one screen.

**5. Fundraising: Wishew is a funded comp, not a scale comp (F1/F2/P5).** If an investor asks "isn't this Wishew?", the line is: Vose, De Caro and Risicato have raised ~$7.2M over 30 months from Italian family-office money (LMDV via RIH, per one source) and hold 144 US ratings after a relaunch. The category is fundable and nobody has won it. Keep the "investor exited" line withdrawn while Mincuzzi's claim stands. **Reinstate it** if either shows a third party:
- the **2026-11-28 CS01** shows a non-LMDV holder of the RIH block or a cash consideration;
- an LBR (lbr.lu) RCS/RBE read on Red International Holding S.A. shows a beneficial owner outside the Del Vecchio family.

**6. No change to the bet.** Nothing was written to `areas/alt-ego/state.md` or `compass.md`.

## Where I'm uncertain
- **Who controls Red International** rests on Mincuzzi alone (F1). Even an intra-group transfer could carry an economic exit through the consideration, and no filing read here discloses one.
- **Code is not runtime.** RP values, the $1 = 1 RP rate and the reputation UI are server-overridable defaults. No account was created (standing rule). The 4.0.1 crawl reached 63 first-level chunks (1.9MB); strings missing from them, such as `reputationPointsPerDollar` and `reputation_pill`, may sit in deeper chunks, so absence in 4.0.1 is not evidence of removal.
- **react-native-view-shot** in a licenses manifest proves the dependency ships, not that a share feature exists (T4).
- **Android** 4.0 status is unconfirmed; the Play fetch was truncated.
- **Homepage change date** brackets only to 10-12 → 10-21; Wayback was unreachable from this box.

## Next pass
- **2026-11-02 post-launch re-check:** all storefronts plus the Play install band, RP visibility via guest-mode links, a recursive chunk crawl for the §3 strings, the "shake" mechanic in guest mode.
- **After 2026-11-28 / 2026-12-31:** read the CS01 (RIH holding, Vose's post-August position) and the Dec-2025 accounts. Pull the LBR extract for Red International Holding S.A.

## Sources

Accessed 2026-10-21; [3] and [9] re-read 2026-10-23. Tiers: **primary** (filing, company site/app/store API, company terms), **trade** (press), **scraped** (aggregator), **internal** (prior bugatti brief).

1. **wishew.com homepage.** https://wishew.com. Title "Wishew | Post a Move", "Get the app" CTA; `/api/subscribers` → 404 (10-21 and 10-23). Tier: primary.
2. **Wishew 4.0.0 web bundle.** https://app.wishew.com/_expo/static/js/web/index-55e4c735641f51f04af5e4d703c7cfda.js (Last-Modified 2026-10-17 19:51:56 GMT, 9,608,737 bytes, grepped locally). Reputation routes/strings, helpfulAwards, RP-per-dollar, threshold 300, no group/share strings. Tier: primary.
3. **iTunes lookup API, id 6499011917** (us/it/gb on 10-21; us/it/gb/de/fr/es/ch on 10-23). https://itunes.apple.com/lookup?id=6499011917&country=us. v4.0.0 2026-10-19T20:50:36Z; v4.0.1 2026-10-23T06:43:16Z; ratings per P5. Tier: primary.
4. **app.wishew.com HTML.** Entry-bundle hash history `index-29400492…` → `index-55e4c735…` → `index-c14576c8…`. Tier: primary.
5. **Wishew Terms & Conditions.** https://wishew.com/terms. "Last updated: October 2026"; RP §6.2 (peer-awarded, no self-award, "cannot be purchased"), 300 RP §6.3, 10% fee §9.2; no visibility, group or attestation clause. Tier: primary.
6. **Angelo Mincuzzi, "La Dynasty dei Del Vecchio…", 2025-12-30.** https://angelomincuzzi.com/2025/12/30/la-dinasty-dei-del-vecchio-holding-italiana-per-nicoletta-zampillo-gli-affari-degli-eredi-in-lussemburgo/. RIH: Luxembourg, Oct 2023, "controlled by LMDV Capital", administrators, W-Conseil domicile. Tier: trade (investigative).
7. **Datocapital.lu, Red International Holding S.A.** https://www.datocapital.lu/companies/Red-International-Holding-Sa.html. Entity exists; articles modified Nov 2024; accounts filed Aug 2025 (search snippet; detail page 403). Tier: scraped.
8. **Companies House filing history, WISHEW LTD (14614244).** https://find-and-update.company-information.service.gov.uk/company/14614244/filing-history. Newest filing 2026-08-14 RES10/RES11; no CS01/SH01/MR01 since; year-end moved to 31 Dec 2025. Tier: primary.
9. **Wishew 4.0.1 web bundle (code-split).** https://app.wishew.com/_expo/static/js/web/index-c14576c84a9bf34dc73a37c253d78080.js (Last-Modified 2026-10-22 22:18:09 GMT, 1,261,674 bytes) plus 63 referenced chunks (1,884,774 bytes), including `reputation-*.js`, `coinflow-withdraw-*.js` and `licenses-*.js` (react-native-view-shot 6.1.1). Tier: primary.
10. **Bugatti, Wishew deep map, 2026-10-12.** `areas/alt-ego/bugatti/2026-10-12-wishew-deep-map/brief.md`. Directors and appointment dates (Companies House officers/PSC), 2025-11-14 CS01 cap table, 08-04 allotment price, FY Apr-2025 accounts, LaPresse 2026-02-19 role. Tier: internal (built on primary filings).

### Triangulation notes
- **4.0 shipped 10-19, 4.0.1 on 10-23:** store API [3], bundle replacements [2][4][9] and waitlist removal [1] are separate company surfaces. Confirmed.
- **RP shown to others:** one artifact [2] in five locales, with route chunks persisting in [9]. Confirmed in code; runtime unobserved.
- **RIH controlled by LMDV:** Mincuzzi [6] alone; [7] confirms only that the entity exists. Unverified.
- **No groups / no share UI:** [2], [5] and [9] agree, but all are company documents, so the company is agreeing with itself. The view-shot dependency [9] is the first contrary leading signal.
- **Founders and holdings:** Companies House officers/CS01 via [10], matched there to Business Wire 2024 and LaPresse 2026 names and ages. Confirmed.
