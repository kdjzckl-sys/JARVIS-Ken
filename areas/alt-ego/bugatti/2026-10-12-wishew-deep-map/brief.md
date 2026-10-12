---
agent: bugatti
query: Profile Wishew (@itswishew, IG ad "the first social network of becoming... go public with your journey") and run it against the standing wedge tripwires
date: 2026-10-12
mode: default
scope: single company (Wishew / WISHEW LTD), direct-adjacent to Higher-Self + Brotherhood; product, stage, scale, funding (filings), team, tripwires
top_finding: Wishew is real and funded, but filings show ~$7.2M paid in over 30 months, not the "$10M pre-seed" of 2024 ($2.66M at the announcement). Its headline investor (Del Vecchio / LMDV) transferred out on 2025-11-12. It is relaunching as "4.0, the first social network for becoming" around 2026-11-05, with peer-awarded Reputation Points. Tripwire (b) fires in announced form, on the helper axis rather than the achiever axis.
---

**TRIPWIRE (b) FIRES, ANNOUNCED BUT NOT SHIPPED.** Wishew 4.0's Reputation Points are status that **other users award** ("Recognize as helpful"; self-award barred). The status **gates money**: 300 RP plus identity verification unlocks receiving Support Payments. Source: Wishew Terms, "Last updated: October 2026". The in-app launch config defaults to 2026-11-04T23:00Z. RP attests that you **helped someone else**, not that **you did what you said**. Tripwire (a) does not fire: Journeys are public and linkable, but every Update is self-reported. Tripwire (c) does not fire: there is no group construct anywhere.

VERIFY: (1) the $10M-vs-$2.66M gap: the SH01 "Amount paid" reading plus share premium in the accounts, and whether any instrument outside SH01s could carry the rest. (2) That LMDV's 2025-11-12 transfer was an exit to Red International Holding S.A. and not an intra-family re-papering. This rests on one CS01, and the counterparty is unidentified. (3) That 4.0 RP is visible to other users at all. The Terms define RP but do not say it is displayed.

# Wishew: deep map

## Restate
PRISM routed item 5 of Kenneth's Instagram-saves sweep: an ad from @itswishew captioned "the first social network of becoming… go public with your journey". The ask was to confirm the company exists from a primary source independent of the ad, and to verify the real handle and domain. Then recover the product, core loop, stage, scale, funding, team, and which Alt. Ego world it collides with. Then run it against the three standing wedge tripwires: (a) a public, legible proof artifact that leaves the app; (b) peer-attested or otherwise verified status; (c) real-identity group status. Mode: **default**. Findings below are source-says only; judgment is confined to Implications. Instagram is login-walled from here and was not used except to record that it is blocked. Nothing was signed up for, joined or contacted.

## Findings (sorted by bucket)

### Competitive threats
1. **Wishew is a real operating company, independent of the ad.** WISHEW LTD is Companies House no. 14614244, incorporated 2023-01-24, active, SIC 62012, registered at 167-169 Great Portland Street, London W1W 5PF. The FY to 30 Apr 2025 accounts list 100% subsidiaries **Wishew Inc (Delaware)** and **Wishew SRL (Italy)**. The Oct 2026 Terms name Wishew Ltd as provider for UK/EU users and Wishew Inc for US users. The app has been live on the App Store since **2024-04-29** (id 6499011917, seller WISHEW LTD, current v3.0.4 released 2026-08-10) and on Play as `com.wishew.app` (updated 2026-08-07). The domain is **wishew.com**: it is the App Store developer site, the TikTok bio link, and the Terms and privacy host. [1][3][4][6][7][12][13][15]
2. **4.0 is a full relaunch around "becoming" with a hard date in the code.** The live web-app bundle (Expo build, `Last-Modified: 2026-09-07`) contains a prelaunch screen:
   - Status line: "Wishew is getting rebuilt. 4.0 is coming in early November."
   - Title: "THE FIRST SOCIAL NETWORK FOR BECOMING."
   - Body: "Set a Goal. Make Moves. Get unstuck. Help others."
   - Countdown: "OPENS IN". The remote-config default `prelaunch_opens_at` = **2026-11-04T23:00:00.000Z** (00:00 Rome time, 5 Nov). The notice and countdown flags default to false and can be overridden server-side.
   - Legacy note: "Wishew 4.0 starts from Goals. Past campaigns and posts won't carry over. Your account, username and Wallet stay with you."
   
   The homepage meta description reads "Wishew is the social network of becoming." Its "Join waitlist" button links to app.wishew.com/signup/. [1][5]
3. **The 4.0 core loop, as written in the Terms (Oct 2026).**
   - **Posting:** a user publishes a **Goal** (alias "Wish"). A **Journey** is "the public record of a Goal over time". **Updates** are typed **Progress Update / Milestone / Challenge** (the last is a setback). The homepage calls them "Moves". Users can ask to "Get unstuck" in four modes: Advice, Contacts, Motivation, Skills.
   - **Who sees it:** "Goals, Journeys and Updates are publicly available in accordance with the visibility functionality".
   - **Status:** **Reputation Points**, "awarded when another User recognises a contribution as helpful… A User cannot directly award RP to themselves". "Qualifying interactions may include making a Support Payment."
   - **What status buys:** **300 RP** is the threshold to activate the Funds Function (receiving voluntary Support Payments). It also requires identity verification, payment-provider onboarding, and sanctions and fraud screening. One funded Goal is allowed at a time, and the platform fee is **10%**.
   - **Verification of progress:** none described. "Wishew does not routinely verify or supervise every expenditure."
   - **Eligibility:** 18+ only. [3]
4. **Paid acquisition is live now.**
   - Kenneth's saved post is an IG *ad* from @itswishew.
   - The homepage bundle loads the Meta Pixel, TikTok Pixel and Google gtag.
   - The Oct 2026 privacy policy says server-side measurement events go to Meta, TikTok and Google. Those events cover registration, Goal creation, Support Payment, card checkout, sharing and qualified views.
   - The TikTok account's display name was changed to "itswishew" on **2026-10-08** (TikTok `nickNameModifyTime`). [1][4][9]
5. **Public by default, with links that leave the app.** In the v3 bundle, sharing a post or profile builds a URL (`{webBaseUrl}/community/{id}`, `/profile/{id}`) and hands it to the native share sheet. A `GuestModeProvider` opens shared links for non-users with a register prompt. No share-card or image generator was found (0 hits for `view-shot`, `shareSingle`, `instagram-stories`). Every `captureRef` hit is React Native list internals. [5]
6. **Real identity exists, but only for money.** The v3 bundle renders a `VerifiedBadge` beside author names on posts and profiles when `isVerified` is true. KYC runs through Coinflow (`/api/v3/kyc/sessions`, event `coinflow-kyc-complete`), plus an nSure fraud SDK. The Oct 2026 privacy policy says KYC is done "through our third-party payment service provider" and uses government ID, selfie biometrics and proof of address. It is "required in connection with certain payment or withdrawal functionality". Whether completing KYC sets `isVerified` is (inference): on KYC completion the code rewrites the profile cache and invalidates author-identity queries. [4][5]
7. **No group construct in either version.** The 4.0 Terms have 0 hits for group, circle, team, crew, squad, cohort, leaderboard, rank, badge or verified. The v3 bundle's collective mechanics are:
   - a per-wish **Wall of Fame** ("celebrates the first 3 supporters of your wish");
   - referral badges (Connector = 3 invited friends join; Community Builder = 10).
   
   There is no group whose status is shared or attested. [3][5]

### Fundraising data points
1. **The headline round: "$10M pre-seed", single-sourced.** A Business Wire release (2024-04-30) announced "$10 million" pre-seed, "one of the largest pre-seed funding rounds in startup history". The main investor named was Leonardo Maria Del Vecchio via LMDV Capital, with launch on 2024-04-29 ("World Wish Day").
   - The release itself returned 403 here and was read through the silicon.co.uk mirror.
   - LA Mag (sponsored) and a Signalbase funding page carry the same release. They are **not independent counts** of the amount.
   - Open.online (2024-05-01) and 9colonne (2024-05-03) name LMDV as main or first investor but give **no amount**. One search summary said an Italian outlet put it at "~€10M"; I did not find that figure in either article I read. [16][17][18]
2. **The filed round was $2.66M, which supersedes the $10M.** SH01 for the **2024-04-17** allotment: **67,272 A Ordinary shares at $39.552573 paid per share = $2,660,781 cash**.
   - Implied post-money is **$42.57M** (1,076,353 shares × $39.5526), pre-money **$39.91M**, dilution **6.25%**.
   - The accounts corroborate it independently: share premium at 30 Apr 2024 was **£2,173,103** and cash **£1,453,465**. Creditors at that date were £55,420, so no large loan or convertible was outstanding.
   - Of a claimed $10M, **$2.66M (26.6%)** shows up as paid equity at announcement. [13][15]
3. **Full allotment series: ~$7.2M paid in across 8 allotment events in 30 months, price flat since 2025.** All prices are SH01 "amount paid per share". Post-money = total shares after × price; these are derived, not stated.

   | Allotment | Shares | $/share | Cash | Implied post |
   |---|---|---|---|---|
   | 2024-02-13 Ord | 9,081 | 5.3908 | $48,954 | $5.44M |
   | 2024-04-17 **A Ord** | 67,272 | 39.552573 | $2,660,781 | $42.57M |
   | 2025-04-22 Ord | 4,067 | (image PDF, unread) | est. $0.16M | (est.) |
   | 2025-04-30 Ord | 1 | 40.24 | $40 | $43.48M |
   | 2025-09-02 Ord | 16,272 | 43.126498 | $701,754 | $47.30M |
   | 2025-11-13 A Ord | 5 | 0.00 | $0 | n/a |
   | 2025-12-04 Ord (×2) | 15,338 | 43.464987 | $666,666 | $48.33M |
   | 2026-08-04 Ord (×2) | 69,424 | 42.80 | $2,971,550 | $50.57M |

   - **Total:** $7,049,745 from the text-readable filings. Adding the 2025-04-22 tranche (4,067 × $39.55–$40.24 = $160.9K–$163.7K, *estimate*) gives **~$7.21M**. The FY25 accounts back that estimate: share premium rose £117,158 across 4,068 shares (£28.80/share).
   - **Aug 2026:** priced **−1.52%** below Dec 2025 ($42.8029 vs $43.4650) and diluted **5.88%**. [13][15]
4. **The headline investor transferred out.**
   - The CS01 dated 2024-11-14/18 lists **"LEONARDO MARIA DEL VECCHIO"** personally holding 67,272 A Ordinary shares.
   - The CS01 dated 2025-11-14 lists **"LMDV CAPITAL S.R.L." — "67272 transferred on 2025-11-12 / 0 A ORDINARY shares held"**. In the same document **"RED INTERNATIONAL HOLDING S.A."** holds **67,277 A Ordinary**, i.e. the 67,272 plus the 5 A shares allotted at $0 on 2025-11-13.
   - The transfer price is not disclosed. Red International Holding S.A. did not resolve in public search (unverified).
   - Separately, W HOLDINGS LC transferred out its 5,382 Ordinary shares on 2025-06-17. [14]
5. **A Ordinary is a preferred class.** SH01 prescribed particulars: on distributions and on liquidation, "FIRSTLY, THE PREFERENCE AMOUNT TO THE HOLDERS OF THE A ORDINARY SHARES, SECONDLY, AN AMOUNT EQUAL TO THE OVERALL AMOUNT DISTRIBUTED TO THE HOLDERS OF THE A ORDINARY SHARES TO THE HOLDERS OF THE ORDINARY SHARES, AND THIRDLY… PRO RATA".
   - The "preference amount" is defined in the 2024-05-13 Articles, an image PDF that was **not parsed**.
   - Every later allotment is Ordinary, apart from the 5 A shares at $0.
   - A RES10/RES11 pair (allot securities, disapply pre-emption) precedes each funding window: Feb 2024, May 2024, Sep 2025, Dec 2025, Aug 2026. [13]
6. **Balance sheet at the last filed year-end (30 Apr 2025):**
   - Cash **£554** (prior year £1,453,465).
   - **Net liabilities £866,251**.
   - Creditors £1,071,554: trade £415,228; other £596,215; director loans £55,145.
   - Accumulated losses £3,156,597, so the **FY25 loss was £2,388,327** (derived).
   - Average employees **1** (UK entity).
   - "Going concern… dependent on the continued support of its shareholders."
   - Year-end was moved to 31 Dec 2025. Those accounts are due 31 Dec 2026 and are not yet filed. [15]
7. **The founders still own about three quarters.** The 2025-11-14 CS01 lists 20 holders, summing to 1,096,698 (exactly the filed total).
   - Giacomo Vose 319,228 (**29.11%**); Vincenzo De Caro 246,820 (**22.51%**); Antonino Risicato 246,820 (**22.51%**). Founders combined **74.12%**.
   - Red International 6.13%; Antonio Gulli 5.47%; Paolo Mumolo 4.56%. The rest are Italian individuals and small S.r.l.s.
   - Vose's PSC status (>25–50%) **ceased 2026-08-05**, and the company now files that it has no registrable person.
   - If his holding were unchanged, Aug 2026 dilution alone would leave him at 27.02%. To fall to ≤25% he must hold ≤295,365, i.e. shed ≥23,863 shares (inference: a transfer between Nov 2025 and Aug 2026; the next CS01 is due by 2026-11-28). [12][14]
8. **No US securities filing.** EDGAR has no "Wishew" entity and full-text search returns 0 hits, while an Anthropic control query returned CIKs. That is consistent with every allotment being made by the UK parent. No public registry record of Wishew SRL (Italy) was reachable. [21]

### Product / positioning insights
1. **Category language.**
   - Meta description: "Wishew is the social network of becoming".
   - Homepage hero: "become your next self". Section: "The first social of becoming".
   - TikTok bio: "The first social of Becoming. It's time to #BeYourNext".
   - Status pitch: "Forget followers. Build reputation" and "Your reputation isn't how many people watch you. It's how many people you've helped." [1][9]
2. **v3's status ladder was earned entirely by money.**
   - Ladder ("Social Status"): **Believer → Supporter → Pioneer → Patron**. External labels are shown to others, e.g. "One of the pillars of the Wishew community".
   - Every mission is monetary: first support, N distinct wishes supported, N "early supports" (among a wish's first 3 supporters), total amount supported, N "wish closings" (bringing a wish to 100%).
   - Badges: Impact I–V/X (contribution milestones); First Voice, Conversation Starter, Direction Shaper; First Invite, Connector, Community Builder (referrals). [5]
3. **v3 scale after 30 months.** Measured counts, then the company's own claims.
   - App Store ratings: **US 144 @ 4.08**; IT 16 @ 5.0 (listed 2025-06-01); GB 1; ES 1; CA, DE and FR 0; AU not listed. That is 162 ratings across the 7 storefronts checked.
   - Play: **50,000+ installs**, **3.1★ on 181 ratings**.
   - Charts: absent from the top-100 free Social Networking chart in the US and IT on 2026-10-12.
   - Company claims for comparison: 2024 said "over 50,000 pre-registrations in less than two weeks" and goals of "10 million+ users" and "one million by the end of 2024" (company claims). [6][7][8][16][17]
4. **The waitlist counter is live and company-served.** `wishew.com/api/subscribers`, polled by the homepage every 60s, returned **188,644 at 19:03:42Z, 188,674 at 19:31:00Z, and 188,681 at 19:39:45Z** on 2026-10-12. WebFetch saw 188,642 just before. That is +37 in 36 minutes, about **62/hour** (estimate from one window; extrapolating to ~1,480/day assumes a flat rate). The page labels it "people ready to post their next Move". The composition is unknown: the endpoint is named `subscribers` and may include legacy accounts (company claim). [2]
5. **The Update taxonomy makes setbacks a first-class post.** Updates are Progress Update / Milestone / **Challenge** ("an obstacle, difficulty or setback"). Homepage demo cards show "Goal reached · 45 day · 21 moves" and "Recognize as helpful" counts (30–340) on *other people's* supportive comments. [1][3]
6. **Pre-launch mechanics.**
   - Live counter on the homepage.
   - In-app countdown with "Notify me", falling back to email if push is denied.
   - "Bring someone with you" share CTA, share message "Wishew is getting rebuilt. 4.0 is coming — the first social network for becoming."
   - Remote-config switches to turn the notice and countdown on. [5]
7. **The pivot wipes the content graph.** v3 posts and campaigns do not carry over to 4.0; accounts, usernames and wallets do. [5]
8. **Owned social accounts.**
   - TikTok **@itswishew**: 1,153 followers, 3 following, 29 videos, 4,522 likes. Account created 2023-11-13, display name changed 2026-10-08, bio link wishew.com.
   - TikTok **@wishew_app**, the account the site footer links to: unavailable (`statusCode 10221`).
   - Instagram **@itswishew** and **@wishew_app**: **blocked** (login wall; profile API 401 `require_login`). The handle in the ad is therefore confirmed on TikTok but not directly on Instagram, and the site's IG link points to a different handle. [9][10][11]
9. **Monetisation drift.**
   - 2024: "12% transaction fee" plus paid 3- or 7-day boosts and daily "Wish Game" prizes.
   - Oct 2026 Terms: **10% platform fee**. Support Payments buy no goods, perks or content, and RP "cannot be purchased".
   - The current App Store IAP packs run **$4.99 to $349.99** (Basic → "Wishest Pack"). [3][6][16]

## Structured data

```json
{
  "rounds": [
    {"company": "WISHEW LTD", "round": "Ordinary allotment", "amount_usd": 48954, "lead": null, "participants": [], "valuation_post_usd": 5439754, "date": "2024-02-13", "terms": "9,081 Ordinary @ $5.3908; post-money derived (shares x price), not stated", "dilution_pct": 0.90},
    {"company": "WISHEW LTD", "round": "Pre-seed (announced $10M; filed)", "amount_usd": 2660781, "lead": "Leonardo Maria Del Vecchio / LMDV Capital", "participants": [], "valuation_post_usd": 42572531, "date": "2024-04-17", "terms": "67,272 A Ordinary @ $39.552573; A class carries a 'preference amount' ahead of Ordinary on distributions and liquidation (amount defined in 2024-05-13 Articles, not parsed); press release says $10M, which is superseded by SH01 + accounts", "dilution_pct": 6.25},
    {"company": "WISHEW LTD", "round": "Ordinary allotment", "amount_usd": null, "lead": null, "participants": [], "valuation_post_usd": null, "date": "2025-04-22", "terms": "4,067 Ordinary; SH01 is an image PDF, price unread; estimate $160.9K-$163.7K from adjacent prices and FY25 share-premium delta of GBP 117,158", "dilution_pct": 0.38},
    {"company": "WISHEW LTD", "round": "Ordinary allotment", "amount_usd": 701754, "lead": null, "participants": [], "valuation_post_usd": 47296528, "date": "2025-09-02", "terms": "16,272 Ordinary @ $43.126498; pre-emption disapplied", "dilution_pct": 1.48},
    {"company": "WISHEW LTD", "round": "Ordinary allotment (2 filings)", "amount_usd": 666666, "lead": null, "participants": [], "valuation_post_usd": 48334630, "date": "2025-12-04", "terms": "1,884 + 13,454 Ordinary @ $43.464987", "dilution_pct": 1.38},
    {"company": "WISHEW LTD", "round": "Ordinary allotment (2 filings)", "amount_usd": 2971550, "lead": null, "participants": [], "valuation_post_usd": 50569937, "date": "2026-08-04", "terms": "2,690 @ $42.802974 + 66,734 @ $42.802919; price -1.52% vs Dec 2025 (flat-to-down); founder PSC ceased next day", "dilution_pct": 5.88}
  ],
  "investor_moves": [
    {"investor": "Leonardo Maria Del Vecchio (LMDV Capital)", "action": "bought 67,272 A Ordinary ($2.66M), announced as $10M pre-seed lead", "company": "Wishew", "date": "2024-04-17"},
    {"investor": "LMDV Capital S.r.l.", "action": "transferred all 67,272 A Ordinary; holds 0 (price undisclosed)", "company": "Wishew", "date": "2025-11-12"},
    {"investor": "Red International Holding S.A. (unidentified)", "action": "holds 67,277 A Ordinary as of CS01 2025-11-14", "company": "Wishew", "date": "2025-11-14"},
    {"investor": "W Holdings LC", "action": "transferred out 5,382 Ordinary; holds 0", "company": "Wishew", "date": "2025-06-17"}
  ],
  "ranks": [
    {"app": "Wishew", "store": "App Store US", "category": "Social Networking (top free)", "rank": null, "date": "2026-10-12", "note": "absent from top 100"},
    {"app": "Wishew", "store": "App Store IT", "category": "Social Networking (top free)", "rank": null, "date": "2026-10-12", "note": "absent from top 100"}
  ],
  "store_metrics": [
    {"store": "App Store US", "ratings": 144, "avg": 4.08, "listed": "2024-04-29", "version": "3.0.4", "version_date": "2026-08-10"},
    {"store": "App Store IT", "ratings": 16, "avg": 5.0, "listed": "2025-06-01"},
    {"store": "App Store GB", "ratings": 1, "avg": 5.0},
    {"store": "App Store ES", "ratings": 1, "avg": 5.0},
    {"store": "App Store CA/DE/FR", "ratings": 0},
    {"store": "Google Play", "installs_band": "50,000+", "ratings": 181, "avg": 3.1, "updated": "2026-08-07"}
  ],
  "social_accounts": [
    {"platform": "TikTok", "handle": "itswishew", "followers": 1153, "videos": 29, "likes": 4522, "created": "2023-11-13", "renamed": "2026-10-08"},
    {"platform": "TikTok", "handle": "wishew_app", "status": "unavailable (statusCode 10221)"},
    {"platform": "Instagram", "handle": "itswishew / wishew_app", "status": "blocked (login wall, 401)"}
  ],
  "cap_table_2025_11_14": {"total_shares": 1096698, "holders": 20, "vose_pct": 29.11, "de_caro_pct": 22.51, "risicato_pct": 22.51, "founders_pct": 74.12, "red_international_A_pct": 6.13, "note": "Vose PSC ceased 2026-08-05; post-Aug-2026 holdings unfiled until next CS01 (due 2026-11-28)"},
  "financials_fy_2025_04_30_gbp": {"cash": 554, "net_liabilities": 866251, "creditors_within_one_year": 1071554, "share_premium": 2290261, "accumulated_losses": 3156597, "fy_loss_derived": 2388327, "avg_employees_uk_entity": 1, "going_concern": "dependent on shareholder support"},
  "tripwires": {
    "a_public_legible_proof_artifact_leaves_app": "NOT FIRED: Journeys are public and links open in guest mode, but Updates are self-reported and no share-card/export was found",
    "b_peer_attested_or_verified_status": "FIRES (announced, not shipped): RP awarded by other users, self-award barred, gates the Funds Function at 300 RP; attests helpfulness to others, not the user's own progress; KYC verified badge exists but is payout-scoped",
    "c_real_identity_group_status": "NOT FIRED: no group/circle/cohort construct in the 4.0 Terms or the v3 bundle"
  }
}
```

## Implications for Alt. Ego
- **Threat: language first, mechanic second.**
  - Wishew is the first *funded* entrant buying IG and TikTok ads on Alt. Ego's own framing (T2, T4, P1). "Becoming / journey / your next self" is now claimed in paid media, on top of Momo's "best version of yourself". Alt. Ego's category name should not use become, becoming, journey or "next self". Its word is *proof*: proven, witnessed, kept.
  - The collision is **Higher-Self** (Goal → public Journey → typed Updates; T3). **Brotherhood** is only grazed: RP is peer-awarded but measures help *given* (T3), there are no groups (T7), and verified identity is payout-scoped (T6). **Astra**: no overlap found.
  - The 4.0 launch (config default 2026-11-05 CET) lands inside Alt. Ego's beta window.
- **Threat: the wedge survives, but the sharpest version of the next tripwire is now visible.**
  - Wishew already has peer recognition, a public Milestone post type and a verified badge. One product change merges them: a "recognise as real" button on a **Milestone** (peer-attesting the achiever, not the helper) shown next to a KYC badge. That would be (b) on the achiever axis, plus most of the identity half of (c).
  - Watch for: (1) RP or recognition attached to Milestones; (2) any group, circle or crew; (3) RP shown on profiles or ranked; (4) a Journey share card.
  - Limiters on severity: v3 never charted (P3); the content graph is being wiped (P7); the last filed balance sheet had £554 cash (F6); the headline investor is out (F4); the latest price was flat-to-down (F3). That reads as a relaunch from a thin base, not a scale incumbent (inference).
- **Fundraising.**
  - This is the third press-release round on this board that a primary source did not back at face value (Tomo: no Form D; Wishew: $10M announced, $2.66M filed; F1–F2). Never put a competitor's announced round in the deck without a SH01 or Form D.
  - Wishew is a live example of the European HNW / family-office path: a ~$40M pre-money set at pre-launch, then 7 small top-ups and a flat price two years later (F3). That shape let the founders keep 74% (F7) but left no room for a step-up. Don't anchor Alt. Ego's pre-money on Wishew's $42.6M–$50.6M. It is a paper mark, not a market comp.
  - The provable-group-status fundraising watch **stays empty**. Wishew's capital funds a crowdfunding and reputation loop, not verification or groups.
- **Product: borrow.**
  - The **Challenge** update type (P5): a first-class setback post fits Brotherhood's honesty norm better than streak resets do.
  - A **second currency for helpers** (T3): Brotherhood's feed has the same cold-start problem (who responds to a proof?). Paying responders in status solves it without diluting the achiever's score.
  - **Status that unlocks a real privilege** (300 RP → Funds Function): Brotherhood ranks should unlock something concrete.
  - **Guest-mode share links** (T5) as the zero-install viewing path for witnesses.
- **Product: reject.**
  - Money-earned status (P2): the v3 Believer → Patron ladder is pure spend, and v3's numbers didn't move (P3), though causality is unproven (inference).
  - Crowdfunding attached to goals: it drags in PSP onboarding, KYC, sanctions screening, refunds and a 10% take (T3, P9), a compliance surface Alt. Ego doesn't need for beta.
  - Copying the "Forget followers. Build reputation" line: it is good positioning but now theirs. Alt. Ego's contrast line is the inverse: status is *what you proved*, not *who you helped*.
- **Compass:** no change to the bet. Nothing written to `areas/alt-ego/state.md`.

## Where I'm uncertain
- **4.0 is not shipped.** Every 4.0 mechanic comes from the Terms, the marketing site and the prelaunch strings. Whether RP is shown to other users, ranked, or attached to Milestones is unknown until the build ships. The launch date is a config default that can be overridden server-side.
- **The $10M gap could be narrower** if money arrived as instruments outside SH01s after 30 Apr 2024 (a loan or ASA, for example). The FY25 "other creditors" of £596,215 is unexplained. It could be cash received ahead of the Sep 2025 allotment (inference). Even counting it, filed equity plus that line is about $7.9M.
- **LMDV exit.** The exit rests on one CS01. Red International Holding S.A. is unidentified, and it could be a Del Vecchio-related vehicle; I can neither confirm nor refute that. The Nov 2024 CS01 names the person, the Nov 2025 CS01 names the S.r.l.
- **Vose's PSC cessation** is not explained by dilution (27.02% if unchanged). A share transfer is inferred, not seen.
- **Records I couldn't read.** The A Ordinary "preference amount" and the 2025-04-22 allotment price are in image PDFs I could not OCR here.
- **The waitlist counter** is server-reported and its composition is unknown. The 62/hour rate comes from a single 36-minute window.
- **Blocked sources.** Wayback was **blocked** (503 "Temporarily Offline" ×2, 504 ×1), so I cannot date when "becoming" first appeared on wishew.com or check the 2024 traction claims against archived copies of its own site. The only dates available are the bundle's 2026-09-07 Last-Modified and the 2026-10-08 TikTok rename. Instagram was **blocked**. No IG follower counts, and the ad handle is unconfirmed directly on IG.
- **Role conflict.** De Caro is "CGO" in 2024 press and "COO" in LaPresse 2026. Companies House shows directors but not titles.
- **Disk state during the run.** C: hit 0 bytes free mid-run (ENOSPC), and scratch copies of the source PDFs and bundles were deleted to land this file. Every figure was extracted before deletion, and all sources can be re-pulled from the URLs below.

## Next pass
- **D+14 after launch (2026-11-19):** re-pull store ratings per storefront, the Play install band, TikTok @itswishew followers and `/api/subscribers`. Read the shipped 4.0 web bundle for RP visibility on profiles, any group construct, Milestone attestation and share cards. Re-score the tripwires on shipped behaviour.
- **After 2026-11-28 (CS01 due):** read the new shareholder list for Vose's transfer and Red International's holding. OCR the 2024-05-13 Articles (preference amount, any ratchet or board rights) and the 2025-04-22 SH01. Try Luxembourg RCS / Swiss Zefix for Red International Holding S.A.
- **Schema:** this run added the keys `store_metrics`, `social_accounts`, `cap_table_<date>`, `financials_<fy>` and `tripwires`. `tripwires` is worth standardising across every threat deep-map.

## Sources

Accessed 2026-10-12. Tiers: **primary** (filing, company site/app/store listing, company terms), **trade** (press), **scraped** (aggregator).

1. **wishew.com homepage (HTML + meta + JS bundle).** https://wishew.com. Hero copy, meta description, waitlist link, ad pixels. Tier: primary.
2. **Wishew subscriber counter.** https://wishew.com/api/subscribers. Live count, three timed reads. Tier: primary (company-served).
3. **Wishew Terms & Conditions, "Last updated: October 2026".** https://wishew.com/terms. 4.0 definitions, RP, 300 RP threshold, 10% fee, 18+, entities. Tier: primary.
4. **Wishew Privacy Policy, Oct 2026.** https://wishew.com/privacy. Controllers, KYC scope, ad measurement events. Tier: primary.
5. **Wishew web app (Expo bundle).** https://app.wishew.com (bundle `index-29400492…js`, Last-Modified 2026-09-07). Prelaunch strings, `prelaunch_opens_at`, status ladder, badges, VerifiedBadge, Coinflow KYC, share and guest mode. Tier: primary.
6. **App Store listing + iTunes lookup API (us/it/gb/ca/de/fr/es/au).** https://apps.apple.com/us/app/wishew/id6499011917. Ratings, version history, IAP packs, seller. Tier: primary.
7. **Google Play listing.** https://play.google.com/store/apps/details?id=com.wishew.app. 50,000+ installs, 3.1★/181, updated 2026-08-07, developer WISHEW LTD. Tier: primary.
8. **iTunes RSS top free Social Networking (US, IT).** https://itunes.apple.com/us/rss/topfreeapplications/limit=200/genre=6005/json. Chart absence (feed returns 100). Tier: primary.
9. **TikTok @itswishew.** https://www.tiktok.com/@itswishew. Bio, stats, created and renamed timestamps. Tier: primary.
10. **TikTok @wishew_app.** https://www.tiktok.com/@wishew_app. statusCode 10221 (unavailable). Tier: primary.
11. **Instagram @itswishew / @wishew_app.** https://www.instagram.com/itswishew/. **Blocked** (login shell; profile API 401). Tier: n/a.
12. **Companies House: WISHEW LTD overview, officers, PSC.** https://find-and-update.company-information.service.gov.uk/company/14614244. Incorporation, directors (Vose b. 11/1984, appointed 2023-01-24; De Caro b. 10/1994 and Risicato b. 11/1994, both appointed 2026-03-01, ID-verified 2026-07-16), PSC cessation 2026-08-05. Tier: primary.
13. **Companies House filing history: SH01s (2024-02-13 → 2026-08-04), RES10/RES11, SH02 subdivision (2023-11-15).** https://find-and-update.company-information.service.gov.uk/company/14614244/filing-history. Allotments, prices, A-class particulars. Tier: primary.
14. **Companies House CS01s (2023-09-04, 2023-11-14, 2024-11-15, 2024-11-18, 2025-11-14).** Same filing-history URL. Shareholder lists, LMDV transfer, Red International holding. Tier: primary.
15. **Accounts FY to 30 Apr 2025 (iXBRL), with 30 Apr 2024 comparatives.** Same filing-history URL (AA filed 2025-08-19). Cash, net liabilities, share premium, losses, subsidiaries, employees. Tier: primary.
16. **Business Wire release, 2024-04-30, read via silicon.co.uk mirror.** https://www.silicon.co.uk/press-release/wishew-and-the-new-era-of-social-networks-a-revolution-is-underway (original https://www.businesswire.com/news/home/20240430095757/en/ returned 403). $10M claim, founders and roles, 12% fee, 50K pre-registrations. Tier: primary (company release) via trade mirror.
17. **Open.online, 2024-05-01.** https://www.open.online/2024/05/01/wishew-social-desideri-del-vecchio-jr/. LMDV main investor, no amount, "startup londinese", 1M-user goal. Tier: trade.
18. **9colonne, 2024-05-03.** https://www.9colonne.it/460998/wishew-leonardo-del-vecchio-jr-s-social-startup-journey. LMDV first investor, 50K subscribers in two weeks, Europe from 2026. Tier: trade.
19. **LaPresse, 2026-02-19.** https://www.lapresse.it/tecnologia/2026/02/19/la-silicon-valley-guarda-wishew-il-social-che-riporta-lumano-al-centro/. Founder-sourced profile, no numbers, De Caro listed as COO. Tier: trade (promotional tone).
20. **Signalbase "Wishew raises $10M" page.** https://www.trysignalbase.com/news/funding/wishew-raises-10m-to-propel-the-worlds-1-wish-granting-social-network-into-the-future. Seen as a search result only, not read. It repeats the release and is not an independent count. Tier: scraped.
21. **SEC EDGAR company browse + full-text search.** https://www.sec.gov/cgi-bin/browse-edgar?company=wishew. 0 entities and 0 FTS hits, while an Anthropic control query returned CIKs. Tier: primary.
22. **Wayback Machine CDX for wishew.com.** https://web.archive.org/cdx/search/cdx?url=wishew.com. **Blocked** (503/504). Tier: n/a.

### Triangulation notes
- **Wishew exists, and is the company behind the ad**: triangulated across [1][3][6][7][9][12]. The site copy, the TikTok bio, the App Store seller and Companies House all converge on WISHEW LTD and wishew.com. The ad caption matches the site's meta description. Confirmed.
- **The handle**: @itswishew is confirmed on TikTok [9] (bio = site copy, link = wishew.com, renamed 2026-10-08). The site footer links IG/TikTok @wishew_app [1], and the TikTok version is dead [10]. IG is blocked [11]. Confirmed on TikTok, unverified on Instagram.
- **Round size**: the sources **disagree**, and I have not averaged them.
  - $10M: [16] plus its mirrors and aggregators ([20], LA Mag). These are one source, not three.
  - No amount stated: [17][18].
  - $2.66M paid on 2024-04-17: [13] SH01, independently backed by [15] share premium of £2.17M at 30 Apr 2024.
  - The filings win. $10M is superseded.
- **LMDV / Del Vecchio as investor**: [16][17][18] plus the [14] Nov 2024 CS01. Confirmed.
- **LMDV exit**: [14] Nov 2025 CS01 only. Confirmed as filed; the counterparty and price are unverified.
- **Founders**: Companies House [12] plus [16][17][19] agree on Vose, Risicato and De Caro. Ages match (press 2024: 39/29/29; birth years 1984/1994/1994). Confirmed.
- **4.0 launch timing**: "early November" and `2026-11-04T23:00Z` both come from the same bundle [5]. They are not independent. Unverified as the final date.
- **v3 scale**: store counts [6][7] are measurements. The 50K pre-registrations [16][18] and the 188K counter [2] are company claims.
