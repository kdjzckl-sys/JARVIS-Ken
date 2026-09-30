---
agent: bugatti
query: Deep-map Focustown (Second Round Inc., social-presence-as-accountability focus app) — verify ratings velocity, SK rank, downloads; what presence means in-product; owned socials; pricing/paid conversion; funding/entity/Form D; which way it cuts on the short-form thesis
date: 2026-09-30
mode: default
scope: single company (Focustown / Second Round Inc., iOS id6758457625, Android wesh.apps.focustown) + the nearest study-with-others comps for calibration
top_finding: "The premise is wrong. Focustown did NOT acquire without a content operation. It acquired without an OWNED account, while running a distributed short-form creator operation (at least 11 study-niche channels, about 500 visible posts, all created after launch). That cuts AGAINST 'short-form is optional'. Short-form is load-bearing. The piece that is optional is the brand account."
---

VERIFY: (1) Google Play's embedded install count for wesh.apps.focustown is 754,628, taken from an undocumented page-data field. (2) The creator channels are a company-run or contracted operation rather than organic fans. This is circumstantial, and the short-form verdict depends on it. (3) There is no Form D and no priced round. That is absence-of-evidence only.

# Focustown: deep map (verification pass)

## Restate

Maybach promoted Focustown to #1 on the watchlist. It is the only live, shipped product that can answer "does a Brotherhood-adjacent social-accountability loop grow, and does it need a content operation to do it". Kenneth asked for four things, all from primary sources and not from the 08-31 summary:

1. The ratings velocity, the South Korea #8 rank and the ~550K download figure.
2. What "social presence" means concretely in the product.
3. The owned social accounts.
4. Pricing, paid conversion and funding.

The brief closes with a verdict on the short-form thesis. Scope is this one company plus a few comps used for calibration. Mode is **default**: findings plus Alt. Ego implications.

Ferrari's 09-29 decode ran the day before this pass. Where I re-pulled a number first-hand, I say so. Where I rely on Ferrari's first-hand pull without re-pulling it, I cite it as `(ferrari 09-29)`.

## Findings (sorted by bucket)

### Competitive threats

1. **The category is filling with clones, and Focustown has already passed the incumbent celebrity comp on US ratings.** Focustown has **7,102 US ratings** and Focus Friend by Hank Green has **8,010**. Focus Friend took 19 months to get there with a #1 overall launch week. Focustown has been live for 8 months. At the same time, "study with friends" launches of 2026 sit at **0 ratings**: StudySync (02-17), FocusOffice (03-26), roomn (05-13). YPT, the Korean study-group incumbent, has 1,712 in the US. (All figures from the iTunes Search API, first-hand, 09-30.) **The threat to Alt. Ego is low and indirect.** Focustown's buyer is a girl-coded student aged 14–25 doing exam prep (ferrari 09-29), not Brotherhood's buyer. What it does is set the buyer's expectation that social accountability is **free, cute, ad-supported and cosmetic-monetized**.

2. **Focustown is now a global, multi-surface product rather than a US app.**
   - The site now has a **web app** ("Join FocusTown from the web app", `/app`).
   - The privacy policy, last updated 2026-08-31, covers "mobile applications, the FocusTown web application".
   - It adds **nearby-school discovery by location** and **contact sync by phone number** to find friends.
   - **The school graph is the Brotherhood-shaped move.** Presence gets tied to a real-world cohort, not just to strangers.

### Fundraising data points

1. **There is no evidence of outside capital. Focustown looks like a two-person, bootstrapped studio.**
   - EDGAR full-text search for "Second Round Inc" in Form D filings returns **0 hits**. "Focustown" returns 0 across all forms.
   - The only entity-index hit is **SECOND ROUND LP**: CIK 1449926, Austin TX, a single 2008 REGDEX filing, unrelated.
   - The privacy policy names **Second Round Inc**, 2055 Limestone Rd STE 200-C, Wilmington, DE 19808. (inference) That is a multi-tenant suite address with the profile of a registered-agent or virtual office, not an operating office. Unverified.
   - 36kr (2026-06-11) says the team is **two founders, friends from South Korea and France**, and names no funding.
   - No press, Crunchbase or seed-table hit turned up a round.
   - Absence of a Form D does not prove no raise. SAFEs are often never filed, and Tomo raised $5M with no Form D (bugatti 09-12).

2. **Second Round is a multi-app studio, and Focustown is its one hit.** Portfolio per the iTunes artistId 1818164945 lookup, first-hand:

   | App | US ratings | Released | Notes |
   |---|---|---|---|
   | Shepherd: Spiritual Bible BFF | 8,966 | 2025-05-13 | bundle `second.round.shepherd`, 10 months without a ship |
   | Focustown | 7,102 | 2026-02-06 | bundle `wesh.apps.focustown` |
   | MindGarden | 17 | 2026-07-21 | bundle `tanoshi.apps.mindgarden` |

   (inference) Three different bundle prefixes under one legal entity fits either a studio that consolidates builders' apps under one company or acquired apps. One refuted lead: web search tied "Shepherd Bible" to founder Samuel Abaka-Wood. His app is a **different** product (Simple Cohort LLC, id6743240020, 11 ratings), so **the Focustown founders remain unnamed.**

### Product / positioning insights

1. **Ratings velocity is confirmed first-hand, and it is steady rather than accelerating.**
   - **US ratings:**

     | Date (source) | US ratings |
     |---|---|
     | 09-17 (ferrari) | 6,345 |
     | 09-25 (ferrari) | 6,803 |
     | 09-29 (ferrari) | 7,035 |
     | **09-30, first-hand** | **7,102** |

   - That is **+299 in 5 days (+4.4%, ~60/day)** since the 09-25 figure Kenneth cited, and ~58/day over 13 days. The run rate is flat.
   - **Global iOS** across 36 storefronts is **32,282**, up from 32,118 on 09-29, so about +164/day worldwide. **The US is 22% of that.**
   - **Korea has stalled.** It went 3,735 → 3,739 in one day, and KR is now **#98 in Productivity (free)**. It sits **outside the top 100 in Productivity (free) in US, GB, DE, JP, FR and IN**, and outside the overall top 100 everywhere I checked (legacy iTunes RSS, 09-30).
   - **Release cadence is unusual:** 28 versions between 07-30 and 09-30, with **6 builds in the last 6 days** (v2.2.0–2.2.5; v2.2.5 shipped 2026-09-30 12:54 UTC). Every release note is the boilerplate "Bug fixes and performance improvements :)".

2. **Korea #8 and "550K downloads" are real, but they are a June snapshot from one secondary source, and the current figure is higher.**
   - Both numbers trace to **Diandian Data as quoted by 36kr (2026-06-11)**: "8th place on the free app list in the South Korean region of the APP Store" on **2026-06-10**, and "cumulative downloads have exceeded 550,000".
   - A marlvel.ai search snippet (April report, now HTTP 403) also says 550K. That may share the same upstream source, so it is **not independent**.
   - I could not reach the Diandian primary, so **the SK #8 rank stays single-source (unverified)**. It is directionally consistent with KR being the #2 iOS storefront by ratings.
   - **Current installs:**
     - Google Play displays **500K+**. Its page data carries the tuple `["500,000+",500000,754628]`, the same on US and KR locales, first-hand. The third value is Play's exact install count, so **~755K Android installs** (Play only; undocumented field).
     - The iOS download count is **unknown**. Sensor Tower, AppMagic and appbrain were walled or returned 403.
     - (inference) The Play review-to-install ratio (31.5K / 755K = 4.2%) applied to 32.3K iOS ratings gives ~770K iOS. A second, independent calibration gives the same order of magnitude: Focus Friend had 1.9M devices (Appfigures, 2025-09) on a US rating count similar to Focustown's today. **Estimated total: 1.3–1.7M installs across both stores (estimated, low confidence).**

3. **What "social presence" means in the product: shown, never proven.** Each line lists its source.
   - **Who is in the room: mostly strangers.**
     - **13,952 "focusing now" across 2,680 rooms and 25,359 public servers in 134 countries** (focustown.app SSR payload, `updatedAt` 2026-09-30 15:01 UTC, first-hand). Ferrari logged 15,415 on 09-29. The counter moves day to day, but the server caches it for about 30 minutes.
     - The largest location is **Boston Library: 5,603 users in 1,216 rooms, about 4.6 per room.** Rooms are small, public and global.
     - Friends mode exists: "Start sessions with your real friends and hold each other accountable" (US listing copy).
   - **What a stranger can see:** other users' "name and image, study topic, and real-time focus duration" (36kr). The privacy policy §6 lists **"rooms, profiles, communities, servers, posts, comments, chat, leaderboards, and invitation features"**. Public content is visible "for public web pages or invite previews, by people who are not signed in."
   - **A score or rank:** leaderboards exist, per the privacy policy (first-hand). I could not see what they rank (unverified).
   - **Proof:** none found.
     - The policy says photos are used only for profile, avatar and chat, with no biometric use.
     - There is no Screen Time, app-blocking or camera-attestation language anywhere in the listing or the policy.
     - The only commitment device is **forced landscape orientation during a session** (screensdesign teardown).
     - A June Reddit comment was unsure whether leaving the app mid-session even voids the session.
     - Users publicly accuse the rooms of containing **bots** ("same 'MEI from Myanmar' every time", r/focustown 08-16; "does focustown use… ai?", 08-07) (ferrari 09-29). My own pullpush keyword search did not reproduce these threads because of index gaps. Ferrari's recovery was first-hand.
   - **Decorative social proof on the landing page:** the "Live around the world" ticker shows the same names at fixed 7-minute steps (あいこ 2m, 소라 9m, 小雅 16m, ริน 23m, आरव 30m), identical in form to Ferrari's 09-29 pull. The "Postcards from real FocusTown students" are 14 symmetrical entries from elite schools in 14 countries. (inference) Both are **templated marketing, not live data.** I did not verify this in code.

4. **Progression is gated on three currencies at once: friends, streaks and money.**
   - **Focus Plane:** unlocked by **5 friends or Pro** (36kr, plus 16+ Reddit "add me" posts).
   - **National Library:** needs a **7-day streak** (screensdesign).
   - **Focus Train:** **Pro only** (Reddit 07-30).
   - The users filling the friend gate are mostly **strangers adding strangers**. Posts on r/focustown carry referral codes such as FYR6GW and 5UCVYH (pullpush, first-hand). The gate buys graph density, not accountability between real friends.

5. **Monetization is layered, and there is no evidence it is large.**
   - **Pro** (App Store IAP list, first-hand, 09-30; note the store's own misspelling "Foucstown Pro"): **$9.99/mo, $39.99/yr, and a $19.99/yr variant**.
   - **Two bean currencies**, $0.99–$9.99.
   - A **Summer Season Pass** event card is still live on the listing a month after its Aug 31 end.
   - **Ads:** Play shows "Contains ads" and "In-App Purchases (Includes Random Items)". The privacy policy names the ad stack: **Google AdMob mediation with AppLovin, Pangle and Liftoff Monetize**, plus AdSense on web.
   - **Trial:** Pro runs a free trial that auto-converts. A Reddit refund request (08-27) says "2 days over the free trial". There is also an onboarding soft paywall with a discount (screensdesign).
   - **Price history:** 36kr quoted **$6.99/mo** in June; the monthly is **$9.99** now. That is two sources three months apart, so it is a probable price rise (unverified as a repricing).
   - **Paid conversion is unmeasurable from public data.** No revenue estimator was reachable. Focustown is **not in the top 100 grossing Productivity charts in the US, KR, GB or DE** (first-hand RSS, 09-30). (inference) Grossing is modest relative to installs. That fits a model that monetizes the free tail with ads and loot-style currency rather than relying on subscription conversion.

6. **The owned accounts are dead. They are confirmed first-hand as of 09-30.**

   | Account | Followers | Following | Posts / videos | Other |
   |---|---|---|---|---|
   | IG @getfocustown | **3,427** | 4 | 7 | +31 since 09-29 |
   | TikTok @getfocustown | **53** | — | 7 | 133 likes |
   | TikTok @focustown | **227** | — | 37 | 881 likes |
   | X @getfocustown | **29** | — | 9 | joined 2026-07-29; bio still advertises the Aug-31 season pass |
   | YouTube | none (ferrari 09-29) | — | — | — |

   The control account @altdotego read correctly (7 followers, 5 following, 0 posts), so the pull method works.

   **The content operation is not dead. It is off-brand.** @lisa.studycorner has **4,519 followers, 210 videos and 163.5K likes**, and its bio reads "The app is called Focus Town :)". It is one of at least 11 study-niche channels created 2026-03-31 → 05-14 that post the same "the app is called Focustown" script and send viewers to App Store **search** (ferrari 09-29; the lisa.studycorner TikTok stats were re-pulled first-hand today).

7. **ASO does real work, and it works because this category has search demand.**
   - The listing ends with "Similar apps include: Forest, Focus Tree, Flora, or Study Bunny", which puts competitor keywords into the description.
   - The title is localized per storefront: "Pomodoro Timer" in the US; "Study With Friends", "Mit Freunden Lernen" and "Étudier entre amis" elsewhere.
   - Creators say "search focustown", not "tap the link".
   - (inference) "Pomodoro timer" and "study with friends" are queries people already type into the store. "Identity intelligence" is not.

## Structured data

```json
{
  "rounds": [],
  "investor_moves": [],
  "ranks": [
    {"app": "Focus Town: Study With Friends", "store": "App Store KR", "category": "Top Free (overall)", "rank": 8, "date": "2026-06-10", "source": "Diandian Data via 36kr — single-source, unverified"},
    {"app": "Focus Town: Study With Friends", "store": "App Store KR", "category": "Productivity (free)", "rank": 98, "date": "2026-09-30", "source": "iTunes RSS, first-hand"},
    {"app": "Focustown: Pomodoro Timer", "store": "App Store US/GB/DE/JP/FR/IN", "category": "Productivity (free)", "rank": null, "date": "2026-09-30", "note": "outside top 100"},
    {"app": "Focustown", "store": "App Store US/KR/GB/DE", "category": "Productivity (grossing)", "rank": null, "date": "2026-09-30", "note": "outside top 100"},
    {"app": "Focustown: Multiplayer Timer", "store": "Google Play DE", "category": "Productivity", "rank": 353, "date": "2026-09-27", "source": "Similarweb free tier; overall #3,327"}
  ],
  "ratings_velocity": [
    {"store": "App Store US", "date": "2026-09-17", "count": 6345, "source": "ferrari"},
    {"store": "App Store US", "date": "2026-09-25", "count": 6803, "source": "ferrari"},
    {"store": "App Store US", "date": "2026-09-29", "count": 7035, "source": "ferrari"},
    {"store": "App Store US", "date": "2026-09-30", "count": 7102, "source": "first-hand iTunes API"},
    {"store": "App Store 36 storefronts", "date": "2026-09-30", "count": 32282, "source": "first-hand"},
    {"store": "App Store KR", "date": "2026-09-30", "count": 3739, "source": "first-hand"},
    {"store": "Google Play", "date": "2026-09-30", "count": 31500, "type": "reviews", "source": "first-hand"}
  ],
  "installs": {
    "play_exact_field": 754628,
    "play_display": "500K+",
    "cumulative_both_stores_2026-06": 550000,
    "cumulative_both_stores_2026-06_source": "Diandian via 36kr, unverified",
    "total_estimate_2026-09": "1.3M-1.7M (estimated, inference, low confidence)"
  },
  "presence_telemetry": {"focusing_now": 13952, "rooms": 2680, "public_servers": 25359, "countries": 134, "as_of": "2026-09-30T15:01Z", "source": "company-published SSR, unaudited"},
  "pricing": {"pro_monthly_usd": 9.99, "pro_yearly_usd": [39.99, 19.99], "currencies": ["Brown Beans", "Golden Beans"], "currency_range_usd": [0.99, 9.99], "ads": ["AdMob", "AppLovin", "Pangle", "Liftoff Monetize", "AdSense (web)"], "trial": true, "june_monthly_usd": 6.99},
  "owned_socials": {"instagram": 3427, "tiktok_getfocustown": 53, "tiktok_focustown": 227, "x": 29, "youtube": 0, "as_of": "2026-09-30"},
  "entity": {"name": "Second Round Inc", "state": "DE (per privacy-policy mailing address)", "address": "2055 Limestone Rd STE 200-C, Wilmington, DE 19808", "form_d": "none found", "founders": "2, KR + FR (36kr), unnamed"},
  "regulatory_state": {
    "active_probes_or_inquiries": [],
    "enforcement_actions": [],
    "settlements": [],
    "mandatory_policies_effective": ["Mixed-age audience: under-18 users get no personalized ads; teen social features may be limited (privacy policy §7)"]
  }
}
```

New keys this run: `ratings_velocity`, `installs`, `presence_telemetry`, `pricing`, `owned_socials`, `entity`. They recur on every single-app decode, so see Next pass.

## Implications for Alt. Ego

**Threat**
- Low direct threat. The buyer and the vibe are different.
- The expectation it sets is the real cost. A 14–25-year-old who has used Focustown expects a social-accountability space to be **free**, with money going to cosmetics.
- Alt. Ego's paid wedge has to be something Focustown structurally cannot offer. That is proof: Focustown shows presence and never verifies it, and its users are already complaining about bots.

**Fundraising**
- A two-person studio reached an estimated 1.3–1.7M installs in 8 months with no visible round.
- (inference) Any investor who knows the category will ask why Alt. Ego needs capital to reach where Focustown got on its own.
- The answer cannot be "we need money for distribution." It has to be the proof layer and the identity data. Neither is replicable by a cosmetic-economy study app.

**Product**
- Borrow the gate stack: friends + streak + Pro unlocking spaces, plus referral codes carrying attribution.
- Reject Focustown's gate design, which counts friend-adds. Count attesting peers instead.
- Borrow the school/cohort discovery. It is the cheapest route to a Brotherhood that is not made of strangers.

**The short-form thesis. Verdict: it cuts AGAINST "short-form is optional". Confidence is moderate, about 70%.**

The claim being tested was that Focustown acquired at scale with no content operation. That claim is **false**. Focustown acquired at scale with **no owned account** (IG 3,427, TikTok 53 and 227, X 29) while at least 11 dedicated short-form channels ran near-identical scripts after launch.

Only one channel of its growth might have worked without content: **Korea**. It reached #8 overall with no Korean creators found. That spike has since decayed to #98 in Productivity and about +4 ratings a day.

The other leg that carried Focustown is store search. That leg is **weaker for Alt. Ego than it was for Focustown**, because nobody types "identity" into the App Store the way they type "pomodoro timer". (inference) That makes content **more** necessary for Alt. Ego, not less.

The unposted reels backlog is therefore **not** a smaller problem than it looks. But it is the **wrong-shaped** problem:
- Focustown's evidence says that posting 41 reels to a 7-follower brand account is the part that does not matter.
- What moved installs was many small niche accounts with the product in the background and the name dropped as an aside.
- Ferrari's Erly and MANDEM decodes reached the same result from different directions.

**What would flip this read:**
- Paid UA is doing the real work. I did not check the Meta or TikTok ad libraries.
- The creator channels are organic fans rather than a farm. In that case the "content op" is emergent, which would still be content, but free.
- Korea's growth came from a Korean creator set that nobody found.

## Where I'm uncertain

- **Paid acquisition is invisible to this run.**
  - The App Store privacy label says Identifiers "may be used to track you across apps". The policy lists "attribution" among its vendor functions.
  - Both are consistent with running paid UA, but they are also explained by the ad-mediation stack alone.
  - This is the largest hole in the short-form verdict.
- **The iOS download count is unknown.** The 1.3–1.7M total is an inference from rating ratios. Rating-prompt behavior differs by platform and by app.
- **The Play 754,628 figure** comes from an undocumented field in Play's page data. It is widely used by scrapers but is not an official metric.
- **SK #8 and 550K are single-source** (Diandian via 36kr). The marlvel figure may echo the same upstream.
- **Whether the creators are contracted is inferred, not proven** (ferrari 09-29: no job post, contract or payout found).
- **The presence counters are company-published and unaudited.** The bot allegations come from users and are not proven.
- **What the leaderboards rank** could not be read without an account.
- **Founders are unnamed.** "No funding" is absence of evidence.

## Next pass

- Check the Meta Ad Library and TikTok Creative Center for "Focustown" and "Second Round". This is the one probe that can flip the short-form verdict. It needs an interactive browser (the playwright MCP), not WebFetch.
- Try a Korean-language creator sweep (포커스타운 on TikTok, YouTube and Instagram) to explain the June KR spike. Log the founders if the Delaware or French registries (Pappers, `wesh`) name them.
- Schema: promote `ratings_velocity`, `installs`, `owned_socials` and `entity` to standing optional keys for single-app decodes.

## Sources

All accessed 2026-09-30. Tiers: **primary** (SEC filing, fund LP letter, company blog, founder post), **trade** (industry press), **scraped** (third-party aggregator).

1. **iTunes Search/Lookup API, id6758457625, 36 storefronts.** https://itunes.apple.com/lookup?id=6758457625&country=us — ratings, version, seller, description, bundle ID. Tier: primary.
2. **iTunes Lookup, artistId 1818164945 (Second Round Inc. portfolio), and ids 6745461941 / 6743240020.** https://itunes.apple.com/lookup?id=1818164945&entity=software — studio apps; Shepherd disambiguation. Tier: primary.
3. **App Store web listing.** https://apps.apple.com/us/app/focustown-pomodoro-timer/id6758457625 — IAP price list, version history, privacy label, event card. Tier: primary.
4. **Apple top-chart RSS (free/grossing, overall + genre 6007/6014).** https://itunes.apple.com/kr/rss/topfreeapplications/limit=200/genre=6007/json — current ranks. Tier: primary.
5. **Google Play listing.** https://play.google.com/store/apps/details?id=wesh.apps.focustown — 500K+ display, 754,628 field, 31.5K reviews, "Contains ads", random items. Tier: primary.
6. **focustown.app landing (SSR payload).** https://focustown.app — presence telemetry, web app, ticker, postcards, social links. Tier: primary.
7. **focustown.app/privacy (effective 2026-08-21, updated 2026-08-31).** https://focustown.app/privacy — entity and address, ad stack, leaderboards, contacts, school discovery, age treatment. Tier: primary.
8. **SEC EDGAR full-text + entity search.** https://efts.sec.gov/LATEST/search-index?q=%22Second%20Round%20Inc%22&forms=D — 0 Form D hits; SECOND ROUND LP (CIK 1449926) is unrelated. Tier: primary.
9. **Instagram og tags (@getfocustown, control @altdotego).** https://www.instagram.com/getfocustown/ — 3,427 / 4 / 7. Tier: primary.
10. **TikTok SSR (@getfocustown, @focustown, @lisa.studycorner).** https://www.tiktok.com/@focustown — follower, video and like counts. Tier: primary.
11. **fxtwitter API mirror (@getfocustown).** https://api.fxtwitter.com/getfocustown — 29 followers, joined 2026-07-29. Tier: scraped (mirror of primary).
12. **36kr, 2026-06-11 (扬帆出海), citing Diandian Data.** https://eu.36kr.com/en/p/3848125199766532 — SK #8 (06-10), 550K, 2 founders KR+FR, $6.99/mo, 5-friend gate, what a stranger sees. Tier: trade.
13. **What The App? #75 (maily.so, 2026-05-08).** https://maily.so/whattheapp/posts/wdr9q7l0olx — Korean newsletter coverage pre-spike; no numbers. Tier: trade.
14. **Similarweb app page (Play, DE).** https://www.similarweb.com/pt/app/google/wesh.apps.focustown/germany/ — Play ranks as of 09-27. Tier: scraped.
15. **screensdesign showcase.** https://screensdesign.com/showcase/focustown-pomodoro-timer — onboarding, soft paywall, 7-day-streak gate, landscape lock. Tier: scraped.
16. **pullpush.io r/focustown submissions/comments.** https://api.pullpush.io/reddit/search/submission/?subreddit=focustown — friend-gate posts, referral codes, Pro trial/refund, Train Pro-gate. Tier: scraped.
17. **Appfigures, "The App That Dethroned ChatGPT…" (2025-09-05).** https://appfigures.com/resources/insights/20250905/1-the-app-that-dethroned-chatgpt-isnt-what-youd-expect — Focus Friend 1.9M devices / $800K net; calibration comp. Tier: trade.
18. **Ferrari 09-29 decode.** JARVIS/wiki/raw/agents/ferrari/2026-09-29-focustown-creator-farm-friend-gate.md — creator-farm census, bot threads, prior ratings pulls. Tier: internal (first-hand pulls by a sibling agent).
19. **marlvel.ai search snippet (April report; page 403).** https://marlvel.ai/apps/wesh-apps-focustown — 550K / 17K ratings echo. Tier: scraped (not independent of #12).

### Triangulation notes

- **US ratings velocity**: triangulated across [1] (first-hand today) and [18] (three earlier first-hand pulls). They converge on a flat ~58–60/day.
- **550K downloads / SK #8**: [12] and [19] only, and [19] likely derives from the same Diandian upstream. **Single-source; unverified.** The current figure has moved past it per [5].
- **Install scale today**: [5] (Play exact field) plus two inference methods from [1] and [17]. They agree on order of magnitude only.
- **5-friend gate**: [12] + [16] + [18]. Confirmed.
- **Pricing**: [3] (first-hand, current) against [12] (June). They **disagree** on the monthly price ($9.99 vs $6.99). Surfaced, not averaged.
- **No owned content operation**: [9] + [10] + [11] (first-hand) + [18]. Confirmed.
- **An off-brand creator operation exists**: [10] (lisa.studycorner re-pulled) + [18] (11-channel census). Confirmed that it exists. Whether it is contracted is **unverified**.
- **No Form D / no round**: [8] + [12] + null search results. Consistent, but absence-of-evidence.
- **Presence not proven**: [7] (no verification language) + [15] (landscape lock only) + [18] (user bot allegations). Consistent.
