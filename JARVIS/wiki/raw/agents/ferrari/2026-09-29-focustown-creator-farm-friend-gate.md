---
agent: ferrari
query: Live-ingest Focustown (Second Round Inc., id6758457625) across IG/TikTok/YT Shorts/X/Reddit; decode the social-presence-as-accountability loop and where its growth comes from — content, store search, or invite (maybach 09-28 #1 steer)
date: 2026-09-29
mode: analyze
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Focustown / "Focus Town: Study With Friends" (Second Round Inc., iOS id6758457625, Android wesh.apps.focustown). Single-company distribution + loop read.
top_finding: "Growth runs on all three channels, in a fixed order, and the brand account does almost none of the work. First, a portfolio of at least 11 study-niche creator channels, opened March–May 2026 and all posting the same 'the app is called Focustown' script, produces the content. Their bios send viewers to App Store search, not to a link. Once people are in the app, the growth driver is a hard friend gate: 5 friends unlocks the Focus Plane. That gate turned r/focustown into a place where users post 'add me, I need 5 friends' threads, each with a username and a referral code. The owned accounts are close to empty: IG 3,396, X 29, TikTok 53 + 226, no YouTube. Presence is only ever shown, never proven, and users are already accusing the rooms of containing bots."
ingest_diagnostic:
  successful_live: [instagram, tiktok, youtube_shorts]
  blocked_with_workaround: [x, reddit]
  fully_blocked: []
  notes: "IG: og:description via the facebookexternalhit UA. The control @altdotego read correctly (7/5/0). TikTok: SSR profile JSON, statusCode 0 = exists and 10221 = absent. The control @biancawakesup resolved at 2,457/154. YouTube: ytInitialData from a public search page plus the oEmbed author for each Short, which identified 12 channels. X: native is walled, so I used api.fxtwitter.com, which is an API mirror, not native. The control @orderofman resolved. Reddit: native about.json returned HTTP 403. I recovered 100 posts via api.pullpush.io (06-21→09-29) plus 100 r/focustown posts (08-18→09-29). App Store: iTunes lookup API across 36 storefronts, plus the apps.apple.com page for IAPs and the in-app event. Play: the public listing. Press: 36kr (2026-06-11, citing Diandian Data). Not reached: TikTok video-level captions, likes and comments for any account; the 36kr '500K-like vlog'; and IG post-level content."
---

# Focustown: the growth comes from a creator farm plus a friend gate, and the brand account plays no part

## TL;DR

Focustown grows on content, then store search, then invite, in that order, and all three steps are visible first-hand. At least 11 study-niche creator channels, opened March–May 2026 after the 02-06 launch, post near-identical "the app is called Focustown" Shorts and TikToks. That content routes viewers to **App Store search**. Once inside the app, a **5-friend gate on the Focus Plane** turns every new user into someone recruiting friends. The owned accounts are close to empty (IG 3,396 · X 29 · TikTok 53 and 226 · no YouTube). The product shows presence but never proves it, and that is exactly where its users have started to complain ("bots", "AI slop").

---

## Reference list (refreshed this run)

This is a delta off 2026-09-25. All figures are US ratings from the iTunes Search API, pulled first-hand on 2026-09-29 (4 days since the last pull).

- **Still on: movement**
  - **Focustown (id6758457625):** 6,803 → **7,035 (+232 / 4d, +3.4%)**. It shipped again on **2026-09-28** (v2.2.3, "bug fixes") after the 09-25 ship. Velocity is **~58/day, flat** against the prior 8 days (~57/day). The pace is steady, not accelerating. It is still the fastest relative grower on the list.
  - **Wayk (id6758021281):** 19,409 → **19,487 (+78)**.
  - **Erly (id6751428380):** 15,913 → **15,944 (+31)**.
  - **Yope (id1600195477):** 10,578 → **10,626 (+48)**.
  - **Tomo (id6757726935):** 192 → **195 (+3)**. Still flat.
- **Still on: stalled**
  - **Shapes (id6747601762):** 2,585 → **2,588**. No ship since 2026-08-13, so it has been **7 weeks dark**. It hit the 09-25 trigger ("one more dark run"), so it **moves to WATCH-for-drop** now. The drop call comes next run if it stays dark.
  - **Archetype (id6761076723):** 21 → **21**. It stays as the negative control.
- **Added:** none as breakouts. Studio context was **surfaced but not added**: Second Round Inc. (artistId 1818164945) also publishes **Shepherd: Spiritual Bible BFF** (8,965 US ratings, last ship **2025-11-19**, now 10 months dark) and **MindGarden: Sleep & Meditation** (released 2026-07-21, **17 ratings**). Second Round is a multi-app studio, and Focustown is its one current hit.
- **Dropped:** none.
- **Carried culls, unchanged:** Cluely, Limitless, Cal AI, Arc, AirChat, Granola, Raycast, the dev-tool tier, the -maxxing companies, GoTall, MANDEM (closed 09-25).
- **Disambiguation closed for good:** the Korean storefront lists this same id as **"Focus Town: Study With Friends"** (3,735 KR ratings). The 08-31 "#8 South Korea, 550K downloads" entry is therefore **this product**, not the one-time-payment pixel-town "Focus Town — Pomodoro & Build". Several search summaries this run still mix the two. Any source that says "no subscription" is describing the other app.

---

## Live ingest

### The product surface (the ground truth everything else hangs on)

- **Store (iTunes API, first-hand):**
  - Released **2026-02-06**. Current version v2.2.3, shipped 09-28. Rating 4.76. Free.
  - Genres: Productivity + **Games**.
  - Titles are **localized by storefront**: KR "Study With Friends", JP "友達と一緒に勉強", DE "Mit Freunden Lernen", FR "Étudier entre amis", ES/MX "Estudia con Amigos". All other storefronts use "Pomodoro Timer".
  - Subtitle is "Study with friends | ADHD Flow".
  - The description closes with "**Similar apps include: Forest, Focus Tree, Flora, or Study Bunny**", which is competitor-keyword ASO written into the listing copy.
- **Ratings footprint (36 storefronts, first-hand):**
  - Total is **32,118 iOS ratings**. **US is only 22%** (7,035).
  - Next largest: **KR 3,735**, GB 2,040, DE 1,709, IN 1,482, JP 1,477, TH 1,162, FR 1,078, CA 969, SA 950, HK 906, TR 891.
  - Google Play: **500K+ downloads, 31K reviews**, last updated 2026-09-09.
- **Monetization (apps.apple.com IAP list, first-hand):**
  - "Focustown Pro" (misspelled "Foucstown" in the store's own IAP list): **$9.99/mo, $39.99/yr, and a $19.99/yr variant**.
  - **Two currencies**: Brown Beans and Golden Beans, $0.99–$9.99.
  - A **season pass** ran as an App Store in-app event card: "NEW SEASON — New Summer Season Pass! Unlock limited time items throughout August".
  - 36kr (06-11) quoted Pro at $6.99/mo. **Monthly price appears to have risen $6.99 → $9.99 since June.** That is a two-source read, not confirmed as a repricing.
  - A Reddit user (08-13) described the yearly plan at **"50% off … $40"**.
- **Live-presence telemetry (focustown.app, SSR payload, first-hand):**
  - At **2026-09-29 16:55 UTC**: `focusingNow 15,415`, `rooms 2,961`, `publicServers 25,195`, `countries 134`.
  - Top countries by concurrent users: US 1,112 · GB 1,074 · DE 1,071 · KR 1,007 · IN 805.
  - Locations: Boston Library 6,191, Classroom 2,191, National Library 2,014, Focus Plane 1,686, Stockholm Cafe 1,633.
  - **Company-published, not audited.** Two fetches roughly 15 minutes apart returned the identical cached payload (same `updatedAt`), so I could not confirm the counter is live in real time.
  - The "Live around the world" ticker on the same page showed the **same 8 names both times at exactly 7-minute intervals** (2m/9m/16m/23m/30m ago). **Inference:** that ticker is decorative or templated rather than a live feed. I did not verify this in code: the JS chunk scan timed out.
- **Team (36kr, 2026-06-11, secondary):**
  - **Two founders**, "friends from South Korea and France". No names given.
  - The Android package prefix `wesh.apps` fits a French-side developer. That is inference.
  - **No funding found.** Bugatti owns the funding read (Wed).

### Instagram
- **Accessed:** **@getfocustown**, which is linked from focustown.app. **3,396 followers, 4 following, 7 posts** (og tag, first-hand). Two nearby handles are **not Focustown's**: @focustown is a personal account (67 followers), and @focustownapp has 0 followers and 0 posts with no link from the site. Neither is attributed to Focustown.
- **Blocked:** post-level captions and engagement.
- **Cadence:** 7 posts in total, so there is effectively no owned IG operation.
- **Top-signal posts:** not observable without clippings.

### TikTok
- **Brand accounts (SSR, first-hand):**

  | Handle | Name | Bio | Followers | Videos | Likes | Created |
  |---|---|---|---|---|---|---|
  | **@getfocustown** | "Focustown" | *"Never study alone again. / 'Search focustown in the AppStore'"* | 53 | 7 | 133 | Nov 2023, predates the app |
  | **@focustown** | "Focustown.app" | *"Search 'focustown' in the AppStore to try!"* | 226 | 37 | 881 | — |

  @focustown.app, @focustownapp and @focustownhq do not exist (code 10221).
- **Creator accounts (SSR, first-hand).** Every bio names the app, and every account was created after launch:

  | Handle | Bio | Followers | Videos | Likes | Created |
  |---|---|---|---|---|---|
  | **@lisa.studycorner** | "The app is called Focus Town :)" | 4,517 | 209 | 163.3K | **2026-04-03** |
  | **@kyle.studycorner** | "the app is called FocusTown btw" | 434 | 163 | 32.5K | **2026-03-31** |
  | **@studywithadrianaa** | "Before you ask, the app is Focustown :)" | 278 | 38 | 2.0K | **2026-05-14** |
  | **@focuswkendall** | "The app I'm using is called Focustown!" | 91 | 91 | 4.9K | **2026-05-14** |

  - @studywkristen, @itsroxc_focus and @kamryn.studycornerr exist on YouTube but **not under those handles on TikTok**. Their TikTok handles are unverified, and I am not guessing them.
- **Blocked:** video-level captions, views and comments. **The 36kr "one vlog, 500K+ likes, 3,000+ comments" claim is not verified first-hand.** It is secondary only.

### YouTube Shorts
- **Brand channel:** none. @getfocustown, @focustown and @focustownapp all return 404 (control 200).
- **Creator Shorts (public search + oEmbed, first-hand):** 25 Focustown Shorts resolved to **12 channels**.

  | Channel | Subscribers | FT share of recent Shorts | Views on FT Shorts (ranked, FT only) |
  |---|---|---|---|
  | **@studywkristen** | 14.2K | 17/50 (mixes in generic study-hack posts) | 61K, 55K, 51K, 42K, 41K |
  | **@lisa.studycorner** | 2.57K | **42/49** | 106K, 25K, 10K |
  | **@itsroxc_focus** | 98 | **48/49** | 74K, 20K, 6.6K |
  | **@Kyle.studycorner** | 417 | 11/49 (SAT/MCAT/booktok) | 43K, 4.1K |
  | **@Kamryn.studycornerr** | 187 | **42/49** | — |
  | **@focuswkendall** | 159 | **47/49** | 14K |
  | **@lockinwdrea** | 65 | 29/49 | — |
  | **@StudyWithAdrianaa** | 16 | **34/38** | — |
  | **@Annystudytips** | 113 | 6/49 | 14K ("#FocusTownChallenge") |
  | **@studywithvonie** | 16 | — | — |
  | **@focuswithshella** | — | — | 2–3 views |
  | **@MedWithPhoebe** | 1.33K | 0/49 | 416K ("Top 5 Free Focus Timer Apps" listicle) |

  - @MedWithPhoebe's 416K Short is **the single largest view count found, and it is not a Focustown-dedicated channel.** It is the one organic-looking listicle placement in the set.
- **Cadence read:** most channels have ~49 recent Shorts and 16–417 subscribers. The pattern is **volume across many small accounts, not one big account**.
- **Hook patterns:** see the caption set under Decoded patterns.

### X
- **Accessed via the fxtwitter API mirror (native walled):** **@getfocustown**, "The official Focustown X account", **29 followers, 0 following, 9 posts**, joined **2026-07-29**. The bio still advertises "Summer season pass out now until Aug 31st!", a month stale.
- @focustown and @focustownapp: not found.
- **Cadence:** dormant.

### Reddit
- **Native blocked** (about.json → HTTP 403). **Recovered via pullpush.**
- **r/focustown** is a live, **user-run** community (owner unverified: I saw no official mod post). It logged **100 posts between 08-18 and 09-29** (~2.4/day). A second fan sub, **r/FocustownLovers**, was founded 08-29 by a user.
- Focustown also appears unprompted in r/barexam, r/GetStudying, r/UPCAT, r/studypartner, r/infp and r/Series7exam, in posts where users create a server and share its invite link.
- **Top-signal posts (score / comments):**
  1. **"Does focustown use... ai?"** — 24 / 17 (08-07). *"noticed the.. 'art' … I genuienly think ots AI … I am SO upset rn bc this is my fav study app."*
  2. **"This app is sucking day by day. 😭 AI slop everywhere"** — 20 / 6 (08-16). *"bots in focustown are taking over … same 'MEI from Myanmar' everytime … they just turned of world chats, turned off view profiles before completing a session."*
  3. **"need some study buddies on focustown"** — 14 / 23 (07-06). A username plus **"I'd really appreciate it if you used my referral code: XWGUVZ"**.
  4. **"✈️ Looking for FocusTown friends! Need 3 more to unlock Focus Plane"** — (07-28). *"Friend Code: FYR6GW … I already have 2 friends, so I only need 3 more!"*
  5. **"Made a virtual study room … bar prep"** — r/barexam 11 / 3 (06-25). The user created a server called "Bar Prep Baddies".
- **The dominant post type** is "add me, I need friends to unlock the plane". I counted **at least 16 such posts from 08-18 to 09-14 alone**, several also carrying referral codes. That includes one from a self-described "f14 … grade 9" in India.
- **Comment ops:** no founder or brand replies observed in any recovered thread.

---

## Decoded patterns

- **Hook.** The Shorts use **one caption scaffold, reused across accounts**: *"the app is called Focustown btw"*, *"why haven't I been using this sooner? 😭"*, *"have you guys seen this app yet??"*, *"study with real ppl & ur friends using this app"*, *"Invite your friends to study on the best focus app"*. The type is a **secret / discovery hook**. The app appears as the backdrop of a study-with-me vlog, and the name arrives as an aside. That works because it reads as something the creator happened to use, not something they are selling. The **"airplane method"** and "you can find this wheel in focustown ✈️" posts turn a locked in-app space (the Plane) into a hook, and that hook points straight at the friend gate.
- **Loop.** The steps run in this order, and each is first-hand:
  1. **Creator Shorts or TikToks.** At least 11 channels, created 2026-03-31 → 05-14, several on a shared "*.studycorner" naming stem. Two pairs were created within days of each other (03-31/04-03 and 05-14/05-14).
  2. **App Store search, not a link.** Both brand TikToks and the creator bios say "search focustown in the AppStore". Localized titles plus competitor-keyword copy make sure the search lands.
  3. **The friend gate.** Unlocking the Focus Plane requires **5 friends**. That is confirmed by 36kr and by at least 16 user posts. Studying with friends pays **double beans**. The Train is gated on **Pro** (one user post, 07-30).
  4. **Referral codes plus server invite links.** The links carry attribution parameters (`senderUid`, `inviteOriginPlatform=mobile|web`, `sharedLinkType=server|room`).
  5. **Users recruit on their own surfaces**: Reddit, study subs, and "exchange insta ids".
  6. **Monetization**: Pro, beans, and the season pass.
- **The catch in the loop.** Most "add me" posts are **existing users friending strangers to clear the gate**, not users bringing in new people. The gate works mainly as **engagement and graph density**. Only the referral code is plausibly an acquisition incentive, and I cannot see its reward. The friend requirement produces a graph of strangers, not a group of friends holding each other accountable.
- **Buyer.** Students aged about 14–25, girl-coded in the creative ("🎀", "new girl fans", A-levels/GCSE, pre-med, bar prep). They study alone and want company without a camera. The app is global and not US-led (US = 22% of iOS ratings).
- **Cadence read, cross-platform.** Owned accounts: near zero on every platform. Creator network: ~49 recent Shorts per channel × ~11 channels on YouTube alone, which is roughly **500 creator posts** in the visible slice, cross-posted from TikTok. Reddit volume is user-generated at ~2.4/day.
- **Metric being optimized.** Upstream, **App Store search installs**. Downstream, **friend-adds per new user**, because the gate asks for 5. Ratings velocity is a steady ~58/day in the US. **Ratings are not downloads.** That velocity is also consistent with in-app review prompts, which I cannot see.
- **Spec map (in spec but not built comes first):**
  - **IN SPEC, NOT BUILT — a friend code as the invite primitive.** state.md already carries the Finch finding: "a bare friend code propagates anyway". Focustown **corroborates it independently at 500K+ scale.** Users post their codes on Reddit unprompted, with no share artifact involved. This is the second product showing the same result, so the rule should be treated as confirmed rather than as a single-case lesson.
  - **IN SPEC, NOT BUILT — invite attribution.** astra-reveal-loop.md's metrics table says "track via per-card UTM/ref code". Focustown shows the concrete schema already working in production: sender id + origin platform + link type on every invite URL.
  - **IN SPEC, NOT BUILT — the owned account as the distribution surface.** It is inverted here. @altdotego is 7/5/0, and this is now the **third** decode (Erly 09-17, MANDEM 09-25, Focustown today) in which the owned account does no work and a **multi-account creator network** does all of it. The Erly rule ("one account cannot carry this") is corroborated.
  - **NEW — a space unlocked by peer count.** "5 friends unlocks the Plane" is the cheapest possible rendering of a Brotherhood entry gate, and it demonstrably makes users recruit. **The warning comes attached:** a gate that counts friends gets filled with strangers. Brotherhood's gate must count **attesting** peers, not adds, or it will be gamed the same way on day one.
  - **NEW — the vulnerability to exploit.** Focustown **shows presence and never proves it.** Its most-engaged Reddit threads are about bots and AI art: *"same MEI from Myanmar every time"*. That is a live, user-voiced demand for exactly what Alt. Ego's peer-attestation wedge sells. **Presence grows the app. Proof is what users are already asking for once they are inside.**

---

## Concepts

Not applicable. This run was analyze mode. The 41-overlay-line CREATE job (queue #2) is a separate run.

---

## Connect to Alt. Ego

- **Answer to the steer.**
  - **Does a Brotherhood-adjacent loop grow?** Yes. It is at 32K iOS ratings plus 500K+ Play downloads in under 8 months, with a company-stated 15K concurrent users.
  - **On what?** On **content first (a creator farm), store search second, and invite third.** Take away any one of the three and the funnel breaks.
  - **It does not grow on the owned account**, and it does not grow on invite alone. The friend gate mostly recirculates existing users.
- **Funnel stage served:** top (the creator network) and mid (the friend gate).
- **Loop fed:** acquisition (creators → search) and engagement (gate → graph density). Monetization runs on currency and a season pass layered over that graph.
- **Metrics it should move for Alt. Ego:**
  1. **Creator accounts live** (target: 5 accounts posting before beta; today it is 0). This is the Erly/Focustown lever. It needs Kenneth's call on the open 09-20 question, which is still unanswered, and it does **not** depend on the @altdotego follower count.
  2. **Attested-peer adds per new Brotherhood user** (design target: 3). Count attestations, never adds, so the metric cannot be filled with strangers.

---

## Where I'm uncertain

- **The creator network is contracted, but that is inferred, not shown.** The evidence is circumstantial: accounts created after launch, the shared "studycorner" stem, same-day creation dates, 60–98% single-app content, bios that all name the app, and one caption scaffold. I found **no job post, contract, or payout** tying these accounts to Second Round. Pay model and cost per view are unknown.
- **Korea is unexplained.** KR is the #2 storefront (3,735 ratings, #8 free on 06-10 per Diandian via 36kr), yet every creator I found posts in English. Either a Korean creator set exists that my English-language search did not reach, or KR grew on the store chart plus the localized "Study With Friends" title. **Unresolved.**
- **The biggest single-video claim is secondary.** "500K likes, 3,000 comments" (36kr) is unverified. The largest first-hand figure is 416K views on a listicle Short that is not Focustown-dedicated.
- **The presence counters are company-published.** The 15,415 figure could not be confirmed as live. The "bots" allegation comes from users (two posts, 20 and 24 upvotes) and is not proven.
- **Price change.** $6.99 → $9.99/mo comes from two different sources three months apart. It could be regional or a test rather than a repricing.
- **Ratings ≠ installs.** The ~58/day US rate is flat across 12 days. I am calling it **steady, not breaking out further**.
- **For deeper decode, clip into `queue/clippings/` via the Web Clipper and re-run:**
  - tiktok.com/@lisa.studycorner and tiktok.com/@focustown (top videos, comments, and whether the brand replies)
  - instagram.com/getfocustown (the 7 posts)
  - the 36kr article's embedded TikTok (the 500K-like vlog).
