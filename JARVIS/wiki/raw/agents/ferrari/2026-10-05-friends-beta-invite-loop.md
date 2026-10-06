---
agent: ferrari
query: Draft three Alt. Ego concepts (top/mid/bottom) for the friends-beta second-wave invite loop, translating the Focustown friend gate; cover the D2-D7 ask, the forwardable plain-text result line, and how to measure invited-by vs organic (maybach 2026-10-04 #1). Autoresearch retry: add a per-platform accessed-vs-blocked ingest for IG, TikTok, YT Shorts, X, Reddit.
date: 2026-10-06
mode: create
platforms: [instagram, tiktok, youtube_shorts, x, reddit, direct_message]
subject: Alt. Ego friends beta (opened Mon 2026-10-05), second-wave invite loop, all drafted for Kenneth to hand-send. Reference = Focustown (Second Round Inc., iOS id6758457625), re-pulled live 2026-10-06 on all 5 platforms.
top_finding: "Re-pulled today, Focustown's own subreddit shows what a count-based friend gate actually produces: 10 of the 19 r/focustown posts from 09-28 to 10-04 are strangers asking strangers to add them, and 4 posts on 10-03 were removed by moderators. Meanwhile store ratings slowed from ~58/day to ~47/day and the brand IG grew +170 in 7 days with zero new posts. The gate fills with strangers. Alt. Ego's version has to count attested pairs of named people, never adds. The app still cannot record who invited whom (no invite column, query string dropped client-side, invite toast is false), so week 1 runs on a hand ledger."
lineage_tags: "[N] native first-hand fetch Â· [M] API mirror (fxtwitter / pullpush) Â· [O] YouTube oEmbed Â· [S] App Store iTunes lookup API Â· [R] app repo at a pinned commit Â· [P] prior decode 2026-09-29 (not re-pulled) Â· [A] assumption / target, not data"
revisions:
  - { iter: 1, prior_score: 17, new_score: 19, ts: 2026-10-06T00:55:14, source: autoresearch_loop }
---
# Friends beta, second wave: the Focustown friend gate, re-pulled on 5 platforms and translated for a web app

## TL;DR

Keep Focustown's friend gate, drop its store-search leg, and fix its flaw. Today's re-pull gives first-hand evidence of the flaw: more than half of r/focustown's last week is "add me" posts between strangers [M], because the gate counts adds, not people you know. Alt. Ego's week-1 gate is reciprocal and named: a finisher names 1â€“3 specific people, and the gate only "opens" when both have finished and swapped results. The metric is **attested pairs**, not invites sent. The app cannot attribute any of this today [R], so week 1 runs on a hand ledger; a client-only `?via=` change closes the gap without a migration.

## Live ingest: accessed vs blocked, per platform (pulled 2026-10-06)

Every row says what was reached, how, and what was not. Controls are Alt. Ego's own handle (@altdotego) on each platform, which double as the "where can the concepts even run" check.

### Instagram

- **Accessed [N]:** `og:description` from instagram.com/<handle> with the `facebookexternalhit/1.1` UA.
  - **@getfocustown: 3,566 followers Â· 4 following Â· 7 posts.** On 09-29 it was 3,396 / 4 / 7 [P]. That is **+170 in 7 days (+5.0%) with zero new posts.** The brand account grows as a by-product of the app, not the other way round.
  - **@altdotego: 7 Â· 5 Â· 0** (unchanged from 09-29 [P]). This is the only owned surface Concept 3 can run on, and it reaches â‰¤7 followers.
- **Blocked:** post-level captions, likes, comments and Stories for both accounts (login wall). No IG engagement figure appears in this brief.

### TikTok

- **Accessed [N]:** server-rendered profile JSON from tiktok.com/@<handle> (statusCode 0 = exists, 10221 = absent).
  - **@getfocustown: 53 followers Â· 7 videos Â· 133 likes**, identical to 09-29 [P]. Dormant.
  - **@focustown: 233 followers Â· 37 videos Â· 881 likes.** Followers 226 â†’ 233 since 09-29 [P]; likes unchanged at 881. Dormant.
  - **@altdotego: statusCode 10221 = does not exist.**
- **Blocked:** video-level captions, views and comments for every account (the SSR payload carries no item list without a session). The 09-29 creator-account table [P] was **not re-pulled** this run, so no TikTok creator movement is claimed.

### YouTube Shorts

- **Accessed [N]:** youtube.com/@getfocustown â†’ **HTTP 404**; youtube.com/@altdotego â†’ **HTTP 404**. Neither brand has a channel.
- **Accessed [N]+[O]:** the public Shorts-filtered search for "focustown app" returned 27 video ids; the first 12 resolved via oEmbed to **8 channels**: @studywkristen (3), @itsroxc_focus (2), @lisa.studycorner (2), @Kyle.studycorner, @study_w_bri, @angelicalley, @cozygamingco, @focuswithshella.
  - **@study_w_bri, @angelicalley and @cozygamingco are not in the 09-29 decode's list** [P]. I did not pull their upload dates, so "not in the prior list" is all that is claimed, not "new since 09-29".
  - The caption scaffold is unchanged and now **names the friend mechanic directly** in 3 of 12 titles: "Invite your friends to study on the best focus app" (@Kyle.studycorner), "study with real ppl & ur friends using this app" (@studywkristen), "Add your friends and study together!" (@itsroxc_focus) [O].
- **Blocked:** view counts and upload dates (not parsed from `ytInitialData` this run). No Shorts view figure is used here.

### X

- **Accessed [M]:** api.fxtwitter.com (mirror, not native; native x.com is walled without login).
  - **@getfocustown: 30 followers Â· 0 following Â· 9 posts**, joined 2026-07-29. 29 on 09-29 [P]. The bio still advertises "Summer season pass out now until Aug 31st!", now five weeks stale.
  - **@altdotego: mirror returns 404 (not found).** Native was not checked, so "no X account" rests on the mirror only.
- **Blocked:** native x.com profile and posts.

### Reddit

- **Blocked [N]:** `reddit.com/r/focustown/about.json` â†’ **HTTP 403**.
- **Accessed [M]:** api.pullpush.io submission search, r/focustown, window 09-28 â†’ 10-06. **19 posts returned, latest 10-04** (pullpush lags ~2 days, so 10-05/10-06 are missing, not zero). Hand-classified from title + first 140 chars of body:

  | Bucket | Posts | Examples (verbatim titles) |
  |---|---|---|
  | **Strangers seeking friends / "add me"** | **10** | "need friends!!" ("I'll add anyone back i literally have no one as a friend"), "Add meeeðŸ¥°", "let's be friends!", "igcse student looking for friends!!", "Zoek vrienden ðŸ‡³ðŸ‡± iedereen is welkom", "Looking for Readers" ("drop your username so I can add you") |
  | Servers / group rooms | 4 | "made a server for people studying stem!!", "AWESOME server find 'official focustown server'" ("almost 1000 people") |
  | Product complaints / other | 5 | "will focus town ever start moving toward using human art", "Why is Focustown laggy when you join rooms?", a cross-region friend-session update bug |

  - **4 posts on 10-03 show `[removed]`** ("WINTER ARC IN SERVER", "Join quick", "Looking for friends!", "What's this app about"). The 09-29 decode saw no moderator activity [P]. Someone is now pruning the add-me traffic.
  - The 140-char snippets show **no referral or friend codes**; the 09-29 sample had them (e.g. "Friend Code: FYR6GW â€¦ I only need 3 more!") [P]. Codes may sit past the snippet cut, so this is "not seen", not "gone".
  - **Score and comment counts are pullpush ingest-time snapshots** (all 0â€“1) and are not used as engagement data.
- **@altdotego / Alt. Ego on Reddit:** not checked. No owned subreddit is claimed anywhere in the repo, and none is proposed here.

### Store (context, not a social platform)

- **[S] iTunes lookup, US:** Focustown **7,365 ratings, v2.2.6 shipped 2026-10-06.** 7,035 on 09-29 [P] â†’ **+330 / 7d â‰ˆ 47/day**, down from ~58/day [P]. Ratings are a proxy for installs, not installs.

### What the re-pull changes

1. **The flaw is now measured, not inferred.** 10/19 (53%) of the subreddit's week is gate-filling between strangers, and moderation started pruning it. A count-based gate turns the community into a lobby.
2. **Velocity is slowing while the gate keeps running** (~58 â†’ ~47 ratings/day). One week is not a trend; it is a reason not to copy the count-based version.
3. **Alt. Ego has exactly one live surface (IG, 7 followers) and zero on TikTok, YouTube, X, Reddit.** That is why two of the three concepts below are DMs: the only distribution Alt. Ego owns this week is Kenneth's own message threads and the finishers'.

## Reference list (refreshed this run)

- **Still on:** Focustown (re-pulled on all 5 platforms above; the primary reference). Wayk, Erly, Yope, Tomo and Archetype (negative control) carry forward at their 09-29 figures [P]; not re-pulled, no movement claimed.
- **Watch:** Shapes stays on WATCH-for-drop; the drop call is due at the next first-hand pull of it, not this one.
- **Added:** none. The three YT channels not in the 09-29 list are Focustown creator-farm members, not new references.
- **Dropped:** none.
- **Not used as a target:** a vendor page (lazyweb.com, secondary) claiming 19â€“25% of ~800 apps show an invite screen and "20â€“40% of signups" from referral. Vendor-aggregated, unverifiable; cited only to say an invite surface is table stakes.

## How Focustown's loop maps onto Alt. Ego

**The loop, cause and effect:** creator Short names the app as an aside (secret/discovery hook) â†’ viewer searches the store â†’ new user hits the 5-friend gate on the Focus Plane â†’ user lacks 5 friends who use it â†’ user posts "add me" on r/focustown â†’ strangers add each other â†’ gate clears, but the "friend" graph is strangers, so the presence it shows is unproven â†’ users complain about bots and AI art [P][M]. **The metric Focustown's gate optimizes is friend-count.** Alt. Ego's should be **pairs where both people finished and swapped**.

| Focustown leg | Transfers? | Alt. Ego translation |
|---|---|---|
| Creator farm â†’ content | Not this week | Open question since 09-20 (creator accounts). No owned TikTok/YT exists [N]. |
| App Store search | **No** | Alt. Ego is web. The forwarded line has to carry `{{link}}`. |
| 5-friend gate | **Yes, modified** | Reciprocal result swap between one finisher and 1â€“3 **named** people. Counts pairs, never adds. A hand version of Brotherhood's attesting-peer gate. |
| Referral code / sender-id links | **Not today** | No field catches it [R]. Client-only `?via=` is the fix. |
| r/focustown "add me" | **Deliberately not** | 10/19 posts this week [M]. "Never 'share with friends', always one named person" is the rule that blocks it. |

**Hook taxonomy for the concepts below:** Concept 1 is an **identity hook** (your House, named back to the reader) plus a **comparison hook** ("see if we match"). Concept 2 is an identity hook in 1:1 form. Concept 3 is a **pattern interrupt** ("you have one job").

## Concepts

All three are drafted for **Kenneth to send by hand**. Nothing auto-sends or schedules. `<friend>`, `<person>`, `<House>` are filled by hand; no real names appear here.

### Concept 1: "Here's mine. What's yours?" (the forwarded result line). DM / iMessage / WhatsApp

- **Funnel stage:** top. The recipient has never heard of Alt. Ego.
- **Platform choice:** plain text in message threads, because that is the only channel the finisher and recipient both already have. TikTok/YT/X: no Alt. Ego account exists [N][M]. Reddit: the public channel is exactly where Focustown's gate turned into strangers [M].
- **Hook (first 7 words):** "I got House of the <House>."
- **Variants** (fields from `areas/alt-ego/astra-reveal-loop.md` Â§4a, which mirrors `ARCHETYPES`/`SHADOWS` in code [R]; `edtBand` stays off the line per that spec):
  - **A. Comparison (default; it is the gate):**
    > I got House of the <House>. <Archetype>, and my shadow is <Shadow>. Took me about <N> min. Do it and send me yours, I want to see if we match. {{link}}
  - **B. Shadow-first** (a line that only flatters reads as a horoscope):
    > Apparently my shadow is <Shadow>. Annoyingly accurate. Curious what yours is. {{link}}
  - **C. Motto-only** (one SMS segment):
    > House of the <House>: "<Motto>" What house are you? {{link}}
  - **Filled example** (Hero row of the taxonomy table; illustrative, not a real user):
    > I got House of the Rising Sun. Hero, and my shadow is The Striver. Took me about <N> min. Do it and send me yours, I want to see if we match. {{link}}
- **CTA:** "send me yours". It makes the swap the reason to finish.
- **Rules:** no screenshot required; no app jargon ("Astra", "Higher-Self", "edtBand"); no "my AI said"; `{{link}}` last so previews render under the text.
- **Gate before use:** confirm on your own phone that the prod reveal shows House, archetype and shadow verbatim. Not verified this run [A]. Cut any field the reveal doesn't show.
- **Production:** none. Text.

### Concept 2: "Who's the one person you'd want to compare with?" (the D2â€“D7 ask). DM

- **Funnel stage:** mid (identity). Sent to someone who finished.
- **Cadence rules:** "D" = days since **that friend** finished. One ask per person, max two touches in D2â€“D7, stop after one non-reply. Never on the same day as the kit's Thu 10-08 feedback message; fold into it (D3).

| Day | Variant | Message (â‰¤50 words, plain text, no emoji) |
|---|---|---|
| **D2** | The swap | "You got House of the <House>. I'm curious who you'd match with. Is there one or two people you'd actually want to compare results with? Send them this, and when they finish, swap results. Here's a line you can paste:" + 1A |
| **D3** | Folded into the feedback message | Rewrite kit Q4 to: "Who's the one person you'd most want to see take this, and what would you say to them?" If they name someone, same day: "Send it to <person>. Here's a line:" + 1A |
| **D4** | Different-house ask | "Quick one. Who do you know who'd land in a completely different house than you? That's who I want in next. One person is plenty." + 1C |
| **D5** | Specific-role ask | "If you had to pick one person who'd take it seriously and tell me what's off, who is it? Send them this, and tell me who so I can look out for their feedback." + 1A |
| **D6** | Last ask (only if D2â€“D5 got no forward) | "Last ask, then I'll stop. One person, not a group. Who's it going to be?" + 1B |
| **D7** | Close the loop | "Thanks for sending it to <person>. Did they get through it? You don't need to tell me what they got." (Forwarders only.) |

- **"Tell me who" (D5, D7) is the attribution mechanism this week**, because the app can't record it [R]. Kenneth logs the name in the tracker's `invited_by` column, never the second-wave person's result.
- **Production:** none. Text.

### Concept 3: "Week one. Bring one person." IG Story

- **Funnel stage:** bottom (action).
- **Platform choice and its ceiling:** IG is the only owned surface that exists, and @altdotego has **7 followers** [N]. Posted only there, this Story reaches â‰¤7 people. **Decision for Kenneth:** also post it from his personal IG, where the first-wave finishers actually follow him. Not on TikTok/YT/X: no accounts [N][M].
- **Hook (frame 1, 0â€“3s):** "If you finished it, you have one job." (pattern interrupt)
- **Shot list:**

  | # | Duration | On screen | Visual | Tag |
  |---|---|---|---|---|
  | 1 | 3s | "If you finished it, you have one job." | Kenneth to camera, phone selfie, natural light, says it aloud. | founder-captured |
  | 2 | 4s | "Send it to ONE person who'd land in a different house. Then swap results." | Near-black field, serif type, text visible at 0s. | generatable (Canva text card) |
  | 3 | 3s | "Not a group chat. One person." + link sticker | Kenneth, 2â€“3s: "One person. Not the group chat." Sticker bottom-center. | founder-captured |

- **When:** Wed 10-07 or Thu 10-08, 10:00â€“12:00 ET. Reply to every story reply within the hour.
- **Production (free):** frame 2 in Canva free on the dark/serif grid. No LTX step (static card under 4s). Frames 1 and 3 never synthesized. Assembled and posted by hand. Kenneth on camera stays stories-only per `ig-format-spec.md`.

## Measure: did the loop fire? (invited-by vs organic)

### Can the app attribute it today? **No** for invited-by. **Partial** for channel.

Evidence [R]: app repo `C:\Users\lionelke\Downloads\Alt.-Ego-`, branch `beta/friends-2026-10-05` @ `da8d56f` (read 2026-10-05, not re-read today).

- **No invite or referral column:** `server/migrations/neon/0001_init.sql` and `0002_events.sql` have no `invited_by`, `ref`, `referral`, `utm` or code column. The `EVENT_NAMES` allowlist in `server/routes/events.js` (~L44â€“61) has no invite or share event.
- **The query string is never stored:** the client sends `path: location.pathname` (`alt-ego-app.html:4303`); the server cuts referrer to origin (`server/routes/events.js:165â€“173`, `referrerOrigin`). Landing's only signal is `ref: 'referred' | 'direct'` (`index.html:1032`).
- **The in-app invite is a false string:** `inviteToCircle()` (`alt-ego-app.html:18063â€“18073`) writes local state only and toasts "Invite sent to <handle>". Nothing is sent. **Route to ANVIL/PRISM:** change the toast to "Saved. Send them the link yourself."
- **No reveal-share button.** The only clipboard copy is `copyCredentialUrl`. Concept 1 is the only share artifact in week 1.
- **Partial:** `events.referrer` keeps origin; social taps usually carry a social origin, iMessage/SMS/WhatsApp taps usually none. That splits "post" from "DM or typed", not one friend from another. Per-app referrer behavior is general platform behavior, **not tested on this deploy** [A].

### Week-1 measurement plan (no code; Class C)

1. **Add `wave (1/2)` and `invited_by` to `areas/alt-ego/beta-launch/tracker.md`.** Checked today: neither column exists yet [N, local file]. Wave 1 = anyone Kenneth messaged himself; wave 2 = anyone else who shows up. `invited_by` comes from D5/D7 replies, rewritten Q4, or asking "who sent you this?". Names stay in the tracker, never the wiki.
2. **Daily decomposition:** `npm run metrics:beta -- --exclude <your-email>` â†’ signups and finishers. **Wave-2 = DB signups âˆ’ tracker wave-1 "signed up = Y". Invited-by = wave-2 rows with `invited_by`. Organic = remainder** (includes the 10-05 LinkedIn post and IG Stories).
3. **Channel split from first-touch referrer**, read-only as `altego_metrics` (has `select` on `events`). Written to the 0002 schema, **not executed**:

   ```sql
   with first_touch as (
     select distinct on (anon_id) anon_id, referrer
     from public.events
     order by anon_id, created_at
   ), accounts as (
     select distinct anon_id, user_id from public.events where user_id is not null
   )
   select coalesce(f.referrer, '(none: DM, text, or typed)') as first_referrer,
          count(distinct a.user_id) as accounts
   from accounts a join first_touch f using (anon_id)
   group by 1 order by 2 desc;
   ```

   Caveats: `anon_id` is per device; subtract Kenneth's own user_id.
4. **The fire test** (targets [A], built on the kit's assumed 17 finishers):

   | Signal | Fired | Didn't fire |
   |---|---|---|
   | Wave-2 finishers Ã· wave-1 finishers by Sun 10-11 | â‰¥ 0.3 (â‰ˆ5 on 17) | < 0.15 |
   | Attested pairs (both finished, swap happened) | â‰¥ 3 | 0 |
   | Share of wave-2 with known `invited_by` | â‰¥ 60% | < 30% (ledger isn't capturing; fix before reading the loop) |
   | **Anti-Focustown check:** wave-2 people nobody in wave 1 can name | â‰¤ 1 | â‰¥ 3 (the link is circulating as an "add me", not a named ask) |

### The real fix (route, don't build here)

The server already accepts arbitrary flat string props on every event except `fit_check_submit` (`cleanProps`, `server/routes/events.js`: â‰¤12 keys, â‰¤200 chars) [R]. So attribution is **client-only, no migration**: read `?via=<opaque code>` on `landing_view`/`app_view`, persist in localStorage, attach `props.via` to `signin_complete` and `intake_complete`, give each finisher `{{link}}?via=<code>`. The code is opaque (never a name, handle or email) to keep `events` inside 0002's privacy invariant; privacy.html likely needs one line (Ultron confirms). ANVIL/stark work behind Ultron's gate; lands mid-week at best. **Week 1 does not depend on it.**

## Connect to Alt. Ego

- **GTM stage:** private beta, second wave (friends beta opened 2026-10-05).
- **Funnel stages:** top = Concept 1; mid = Concept 2; bottom = Concept 3 + the measurement plan.
- **Loop fed:** acquisition via a **referral loop of named pairs** (finisher â†’ one named person â†’ swap â†’ that person names one more). Secondary: engagement, since the swap brings the finisher back to their result.
- **Metrics it should move:** **attested pairs** (target â‰¥ 3 by 10-11) and **wave-2 Ã· wave-1 finishers** (target â‰¥ 0.3). Neither is measured yet; both are targets on assumed volumes [A].
- **Spec map:** reciprocal swap = hand version of Brotherhood's attesting-peer gate. Per-sender attribution is **in spec, not built** ("track via per-card UTM/ref code", `astra-reveal-loop.md`). One-tap reveal share is **in spec, not built**.
- **What Midas can draft without coming back:** the Concept 3 Story (shot list complete), and IG-only follow-ups. Nothing for TikTok, YT, X or Reddit this week: no accounts exist, and creating them is the open 09-20 creator decision, not a Midas call.

## Where I'm uncertain

- **Test length conflicts:** commit `da8d56f` says 10 min, friends-kit variant B says ~25, `0002_events.sql` says 20. Templates use `<N>`; Kenneth fills his own timed run.
- **Reveal fields unverified on prod.** Concept 1 depends on it.
- **`{{link}}` unknown:** the alt-ego.org â†’ Render cutover (`os/altego/beta-launch/2026-10-04-domain-decision.md`) was not verified.
- **Repo evidence is from 10-05 at `da8d56f`**; a commit since then could have added a share button or fixed the toast. Re-check before routing the toast fix.
- **Reddit classification is mine**, from titles and 140-char snippets, on a 2-day-lagged mirror. Another reader might bucket 1â€“2 posts differently; the 10/19 headline would move to 9â€“11, not below half.
- **One week of store velocity (~47/day vs ~58/day) is not a trend.**
- **All ratio targets assume the kit's 40 invited / 17 finishers**, which are themselves assumptions.

