---
agent: bugatti
query: Wishew 4.0 post-launch re-check (D+16). Share-artifact tripwire first, then RP axis, $1=1RP gate, groups, ratings, Android. Diff against the 10-21/10-23 reads.
date: 2026-11-04
mode: default
scope: single company (WISHEW LTD, Companies House 14614244 / wishew.com / App Store id 6499011917 / Play com.wishew.app). All reads are public surfaces. Nothing was signed up for, joined or contacted.
top_finding: Tripwire (a) fired in shipped code. The web bundle Wishew deployed 2026-11-02 18:20Z draws a "Goal reached" card (Goal title, days, Move count, "people helped") as a PNG. Owners and visitors can save it or send it to Instagram Stories, Direct, WhatsApp, Messenger, Messages, Snapchat or X. "Reached" is self-declared: the owner taps "I reached it" and writes a final Move. Nothing attests it. The same build also adds a "Connect Wishew to ChatGPT" integration that can write Goals and Moves, plus an identity-verification flow.
---

**TRIPWIRE (a) FIRED. WISHEW NOW SHIPS A SHAREABLE PROOF CARD, AND IT IS SELF-DECLARED.** iOS is on **v4.0.3 (2026-11-03T08:42:31Z)**, its fourth 4.x release in 15 days. The web bundle was redeployed **2026-11-02 18:20:53Z**. No announcement was found. The 10-21 plan line "Alt. Ego's artifact can't win on being a card" is now live, not hypothetical.

VERIFY: (1) The Goal-reached card and the Stories export are read from **web** code only. Native runtime is unobserved, no account was created, and a server flag could still hide it. (2) The ChatGPT integration is present in code. Whether Wishew is **listed** in ChatGPT's app directory was not checked. (3) Identity verification: provider unidentified, and the date it first shipped is unconfirmed. It was not reported in the 10-21/10-23 reads, but those reads were not looking for it.

# Wishew 4.0 post-launch re-check

## Restate
Maybach's 11-01 queue (watchlist #1) asked for the D+14 re-check, with the share-artifact tripwire as the lead question. Specifically: does any share-card or export UI now capture an image? Then:
- is RP still helper-axis only, or did an achiever attestation ship;
- does $1 = 1 RP still buy the 300-RP Funds gate;
- is there any group construct;
- has rating or rank moved since 10-19;
- what is the Android 4.0 status.

The ask was to diff against the 10-21/10-23 bundle reads and not re-derive company facts. Mode: **default**.

How the diff works: the old entry bundles (`index-55e4c735…`, `index-c14576c8…`) now return 404, so they can't be diffed byte for byte. The baseline is what the 10-21 brief recorded. That was a full 9.6MB 4.0.0 bundle grepped locally, plus 63 first-level 4.0.1 chunks (1.9MB). This pass crawled the 11-02 deploy **recursively: 82 chunks, 11,296,156 bytes, 0 fetch errors**, about 6× the 10-23 coverage. So an "absent on 10-23, present now" result is a solid first sighting only where the 10-21 full-bundle grep also came up empty.

## Findings (sorted by bucket)

### Competitive threats
- **T1. A "Goal reached" card is drawn to PNG and exported to Instagram Stories and six other destinations; the full 4.0.0 bundle had no share-card or story-export strings on 10-21.**
  - Strings (`goals.reached_card`):
    - eyebrow "Goal reached"; title "You reached your Goal", visitor version "{{name}} reached their Goal";
    - subtitle "You kept moving until it became real.";
    - stats `days` / `Moves` / `people helped`;
    - actions "View card", "Share", "Card image saved.";
    - share text `I reached my Goal "{{title}}" on Wishew\n{{url}}`.
  - Code: `goalReachedCardShareImage({ready, draw, onSaved})` encodes a canvas to `image/png` and wraps it in a `File`. It lives in route chunk `[id]-2391c04c…`.
  - Share sheet (`sharing.destinations`): Share, Copy link, Instagram Direct, **Instagram Stories**, WhatsApp, Messenger, Messages, Snapchat, X.
    - The Stories path calls the card's `draw()`, or else falls back to `captureStoryCard(ref)` / `releaseStoryCard`, then `shareToDestination`. While the image renders, the button shows "Preparing…".
    - Shareable content types: **Goal, Move, Comment, Profile**.
  - Goals and Moves also carry server-side `shareImageUrl` / `shareVideoUrl`, an OG head (`ShareOgHead`), and tracked share links (`shareTrackedResource`, `shareCode`).
  - Why the 10-21 lead grep missed it: `captureRef(` still returns **0 hits**, and `react-native-view-shot` still appears only in `licenses-6368eb59…`. Capture runs through Wishew's own `captureStoryCard` wrapper, so the grep spec in the 10-21 brief would have kept saying "not fired". [2][7]
- **T2. "Reached" is the owner's own claim: End Goal → "I reached it" requires only a written final Move.**
  - Lifecycle strings:
    - "End Goal" → "Choose how this Goal ended." → **"I reached it"** / "I stopped";
    - "Write a final Move before completing this Goal."; "Complete Goal"; optional images or videos;
    - "Resume Goal" sends the Goal back to Open, and "Earlier lifecycle entries remain part of its Journey."
  - Attestation search across all 82 chunks:
    - `attest`: 2 hits, both CCPA legal text (IT/FR).
    - `verif…move|milestone`: 1 hit, the `author.verified` field.
    - `witness`: 0.
  - Under the current default config, the card's only third-party number is "people helped". That is the helper axis from the 10-21 read, not anyone confirming the goal was hit. [2]
- **T3. A "Connect Wishew to ChatGPT" integration ships with read and write scopes on Goals and Moves.**
  - Scope strings:
    - "ChatGPT can recognize your Wishew account."
    - Read: "Explore Goals, Moves and Journeys you can access, understand progress and check moderation status."
    - Write: "Turn ideas into Goals through conversation, refine their stories and image covers, save drafts and submit them for moderation." Also "Share what you have done through **Moves**, including images and videos attached in chat."
    - Assist: "discuss the page and feed you are viewing, ask ChatGPT to navigate, scroll or filter."
    - Revocation: through ChatGPT. "Publication follows Wishew's moderation rules."
  - It has its own route chunk, `chatgpt-017d3cd1…` (8,398 bytes). Whether Wishew is listed in ChatGPT's app directory is **(unverified)**. [2]
- **T4. Identity verification sits behind a "missions" banner, and post authors carry a `verified` flag.**
  - Strings: "Verify your identity"; "Verify your account to unlock all features."; "Your identity has been verified!"; reject, timeout and already-verified states. The feed mapping carries `author.verified ?? false`.
  - Provider not identified (3 `inCode` hits look like a variable name, not the Incode SDK).
  - First-shipped date unconfirmed. Coinflow payouts (10-21 P2) would plausibly need KYC **(inference)**. This is the real-identity half of tripwire (c). The group half is still absent (P3). [2]
- **T5. Four iOS releases in 15 days, Android updated the same day as iOS 4.0.3, no release notes of substance.**
  - Releases: 4.0.0 (10-19), 4.0.1 (10-23), 4.0.2 (date not captured; inferred from the numbering), 4.0.3 (11-03T08:42:31Z).
  - 4.0.3 release note: "Small fixes and polish across the app."
  - Google Play `com.wishew.app`: "Updated on Nov 3, 2026". The Play version string and install band were not parsed, so Android being on 4.x is **(inference)**.
  - Web: the entry bundle moved from `index-c14576c8…` (10-22) to `index-5443e7a5…` (1,137,580 bytes, Last-Modified 2026-11-02 18:20:53Z). The HTML also references `index-496d5e2c…`, `__common-0bc7c9ab…`, `_layout-e54248d2…` and `__expo-metro-runtime-8c088df8…`. [1][2][6]

### Fundraising data points
- **F1. No Companies House filing since 2026-08-14. Next dates: CS01 by 2026-11-28, Dec-2025 accounts by 2026-12-31.** The newest eight rows are unchanged from 10-21: RES10/RES11 08-14; PSC07 (Vose ceased) and PSC08 on 08-05; two SH01 on 08-05 (USD 111.4726 → 118.146); AP01 De Caro and Risicato on 07-20; AD01 on 03-18. No MR01. The Red International Holding control question (10-21 F1) gets no new evidence until the CS01. [4]

### Product / positioning insights
- **P1. The RP economy is unchanged in the 11-02 deploy, and `reputationPointsPerDollar` is still present.** In `DEFAULT_APP_CONFIG` (`__common-0bc7c9ab…`):
  - `reputationPointsPerDollar: 1`, `fundraisingReputationThreshold: 300`;
  - `helpfulAwards {commentByAuthor: 30, commentByThirdParty: 10, move: 10}`;
  - `donationContributionPredefinedAmounts [5,10,15,20,25,50,100]`, `withdrawal.minAmountCents 1e4`.
  - Each value is still read as `server ?? DEFAULT`, so all remain server-overridable.
  - The 10-26 falsifier (key missing) did **not** trigger: under defaults, three $100 donations still clear the Funds gate. Terms still read "Last updated: October 2026". [2][5]
- **P2. The growth loop is "ask for a hand", not "show you won".**
  - `share-profile` route (32,014 bytes): a Profile QR with a brand mark, `utm_source` tagging, and an invite landing that reads "An invite from a friend", "{{name}} is asking for a hand.", CTA **"Bring more people in"**.
  - In-app share: "You can share with up to 10 people at a time", with an optional message.
  - The reached card's share text ("I reached my Goal … on Wishew") is the one place the loop switches to the win. [2]
- **P3. Still zero group constructs.**
  - The 82-chunk counts are all non-constructs: `circle` 97 (icons such as `playCircle`), `group` 27, `Group` 13, `grouped` 11, `groups` 10. These are CSS (`boxOrdinalGroup`, `boxFlexGroup`), form `fieldGroup`, notification bundling (`grouped_activity`) and `useUserAccessGroup`, most likely access control **(inference)**.
  - `leaderboard`: 2 hits, both adblock selectors inside `coinflow-withdraw-fecef1fc…`, the same as 10-23. `rank`: message-send ordering.
  - Every pass since 06-29 returns the same result. [2]
- **P4. Ratings are flat 16 days after relaunch. US held at 144 throughout.**

| Storefront | 10-12 | 10-21 | 10-23 | **11-04** |
|---|---|---|---|---|
| US | 144 | 144 | 144 (4.08) | **144 (4.076)** |
| IT | 16 | 18 | 17 | **18 (5.0)** |
| GB | — | 1 | 2 | **2 (5.0)** |
| ES | — | — | 1 | **1** |
| CH | — | — | 1 | **1** |
| DE | — | — | 0 | **0** |
| FR | — | — | 0 | **0** |

  Seven-storefront total: **166**. The US average 4.07639 is the same figure as 10-23's rounded 4.08. App size is 76.5MB, minimum iOS 17.7. [1]
- **P5. "Shake" and Goal subscriptions are now notification categories.** Grouped notifications include "{{count}} shake(s) on your Goal" and "{{count}} subscription(s) to your Goal", alongside likes, comments, replies and new Moves. The 10-21 shake prompt (a viewer asking for the next Move) now feeds back to the owner. [2]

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
    "goal_reached_card": {"fields": ["title", "days", "moves", "people_helped"], "variants": ["owner", "visitor"], "export": "canvas -> image/png File; save + share", "completion_basis": "self-declared ('I reached it' + required final Move)"},
    "capture_path": "captureStoryCard/releaseStoryCard wrapper; captureRef( = 0 hits; react-native-view-shot in licenses only (web)"
  },
  "chatgpt_integration": {"present_in_code": true, "scopes": ["profile", "readGoals", "writeGoals", "writeMoves", "appAssistance"], "directory_listing": "unverified"},
  "identity_verification": {"present_in_code": true, "author_verified_flag": true, "provider": "unidentified", "first_seen": "unconfirmed (not reported 10-21/10-23)"},
  "tripwires": {
    "a_public_proof_artifact": "FIRED (web code, 2026-11-02 deploy): Goal-reached card + Stories export; self-declared",
    "b_peer_attested_status": "UNCHANGED: helper axis; no attestation primitive",
    "c_real_identity_group_status": "HALF: identity verification + author.verified present; zero group constructs"
  },
  "next_hard_dates": {"cs01_due": "2026-11-28", "accounts_due": "2026-12-31"}
}
```

## Implications for Alt. Ego

**Tripwire calls**

| Tripwire | 10-21 | **11-04** | Basis |
|---|---|---|---|
| (a) public, legible proof artifact that leaves the app | not fired, view-shot dependency only | **FIRED** | T1 |
| (b) peer-attested or verified status | fired on the helper axis | **unchanged**: the card certifies the owner's own "I reached it" | T2 |
| (c) real-identity group status | not fired | **half**: verified identity, no groups | T4, P3 |

**1. The card fight is over. What the card certifies is now the whole wedge. Owner: PRISM / Kenneth, Prove-layer spec.** Wishew's card prints title, days, Moves and "people helped" over a completion the owner declared (T1/T2). Alt. Ego can't win by having a card. It wins only if its card shows what Wishew's structurally can't:
- **who attested;**
- **how many real-identity peers did;**
- **from which Brotherhood.**

Copying that would cost Wishew an attestation primitive *and* a group system. Neither exists in 82 chunks (T2/P3). Name the difference out loud: *Wishew's card says you said you did it. Alt. Ego's says who watched you do it.* (inference: positioning line, untested with users)

**2. Updated competitor line for any deck or investor answer. Owner: Kenneth.** The YC and speedrun deadlines (10-30/10-31) have passed. This replaces the 10-21 drop-in wherever Wishew still comes up (64 words; facts from T1–T4, P1, P3, F1, 10-12 map):

> Wishew (London, ~$7.2M filed from Italian family offices) relaunched Oct 19 as a "social network for becoming." Users post goals, earn points for helping others, and share a "Goal reached" card to Instagram once they declare a goal done. $300 in donations unlocks its fundraising tier; there are no groups. Alt. Ego is the proof layer: status you can't buy or self-declare, attested inside a real-identity Brotherhood.

**3. If an agent can post your Moves, a Move isn't proof (T3).** The ChatGPT scopes let a chat write Moves with attached images. That is the strongest argument yet that self-reported progress plus peer *helpfulness* can't certify anything. File it as evidence for the attestation rule, not as a feature to chase. It is also a live distribution channel for a goals app. Whether Alt. Ego wants a ChatGPT surface is a PRISM call, not a bugatti one. No action proposed.

**4. Falsifier for tripwire (c), dated: next pass after the 2026-11-28 CS01.** (c) fires fully if **either** of these appears in the bundle:
- a group, crew or circle construct with membership strings (`members`, `join`, `invite to <group>`);
- `author.verified` rendering on the reached card or the public reputation page (a `verified` badge string or icon in `reached_card` / `reputation`).

Until then, (c) is half-built. Wishew can verify a person but has nowhere to put verified people together.

**5. Fix the watcher spec before anyone builds it. Proposed to ANVIL, Class C, no model.** The 10-21 grep list (`captureRef(` …) would have reported tripwire (a) as *not fired* today (T1). Replace it with: `captureStoryCard|reached_card|instagramStories|shareToDestination|chatgpt:|verify_identity|author\.verified|reputationPointsPerDollar|fundraisingReputationThreshold` plus the group-membership strings in §4. The crawl must be **recursive**: 82 chunks today versus the 63 a single pass reached on 10-23. This is the third time in a row the bundle showed a change before any public surface did (10-17, 10-22, 11-02).

**6. For ferrari's bounded Monday re-run, reuse these and don't re-pull:** iOS 4.0.3 / 2026-11-03T08:42:31Z; US 144 ratings, 4.076; seven-storefront total 166; web deploy 2026-11-02 18:20:53Z, 82 chunks / 11.3MB; 9 share destinations, 4 shareable types; RP config unchanged; last CH filing 2026-08-14. What ferrari should add that bugatti can't: whether the reached card is **showing up in Wishew's own IG/TikTok posts or ads**. That is the real-world test of T1. Code can't answer it.

**7. No change to the bet.** Tripwire (a) was the anticipated one (10-21 Implications §4b), and the wedge sits on (b) and (c), which haven't fired. Nothing was written to `areas/alt-ego/state.md` or `compass.md`.

## Where I'm uncertain
- **Code is not runtime.** Everything in T1–T4 and P1 comes from the publicly served **web** bundle. The native iOS/Android builds were not decompiled, and no account was created (standing rule). A server flag could gate the reached card or the ChatGPT connect flow. No flag key was isolated.
- **First-sighting dating.** The old bundles are 404, so "new since 10-21" holds only where the 10-21 full-bundle grep searched the same terms: share-card, story-export and "share to Instagram" (T1). For the ChatGPT strings, identity verification and the invite landing, all that's known is that they weren't *reported*. They may predate 11-02.
- **"people helped" semantics.** The count is shown on the card, but its definition (RP awarders? donors? Helpful marks given?) wasn't traced.
- **Android version and install band** weren't parsed from the Play HTML. Only the update date was.
- **ChatGPT directory listing** wasn't checked. Code shows the connect flow exists, not that OpenAI lists the app.

## Next pass
- **Ferrari, Mon 11-09 (bounded):** check whether the Goal-reached card appears in Wishew's IG/TikTok posts or ads, and the Play install band and version.
- **Bugatti, after 2026-11-28:** read the CS01 (RIH block, Vose's position) and re-crawl the bundle against the §4 falsifier strings and the §5 grep list. Search ChatGPT's app directory for "Wishew".

## Sources

Accessed 2026-11-04 (12:31Z onward). Tiers: **primary** (company site, app, store API, registry), **internal** (prior bugatti brief).

1. **iTunes lookup API, id 6499011917**, us/it/gb/de/fr/es/ch. https://itunes.apple.com/lookup?id=6499011917&country=us. v4.0.3, 2026-11-03T08:42:31Z, release note, ratings per P4, size 76,537,856 bytes, minOS 17.7. Tier: primary.
2. **Wishew web bundle, 11-02 deploy.** https://app.wishew.com/ → entry `_expo/static/js/web/index-5443e7a5feb1fcbc7be33df07b847914.js` (Last-Modified 2026-11-02 18:20:53 GMT, 1,137,580 bytes), recursive crawl of 82 chunks, 11,296,156 bytes, grepped locally. Key chunks: `__common-0bc7c9ab2a582436690c35957107ebbc.js` (i18n, DEFAULT_APP_CONFIG, sharing, chatgpt, missions), `_layout-e54248d20456886b3534c82b6bc6ec84.js` (share sheet, Stories capture), `[id]-2391c04c857cd0502f97ef08440d6a45.js` (goalReachedCardShareImage), `[id]-23cf03b93e5f7533c857aef3eaa7eb2a.js` (ShareOgHead, helpful awards), `share-profile-3244b7985aa4053018f0c2eb5a246e6a.js`, `chatgpt-017d3cd1eeaaa6ad86a022f1ab211ccf.js`, `licenses-6368eb592984984b3cd1dd4cabc300bd.js`, `coinflow-withdraw-fecef1fca55c396519e7faf3a4c0f11a.js`. Tier: primary.
3. **Prior entry bundles.** `index-55e4c735641f51f04af5e4d703c7cfda.js` and `index-c14576c84a9bf34dc73a37c253d78080.js` both return 404 on 11-04, so the diff runs against the greps recorded in [7]. Tier: primary (negative).
4. **Companies House filing history, WISHEW LTD (14614244).** https://find-and-update.company-information.service.gov.uk/company/14614244/filing-history. Newest row 14 Aug 2026 RES10/RES11; nothing since. Tier: primary.
5. **wishew.com homepage and Terms.** https://wishew.com (title "Wishew | Post a Move"), https://wishew.com/terms ("Last updated: October 2026"), `/api/subscribers` → 404. Tier: primary.
6. **Google Play, com.wishew.app.** https://play.google.com/store/apps/details?id=com.wishew.app&hl=en_US&gl=US. "Updated on Nov 3, 2026". Tier: primary.
7. **Bugatti, Wishew 4.0 verify pass, 2026-10-21 (re-read 10-23).** `JARVIS/wiki/raw/agents/bugatti/2026-10-21-wishew-40-verify-pass.md`. Baseline greps, config, ratings, tripwire states. Tier: internal.
8. **Bugatti, Wishew deep map, 2026-10-12.** `areas/alt-ego/bugatti/2026-10-12-wishew-deep-map/brief.md`. Filed equity (~$7.2M), founders, tripwire definitions. Tier: internal.

### Triangulation notes
- **Release state (4.0.3 on 11-03, web on 11-02):** iTunes API [1], Play update date [6] and the bundle's Last-Modified [2] are three separate company surfaces that agree. Confirmed.
- **Goal-reached card and Stories export:** a single artifact [2], but across three independent code sites: i18n strings, the canvas encoder in a route chunk, and the share-sheet destination handler. Confirmed in code; runtime unobserved.
- **No attestation, no groups:** [2] and [5] agree. Both are company documents, so this is absence of evidence across 11.3MB, not proof of absence in native builds.
- **RP config unchanged:** [2] vs [7]. Same keys and values. Confirmed as default config.
- **Funding unchanged:** [4] vs [7]/[8]. Confirmed.
