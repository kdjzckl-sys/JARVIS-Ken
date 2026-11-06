---
agent: bugatti
query: Wishew 4.0 post-launch re-check (D+16). Share-artifact tripwire first, then RP axis, $1=1RP gate, groups, ratings, Android. Diff against the 10-21/10-23 reads.
date: 2026-11-04
mode: default
scope: single company (WISHEW LTD, Companies House 14614244 / wishew.com / App Store id 6499011917 / Play com.wishew.app). All reads are public surfaces. Nothing was signed up for, joined or contacted.
top_finding: The web bundle Wishew deployed 2026-11-02 18:20Z draws a "Goal reached" card (Goal title, days, Move count, "people helped") to PNG. Owners and visitors can save it or send it to Instagram Stories, Instagram Direct, WhatsApp, Messenger, Messages, Snapchat or X. A Goal becomes "reached" when its owner taps "I reached it" and writes a final Move; no string in the 82 crawled chunks records a second person confirming it. The same build carries a "Connect Wishew to ChatGPT" integration with write scopes on Goals and Moves, and an identity-verification flow.
---

**WISHEW NOW SHIPS AN EXPORTABLE "GOAL REACHED" CARD. THE COMPLETION IT PRINTS IS SELF-DECLARED.** iOS is on **v4.0.3 (2026-11-03T08:42:31Z)**, the fourth 4.x release in 15 days. Google Play reads "Updated on Nov 3, 2026". The web bundle was redeployed **2026-11-02 18:20:53Z**. No announcement, blog post or release note describing the card was found; the 4.0.3 note reads "Small fixes and polish across the app." Tripwire calls are in Implications, not here.

VERIFY: (1) The Goal-reached card and the Stories export are read from **web** code only. Native runtime is unobserved, no account was created, and a server flag could still hide either. (2) The ChatGPT integration is present in code. Whether Wishew is **listed** in ChatGPT's app directory was not checked. (3) Identity verification: provider unidentified, first-shipped date unconfirmed. It was not reported in the 10-21/10-23 reads, but those reads did not search for it.

# Wishew 4.0 post-launch re-check

## Restate
Maybach's 11-01 queue (watchlist #1) asked for the D+14 re-check, lead question first: does any share-card or export UI now capture an image? Then: is RP still awarded only for helping others, or did an achiever attestation ship; does $1 = 1 RP still buy the 300-RP Funds gate; is there any group construct; have ratings or rank moved since 10-19; what is Android's 4.0 status. Diff against the 10-21/10-23 bundle reads; don't re-derive company facts. Mode: **default**.

How the diff works. The old entry bundles (`index-55e4c735…`, `index-c14576c8…`) now return 404, so no byte-for-byte diff is possible. The baseline is what the 10-21 brief recorded: a full 9.6MB 4.0.0 bundle grepped locally, plus 63 first-level 4.0.1 chunks (1.9MB). This pass crawled the 11-02 deploy **recursively: 82 chunks, 11,296,156 bytes, 0 fetch errors**, about 6× the 10-23 coverage. "Absent on 10-21, present now" is a first sighting only where the 10-21 full-bundle grep searched the same terms.

## Findings (sorted by bucket)

### Competitive threats
- **T1. A "Goal reached" card is drawn to PNG and sent to Instagram Stories plus six other destinations. The 10-21 grep of the full 9.6MB 4.0.0 bundle found no share-card or story-export strings.**
  - Strings (`goals.reached_card`): eyebrow "Goal reached"; title "You reached your Goal", visitor version "{{name}} reached their Goal"; subtitle "You kept moving until it became real."; stats `days` / `Moves` / `people helped`; actions "View card", "Share", "Card image saved."; share text `I reached my Goal "{{title}}" on Wishew` followed by the Goal URL.
  - Encoder: `goalReachedCardShareImage({ready, draw, onSaved})` writes a canvas to `image/png` and wraps it in a `File`, in route chunk `[id]-2391c04c…`.
  - Share sheet (`sharing.destinations`): Share, Copy link, Instagram Direct, **Instagram Stories**, WhatsApp, Messenger, Messages, Snapchat, X. The Stories path calls the card's `draw()`, falls back to `captureStoryCard(ref)` / `releaseStoryCard`, then calls `shareToDestination`; the button reads "Preparing…" while the image renders. Shareable content types: **Goal, Move, Comment, Profile**.
  - Server side: Goals and Moves carry `shareImageUrl` / `shareVideoUrl`, an OG head (`ShareOgHead`), and tracked links (`shareTrackedResource`, `shareCode`).
  - Capture path: `captureRef(` returns **0 hits** across 82 chunks, and `react-native-view-shot` appears only in `licenses-6368eb59…`. The image comes from Wishew's own `captureStoryCard` wrapper and the canvas encoder above. [2][7]
- **T2. The owner marks a Goal reached: End Goal → "I reached it" requires only a written final Move.**
  - Lifecycle strings: "End Goal" → "Choose how this Goal ended." → **"I reached it"** / "I stopped"; "Write a final Move before completing this Goal."; "Complete Goal"; optional images or videos. "Resume Goal" returns it to Open, and "Earlier lifecycle entries remain part of its Journey."
  - Attestation search, all 82 chunks: `attest` 2 hits, both CCPA legal text (IT/FR); `verif…move|milestone` 1 hit, the `author.verified` field; `witness` 0.
  - Of the four card stats, title, days and Move count derive from the owner's own Goal and posts. The fourth, "people helped", has an untraced definition (see Where I'm uncertain). [2]
- **T3. A "Connect Wishew to ChatGPT" integration ships with read and write scopes on Goals and Moves.**
  - Scopes: "ChatGPT can recognize your Wishew account." Read: "Explore Goals, Moves and Journeys you can access, understand progress and check moderation status." Write: "Turn ideas into Goals through conversation, refine their stories and image covers, save drafts and submit them for moderation" and "Share what you have done through **Moves**, including images and videos attached in chat." Assist: "discuss the page and feed you are viewing, ask ChatGPT to navigate, scroll or filter." Revocation runs through ChatGPT; "Publication follows Wishew's moderation rules."
  - Own route chunk: `chatgpt-017d3cd1…` (8,398 bytes). Directory listing **(unverified)**. [2]
- **T4. Identity verification sits behind a "missions" banner, and feed posts carry an `author.verified` flag.**
  - Strings: "Verify your identity"; "Verify your account to unlock all features."; "Your identity has been verified!"; reject, timeout and already-verified states. Feed mapping: `author.verified ?? false`.
  - Provider unidentified; the 3 `inCode` hits read as a variable name, not the Incode SDK. Coinflow handles withdrawals (10-21 P2), and a payout processor would plausibly require KYC **(inference)**. First-shipped date unconfirmed. [2]
- **T5. Four iOS releases in 15 days; Android updated the same day as iOS 4.0.3.**
  - iOS: 4.0.0 (10-19), 4.0.1 (10-23), 4.0.2 (date not captured; inferred from numbering), 4.0.3 (11-03T08:42:31Z, "Small fixes and polish across the app.").
  - Google Play `com.wishew.app`: "Updated on Nov 3, 2026". Version string and install band not parsed, so Android on 4.x is **(inference)**.
  - Web: entry moved from `index-c14576c8…` (10-22) to `index-5443e7a5…` (1,137,580 bytes, Last-Modified 2026-11-02 18:20:53Z). The HTML also references `index-496d5e2c…`, `__common-0bc7c9ab…`, `_layout-e54248d2…`, `__expo-metro-runtime-8c088df8…`. [1][2][6]

### Fundraising data points
- **F1. No Companies House filing since 2026-08-14. Next dates: CS01 by 2026-11-28, Dec-2025 accounts by 2026-12-31.** The newest eight rows match 10-21: RES10/RES11 08-14; PSC07 (Vose ceased) and PSC08 08-05; two SH01 08-05 (USD 111.4726 → 118.146); AP01 De Caro and Risicato 07-20; AD01 03-18. No MR01. No filing since 10-21 bears on whether LMDV's move into Red International Holding S.A. (Luxembourg) is an exit or a re-papering (10-21 F1); the CS01 is the next document that would. [4]

### Product / positioning insights
- **P1. RP values in the 11-02 deploy match 10-21, and `reputationPointsPerDollar` is still present.** `DEFAULT_APP_CONFIG` (`__common-0bc7c9ab…`): `reputationPointsPerDollar: 1`, `fundraisingReputationThreshold: 300`; `helpfulAwards {commentByAuthor: 30, commentByThirdParty: 10, move: 10}`; `donationContributionPredefinedAmounts [5,10,15,20,25,50,100]`; `withdrawal.minAmountCents 1e4` ($100). Each is read as `server ?? DEFAULT`, so all are server-overridable. Under these defaults, $300 in donations yields 300 RP, the Funds threshold: three taps of the largest preset ($100). Terms still read "Last updated: October 2026". [2][5]
- **P2. Invite and profile-share copy asks the recipient to help. The reached-card share text is the one share string that states a completion.**
  - `share-profile` route (32,014 bytes): Profile QR with brand mark, `utm_source` tagging, invite landing reading "An invite from a friend", "{{name}} is asking for a hand.", CTA **"Bring more people in"**.
  - In-app share: "You can share with up to 10 people at a time", optional message.
  - Reached card: `I reached my Goal "{{title}}" on Wishew` (T1). [2]
- **P3. Zero group constructs in 82 chunks.** Counts: `circle` 97 (icons such as `playCircle`), `group` 27, `Group` 13, `grouped` 11, `groups` 10. Hits are CSS (`boxOrdinalGroup`, `boxFlexGroup`), form `fieldGroup`, notification bundling (`grouped_activity`) and `useUserAccessGroup`, most likely access control **(inference)**. `leaderboard`: 2 hits, both adblock selectors in `coinflow-withdraw-fecef1fc…`, same as 10-23. `rank`: message-send ordering. Same result on every pass since 06-29. [2]
- **P4. Ratings flat 16 days after relaunch; US held at 144 throughout.**

| Storefront | 10-12 | 10-21 | 10-23 | **11-04** |
|---|---|---|---|---|
| US | 144 | 144 | 144 (4.08) | **144 (4.076)** |
| IT | 16 | 18 | 17 | **18 (5.0)** |
| GB | — | 1 | 2 | **2 (5.0)** |
| ES | — | — | 1 | **1** |
| CH | — | — | 1 | **1** |
| DE | — | — | 0 | **0** |
| FR | — | — | 0 | **0** |

  Seven-storefront total: **166**. US average 4.07639, the same figure 10-23 rounded to 4.08. Size 76.5MB, minimum iOS 17.7. [1]
- **P5. "Shake" and Goal subscriptions are now notification categories.** Grouped notifications include "{{count}} shake(s) on your Goal" and "{{count}} subscription(s) to your Goal", alongside likes, comments, replies and new Moves. The 10-21 shake prompt (a viewer asking the owner for the next Move) now also generates an owner notification. [2]

## Structured data

```json
{
  "rounds": [],
  "investor_moves": [],
  "ranks": [],
  "releases": [
    {"version": "4.0.0", "platform": "ios", "date": "2026-10-19T20:50:36Z"},
    {"version": "4.0.1", "platform": "ios", "date": "2026-10-23T06:43:16Z"},
    {"version": "4.0.2", "platform": "ios", "date": null, "note": "inferred from numbering; not captured"},
    {"version": "4.0.3", "platform": "ios", "date": "2026-11-03T08:42:31Z", "notes": "Small fixes and polish across the app."},
    {"version": null, "platform": "android", "date": "2026-11-03", "note": "Play 'Updated on Nov 3, 2026'; version string not parsed"},
    {"version": "web", "platform": "web", "date": "2026-11-02T18:20:53Z", "entry": "index-5443e7a5feb1fcbc7be33df07b847914.js", "chunks": 82, "bytes": 11296156}
  ],
  "store_metrics_2026_11_04": {"us": [144, 4.076], "it": [18, 5.0], "gb": [2, 5.0], "es": [1, 5.0], "ch": [1, 5.0], "de": [0, null], "fr": [0, null], "total": 166},
  "app_config_2026_11_02": {
    "fundraisingReputationThreshold": 300,
    "reputationPointsPerDollar": 1,
    "helpfulAwards": {"commentByAuthor": 30, "commentByThirdParty": 10, "move": 10},
    "withdrawal_min_cents": 10000,
    "donation_predefined_amounts": [5, 10, 15, 20, 25, 50, 100],
    "source": "DEFAULT_APP_CONFIG in __common-0bc7c9ab2a582436690c35957107ebbc.js; server ?? default",
    "changed_vs_2026_10_21": false
  },
  "share_surface": {
    "content_types": ["Goal", "Move", "Comment", "Profile"],
    "destinations": ["share", "copy", "instagramDirect", "instagramStories", "whatsapp", "messenger", "messages", "snapchat", "x"],
    "in_app_recipients_max": 10,
    "goal_reached_card": {"fields": ["title", "days", "moves", "people_helped"], "variants": ["owner", "visitor"], "export": "canvas -> image/png File; save + share", "completion_basis": "owner taps 'I reached it' + required final Move"},
    "capture_path": "captureStoryCard/releaseStoryCard wrapper; captureRef( = 0 hits; react-native-view-shot in licenses only (web)"
  },
  "attestation_strings": {"attest": "2 (CCPA legal text)", "verif_move_milestone": "1 (author.verified)", "witness": 0},
  "group_constructs": 0,
  "chatgpt_integration": {"present_in_code": true, "scopes": ["profile", "readGoals", "writeGoals", "writeMoves", "appAssistance"], "directory_listing": "unverified"},
  "identity_verification": {"present_in_code": true, "author_verified_flag": true, "provider": "unidentified", "first_seen": "unconfirmed (not reported 10-21/10-23)"},
  "next_hard_dates": {"cs01_due": "2026-11-28", "accounts_due": "2026-12-31"},
  "alt_ego_tripwire_calls": {
    "basis": "Implications table below; judgments, not observations",
    "a_public_proof_artifact": "FIRED (T1)",
    "b_peer_attested_status": "UNCHANGED (T2)",
    "c_real_identity_group_status": "HALF (T4 + P3)"
  }
}
```

## Implications for Alt. Ego

**Tripwire calls** (definitions from the 10-12 map [8])

| Tripwire | 10-21 | **11-04** | Basis |
|---|---|---|---|
| (a) public, legible proof artifact that leaves the app | not fired; view-shot in licenses only | **FIRED** | T1: card exports to IG Stories + 6 destinations |
| (b) peer-attested or verified status | fired on the helper axis only | **unchanged** | T2: completion is the owner's own tap; 0 `witness`, 0 attestation strings |
| (c) real-identity group status | not fired | **half** | T4: identity verification + `author.verified`; P3: 0 group constructs |

**1. Having a card no longer separates Alt. Ego from Wishew. What the card certifies does. Owner: PRISM / Kenneth, Prove-layer spec.** The 10-21 plan line "Alt. Ego's artifact can't win on being a card" was written as a contingency; T1 makes it the current state. Wishew's card prints title, days, Moves and "people helped" over a completion its owner declared (T1, T2). An Alt. Ego card has to print what Wishew's can't today: **who attested, how many real-identity peers did, and from which Brotherhood**. Copying that costs Wishew an attestation primitive *and* a group system; neither string family exists in 11.3MB (T2, P3). The line: *Wishew's card says you said you did it. Alt. Ego's says who watched you do it.* **(inference: positioning line, untested with users)**

**2. Wishew's share loop recruits helpers; its card is the one surface that broadcasts a win (P2).** Every invite string asks the recipient for a hand ("{{name}} is asking for a hand.", "Bring more people in"). Only the reached card says "I reached my Goal." Alt. Ego's Brotherhood share moment can be the attested win itself, which is a different post in someone's Stories feed from Wishew's help request. **(inference: read of copy, not of share volume; ferrari's IG/TikTok check in §8 is the test)**

**3. Status on Wishew is still purchasable at $300 (P1).** The 10-26 falsifier was "`reputationPointsPerDollar` disappears from config". It did not trigger: under defaults, three $100 donations clear the 300-RP Funds gate. Keep "status you can't buy" in the competitor line until a pass shows the key gone or the rate at 0.

**4. Updated competitor line for any deck or investor answer. Owner: Kenneth.** The YC (10-31) and speedrun (10-30) deadlines have passed. This replaces the 10-21 drop-in wherever Wishew still comes up (64 words; facts from T1–T4, P1, P3, F1 and the 10-12 map):

> Wishew (London, ~$7.2M filed from Italian family offices) relaunched Oct 19 as a "social network for becoming." Users post goals, earn points for helping others, and share a "Goal reached" card to Instagram once they declare a goal done. $300 in donations unlocks its fundraising tier; there are no groups. Alt. Ego is the proof layer: status you can't buy or self-declare, attested inside a real-identity Brotherhood.

**5. If a ChatGPT session can post your Moves, a Move isn't proof (T3).** The `writeMoves` scope lets a chat publish Moves with attached images, subject only to moderation. That is the strongest evidence on file that self-reported progress plus peer helpfulness can't certify an outcome. File it under the attestation rule, not as a feature to chase. It is also a live distribution channel for a goals app; whether Alt. Ego wants a ChatGPT surface is PRISM's call. No action proposed. **(inference)**

**6. Falsifier for tripwire (c), dated: next pass after the 2026-11-28 CS01.** (c) fires fully if **either** appears in the bundle: a group, crew or circle construct with membership strings (`members`, `join`, `invite to <group>`); or `author.verified` rendering on the reached card or public reputation page (a `verified` badge string or icon in `reached_card` / `reputation`). Until then Wishew can verify a person (T4) but has nowhere to put verified people together (P3).

**7. Fix the watcher spec before anyone builds it. Proposed to ANVIL, Class C, no model.** The 10-21 grep list led with `captureRef(`, which returns 0 hits today (T1 capture path), so it would have reported (a) as not fired. Replace it with `captureStoryCard|reached_card|instagramStories|shareToDestination|chatgpt:|verify_identity|author.verified|reputationPointsPerDollar|fundraisingReputationThreshold` plus the §6 membership strings, and crawl **recursively** (82 chunks today vs 63 on a single pass 10-23). Third time running the bundle showed a change before any public surface did: 10-17, 10-22, 11-02.

**8. For ferrari's bounded Monday re-run, reuse these and don't re-pull:** iOS 4.0.3 / 2026-11-03T08:42:31Z; US 144 ratings at 4.076; seven-storefront total 166; web deploy 2026-11-02 18:20:53Z, 82 chunks / 11.3MB; 9 share destinations, 4 shareable types; RP config unchanged; last CH filing 2026-08-14. What ferrari adds that code can't: whether the reached card **appears in Wishew's own IG/TikTok posts or paid ads**. That is the real-world test of T1 and of §2.

**9. No change to the bet.** (a) was the anticipated tripwire (10-21 Implications §4b); the wedge rests on (b) and (c), and neither fired fully. Nothing written to `areas/alt-ego/state.md` or `compass.md`.

## Where I'm uncertain
- **Code is not runtime.** T1–T4 and P1 come from the publicly served **web** bundle. Native iOS/Android builds were not decompiled and no account was created (standing rule). A server flag could gate the reached card or the ChatGPT connect flow; no flag key was isolated.
- **First-sighting dating.** With the old bundles at 404, "new since 10-21" holds only for terms the 10-21 full-bundle grep searched: share-card, story-export, "share to Instagram" (T1). The ChatGPT strings, identity verification and the invite landing were only *not reported*; they may predate 11-02.
- **"people helped" semantics.** Displayed on the card; definition (RP awarders, donors, Helpful marks given or received) not traced.
- **Android version and install band** not parsed from the Play HTML; only the update date.
- **ChatGPT directory listing** not checked. Code shows the connect flow exists, not that OpenAI lists the app.

## Next pass
- **Ferrari, Mon 11-09 (bounded):** does the Goal-reached card appear in Wishew's IG/TikTok posts or ads; Play install band and version.
- **Bugatti, after 2026-11-28:** read the CS01 (Red International Holding block, Vose's position); re-crawl the bundle against the Implications §6 falsifier strings and the §7 grep list; search ChatGPT's app directory for "Wishew".

## Sources

Accessed 2026-11-04 (12:31Z onward). Tiers: **primary** (company site, app, store API, registry), **internal** (prior bugatti brief).

1. **iTunes lookup API, id 6499011917**, us/it/gb/de/fr/es/ch. https://itunes.apple.com/lookup?id=6499011917&country=us. v4.0.3, 2026-11-03T08:42:31Z, release note, ratings per P4, size 76,537,856 bytes, minOS 17.7. Tier: primary.
2. **Wishew web bundle, 11-02 deploy.** https://app.wishew.com/ → entry `_expo/static/js/web/index-5443e7a5feb1fcbc7be33df07b847914.js` (Last-Modified 2026-11-02 18:20:53 GMT, 1,137,580 bytes), recursive crawl of 82 chunks, 11,296,156 bytes, grepped locally. Key chunks: `__common-0bc7c9ab2a582436690c35957107ebbc.js` (i18n, DEFAULT_APP_CONFIG, sharing, chatgpt, missions), `_layout-e54248d20456886b3534c82b6bc6ec84.js` (share sheet, Stories capture), `[id]-2391c04c857cd0502f97ef08440d6a45.js` (goalReachedCardShareImage), `[id]-23cf03b93e5f7533c857aef3eaa7eb2a.js` (ShareOgHead, helpful awards), `share-profile-3244b7985aa4053018f0c2eb5a246e6a.js`, `chatgpt-017d3cd1eeaaa6ad86a022f1ab211ccf.js`, `licenses-6368eb592984984b3cd1dd4cabc300bd.js`, `coinflow-withdraw-fecef1fca55c396519e7faf3a4c0f11a.js`. Tier: primary.
3. **Prior entry bundles.** `index-55e4c735641f51f04af5e4d703c7cfda.js` and `index-c14576c84a9bf34dc73a37c253d78080.js` both 404 on 11-04; the diff runs against the greps recorded in [7]. Tier: primary (negative).
4. **Companies House filing history, WISHEW LTD (14614244).** https://find-and-update.company-information.service.gov.uk/company/14614244/filing-history. Newest row 14 Aug 2026 RES10/RES11; nothing since. Tier: primary.
5. **wishew.com homepage and Terms.** https://wishew.com (title "Wishew | Post a Move"), https://wishew.com/terms ("Last updated: October 2026"), `/api/subscribers` → 404. Tier: primary.
6. **Google Play, com.wishew.app.** https://play.google.com/store/apps/details?id=com.wishew.app&hl=en_US&gl=US. "Updated on Nov 3, 2026". Tier: primary.
7. **Bugatti, Wishew 4.0 verify pass, 2026-10-21 (re-read 10-23).** `JARVIS/wiki/raw/agents/bugatti/2026-10-21-wishew-40-verify-pass.md`. Baseline greps, config, ratings, tripwire states. Tier: internal.
8. **Bugatti, Wishew deep map, 2026-10-12.** `areas/alt-ego/bugatti/2026-10-12-wishew-deep-map/brief.md`. Filed equity (~$7.2M), founders, tripwire definitions. Tier: internal.

### Triangulation notes
- **Release state (iOS 4.0.3 on 11-03, web on 11-02):** iTunes API [1], Play update date [6] and the bundle's Last-Modified [2] are three separate company surfaces that agree. Confirmed.
- **Goal-reached card and Stories export:** one artifact [2], three independent code sites: i18n strings, the canvas encoder in a route chunk, the share-sheet destination handler. Confirmed in code; runtime unobserved.
- **No attestation, no groups:** [2] and [5] agree. Both are company documents, so this is absence of evidence across 11.3MB, not proof of absence in native builds.
- **RP config unchanged:** [2] vs [7]; same keys and values. Confirmed as default config.
- **Funding unchanged:** [4] vs [7]/[8]. Confirmed.
