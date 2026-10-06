---
agent: ferrari
query: Draft three Alt. Ego concepts (top/mid/bottom) for the friends-beta second-wave invite loop, translating the Focustown friend gate; cover the D2-D7 ask, the forwardable plain-text result line, and how to measure invited-by vs organic (maybach 2026-10-04 #1)
date: 2026-10-05
mode: create
platforms: [direct_message, instagram]
subject: Alt. Ego friends beta (opened Mon 2026-10-05), second-wave invite loop, all drafted for Kenneth to hand-send
top_finding: "The app cannot tell you who invited whom today. Event paths are stored as location.pathname with the query stripped, the referrer is cut down to its origin, and there is no invite or referral column anywhere in the schema. The one in-app invite box shows 'Invite sent to <handle>' while sending nothing. Week-1 attribution therefore has to be done by hand, through a reciprocal 'send me yours, I'll send you mine' ask. The cheapest real fix is client-only: the server already stores arbitrary flat event props, so a ?via= code needs no migration."
---

# Friends beta, second wave: the Focustown friend gate, translated for a web app

## TL;DR

Keep Focustown's friend gate, drop its store-search leg, and fix its flaw. Focustown's gate counts adds, so strangers fill it. Alt. Ego's week-1 gate has to be reciprocal: a finisher names 1–3 specific people, and the gate only "opens" when both of them have finished and swapped results. That gives you an attested pair, not a friend-add. The app cannot attribute any of this today (evidence below), so week 1 runs on a hand ledger. A client-only `?via=` change would close the gap without a migration.

## Reference list (refreshed this run)

This run is create mode, so the refresh was kept short: 2 searches, and no first-hand rating pulls (those were last pulled 2026-09-29).

- **Still on:**
  - Focustown is unchanged from the 09-29 decode. Today's search returned only store and aggregator listings, with no new press.
  - Wayk, Erly, Yope, Tomo and Archetype (negative control) carry forward at their 09-29 figures. They were not re-pulled this run, so no movement is claimed.
  - Shapes stays on **WATCH-for-drop**. The drop call is due at the next first-hand pull, not this one.
- **Added:** none.
  - A vendor research page (lazyweb.com, secondary) claims 19–25% of ~800 tracked apps show an invite or referral screen, and that "a strong referral loop drives roughly 20-40% of signups."
  - That is vendor-aggregated and **not used as a target here**. It is noted only to say that having an invite surface is now table stakes and that placement and incentive design are what separate apps.
- **Dropped:** none.

## How Focustown's loop maps onto Alt. Ego

| Focustown leg (09-29 decode) | Transfers? | Alt. Ego translation |
|---|---|---|
| Creator farm → content | Not this week | Separate open question (the 09-20 creator call). Not in scope for week 1. |
| App Store search | **No** | Alt. Ego is web. The equivalent is the link itself, so the forwarded line has to carry `{{link}}`. |
| 5-friend gate on the Focus Plane | **Yes, modified** | A reciprocal result-swap between one finisher and 1–3 named people. It counts **pairs where both finished**, never adds. This is a hand version of Brotherhood's attesting-peer gate. |
| Referral code + `senderUid` invite links | **Not today** | No field exists to catch it. See the Measure section. A client-only `?via=` is the fix. |
| r/focustown "add me" threads | **Deliberately not** | That is the failure mode: strangers clearing a gate. "Never 'share with friends'" is the rule that stops it from happening. |

## Concepts

All three were drafted for **Kenneth to send by hand**. Nothing auto-sends or schedules. The `<friend>`, `<person>` and `<House>` placeholders are filled in by hand, and no real names appear here.

Two of the concepts are **text by nature, not video.** The deliverables are a DM and a forwarded line. Each one's job is to be read inside a messaging thread, where motion adds nothing and an image means an extra tap. Only Concept 3 is motion.

### Concept 1: "Here's mine. What's yours?" (the forwarded result line), direct message / iMessage / WhatsApp

- **Funnel stage:** top (curiosity). The recipient has never heard of Alt. Ego.
- **Format:** **plain text**, justified above. It is faceless and needs no image canvas. It must survive SMS, iMessage, WhatsApp and IG DM unchanged.
- **Hook (first 7 words):** "I got House of the <House>."
- **Body.** The finisher picks one variant and sends it in their own words. The fields come from the engine's real taxonomy (`areas/alt-ego/astra-reveal-loop.md` §4a, which mirrors `ARCHETYPES`/`SHADOWS` in code). `edtBand` stays off the line, per that spec.
  - **A. Comparison** (default; it is the gate):
    > I got House of the <House>. <Archetype>, and my shadow is <Shadow>. Took me about <N> min. Do it and send me yours, I want to see if we match. {{link}}
  - **B. Shadow-first** (credibility: a line that only flatters reads as a horoscope):
    > Apparently my shadow is <Shadow>. Annoyingly accurate. Curious what yours is. {{link}}
  - **C. Motto-only** (shortest, fits one SMS segment):
    > House of the <House>: "<Motto>" What house are you? {{link}}
  - **Filled example**, using the Hero row from the taxonomy table. It is illustrative, not a real user's result:
    > I got House of the Rising Sun. Hero, and my shadow is The Striver. Took me about <N> min. Do it and send me yours, I want to see if we match. {{link}}
- **Caption / CTA:** "send me yours" is the CTA. It makes the swap the reason to finish, and the swap is the gate.
- **Rules for the line:**
  - No screenshot is required.
  - No app jargon (no "Astra", "Higher-Self", "edtBand").
  - No companion framing (no "my AI said").
  - `{{link}}` sits last so link previews render under the text.
  - **Before sending this template to anyone, confirm on your own phone that the prod reveal screen shows House, archetype and shadow verbatim.** I did not verify which fields the live reveal renders. If one is missing, cut it from the template. A forward that names something the recipient won't see breaks trust on first contact.
- **Production path:** none. It is text. No start frame and no animate step are needed.

### Concept 2: "Who's the one person you'd want to compare with?" (the D2–D7 ask to finishers), direct message

- **Funnel stage:** mid (identity). It is sent to someone who already finished and has a House to identify with.
- **Format:** **plain-text DM**, justified above. It is a 1:1 ask from Kenneth, and a video would make it a broadcast.
- **Hook:** names their House back to them, then asks for **specific people**, never "share with friends."
- **Cadence rules:**
  - "D" counts days since **that friend** finished, not days since launch.
  - **One ask per person, at most two touches in D2–D7.** Stop after one non-reply.
  - Never send on the same day as the kit's Thu 10-08 feedback message. Fold into it instead (D3 below).
  - Each message asks them to forward Concept 1, so paste the template right under it.

| Day | Variant | Message (≤50 words, plain text, no emoji) |
|---|---|---|
| **D2** | The swap (default first ask) | "You got House of the <House>. I'm curious who you'd match with. Is there one or two people you'd actually want to compare results with? Send them this, and when they finish, swap results. Here's a line you can paste:" + Concept 1A |
| **D3** | Folded into the kit's feedback message | Keep the kit's 5 questions and **rewrite Q4** to: "Who's the one person you'd most want to see take this, and what would you say to them?" If they name someone, reply the same day: "Send it to <person>. Here's a line:" + Concept 1A |
| **D4** | The different-house ask | "Quick one. Who do you know who'd land in a completely different house than you? That's who I want in next. One person is plenty." + Concept 1C |
| **D5** | The specific-role ask | "If you had to pick one person who'd take it seriously and tell me what's off, who is it? Send them this, and tell me who so I can look out for their feedback." + Concept 1A |
| **D6** | The last single ask (only if D2–D5 got no forward) | "Last ask, then I'll stop. One person, not a group. Who's it going to be?" + Concept 1B |
| **D7** | Close the loop (no new ask) | "Thanks for sending it to <person>. Did they get through it? You don't need to tell me what they got." (Only for people who forwarded. Everyone else gets nothing.) |

- **Why "tell me who" is in D5 and D7:** it is the attribution mechanism this week, because the app can't record it (see Measure). Kenneth logs the name into the tracker's `invited_by` column. **He records only that a forward happened, never the second-wave person's result.** That belongs to them.
- **Production path:** none. It is text.

### Concept 3: "Week one. Bring one person." Instagram Story (@altdotego)

- **Funnel stage:** bottom (action). It asks first-wave finishers who watch Stories to forward now, and catches anyone who saw the link second-hand.
- **Format:** **video**, a 3-frame Story of ~10s total. Motion carries the founder ask, and it is the only concept here that is a broadcast. Kenneth on camera stays **stories-only**, per `ig-format-spec.md` and the friends kit. The feed stays faceless.
- **Hook (frame 1, 0–3s):** "If you finished it, you have one job."
- **Shot list:**

  | # | Duration | On screen | Visual | Tag |
  |---|---|---|---|---|
  | 1 | 3s | "If you finished it, you have one job." | Kenneth to camera: phone selfie, natural light, says the line out loud. | founder-captured |
  | 2 | 4s | "Send it to ONE person who'd land in a different house. Then swap results." | Near-black field, serif type, text visible at 0s, no UI. | generatable (text card) |
  | 3 | 3s | "Not a group chat. One person." + link sticker | Kenneth, 2–3s: "One person. Not the group chat." Link sticker bottom-center, copy in the top third. | founder-captured |

- **Caption:** none (Story).
- **CTA:** forward to one named person. The link sticker is for second-hand viewers.
- **When:** post Wed 10-07 or Thu 10-08, 10:00–12:00 ET. That is after the first finishers exist and does not compete with Monday's launch stories. Reply to every story reply within the hour, per the kit.
- **Production path (free):**
  - Frame 2 is a **text card**, so build it in **Canva free**, template-matched to the dark/serif grid. That matches the kit's `canva` tag for text cards.
  - FLUX-schnell via Pollinations/Cloudflare fumbles legible text. If an AI frame is wanted anyway, use Ideogram (free tier) for text-in-image.
  - There is **no LTX animate step**: a static text card under 4s needs no motion synthesis.
  - Frames 1 and 3 are founder-captured and are never synthesized.
  - All of it is assembled and posted by hand.

## Measure: did the loop fire? (invited-by vs organic)

### Can the app attribute it today? **No** for invited-by. **Partial** for channel.

Evidence: app repo `C:\Users\lionelke\Downloads\Alt.-Ego-`, branch `beta/friends-2026-10-05` @ `da8d56f`.

- **No invite or referral field in the schema.**
  - `server/migrations/neon/0001_init.sql` (users, profiles, auth, courses) and `server/migrations/neon/0002_events.sql` have no `invited_by`, `ref`, `referral`, `utm` or code column.
  - The `EVENT_NAMES` allowlist in `server/routes/events.js` (lines ~44–61) has no invite or share event.
- **The query string is never stored.**
  - The client sends `path: location.pathname` (`alt-ego-app.html:4303`). `?ref=…` is dropped before it leaves the browser.
  - The server reduces referrer to **origin only**, by design (`server/routes/events.js:165–173`, `referrerOrigin`).
  - The landing page's only referral signal is `ref: 'referred' | 'direct'` (`index.html:1032`).
- **The in-app invite is a false string.**
  - `inviteToCircle()` (`alt-ego-app.html:18063–18073`) pushes the handle into **local state only** and toasts **"Invite sent to <handle>"**. No request is made and nothing is sent.
  - A finisher who uses it this week will believe they invited someone. **Route to ANVIL/PRISM:** at minimum, change the toast to say the truth ("Saved. Send them the link yourself.").
- **There is no reveal-share button.** Grep found no share function on the reveal path. The only copy-to-clipboard is `copyCredentialUrl` ("Cert URL copied"). So the Concept 1 text template is the **only** share artifact in week 1.
- **What does work (partial):**
  - `events.referrer` keeps the origin. Link taps from social posts typically arrive with a social origin.
  - Taps from iMessage, SMS and WhatsApp typically arrive with **no referrer**.
  - So referrer separates "came from a post" from "came from a DM or typed URL." It **cannot** separate one friend's forward from another's, or a forward from Kenneth's own first-wave DM.
  - The referrer behavior per app is general platform behavior, **not tested on this deploy.**

### Week-1 measurement plan (no code; Class C)

1. **Add two columns to `areas/alt-ego/beta-launch/tracker.md`:** `wave (1/2)` and `invited_by`.
   - Wave 1 is anyone Kenneth messaged himself.
   - Wave 2 is anyone who reaches him, or shows up in feedback, without having been on his list.
   - `invited_by` is filled from the D5/D7 "tell me who" replies, from the rewritten Q4, or from asking the wave-2 person "who sent you this?" when they first message.
   - Names stay in the tracker (Kenneth's own CRM), never in the wiki.
2. **Decompose the DB count every day.** Run `npm run metrics:beta -- --exclude <your-email>`, which gives total signups and finishers.
   - **Wave-2 signups = DB signups − tracker wave-1 "signed up = Y".**
   - **Invited-by = wave-2 rows with `invited_by` filled. Organic = the remainder.** Organic includes the 10-05 LinkedIn post and the IG stories.
3. **Channel split from first-touch referrer.** This is read-only, counts only, and runs as the `altego_metrics` role, which already has `select` on `events`. Kenneth runs it. The SQL is written to the 0002 schema and has **not been executed**:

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

   Caveats:
   - `anon_id` is per device, so a person who opens the link on one device and signs up on another shows their second device's first touch.
   - Kenneth's own user_id is in the result; subtract 1.
4. **The fire test.** These are targets, not data. They are built on the kit's own assumed 17 finishers.

   | Signal | Fired | Didn't fire |
   |---|---|---|
   | Wave-2 finishers ÷ wave-1 finishers by Sun 10-11 | ≥ 0.3 (≈5 on 17) | < 0.15 |
   | Attested pairs (both finished, swap happened) | ≥ 3 | 0 |
   | Share of wave-2 with a known `invited_by` | ≥ 60% | < 30% (the ledger isn't capturing; fix that before reading the loop) |

   Read pairs as the Brotherhood-relevant number. A forward that never produced a finisher is a Focustown-style add, not a gate cleared.

### The real fix (route, don't build here)

The server **already accepts** arbitrary flat string props on every event except `fit_check_submit`. That is `cleanProps` in `server/routes/events.js`: up to 12 keys, 200 chars each. So invited-by attribution is **client-only, with no migration**:

- Read `?via=<opaque code>` on `landing_view`/`app_view`.
- Persist it in localStorage.
- Attach `props.via` to `signin_complete` and `intake_complete`.
- Give each finisher a personal `{{link}}?via=<code>`.

Constraints:
- The code must be **opaque**: never a name, handle or email. That keeps `events` free of personal narrative under 0002's privacy invariant.
- privacy.html likely needs one line disclosing it. That is unverified, so Ultron confirms.
- This is ANVIL/stark work with Ultron's gate, and it would only land mid-week. **Week 1 does not depend on it.**

## Connect to Alt. Ego

- **Funnel stages served:**
  - Top: Concept 1, the forwarded line.
  - Mid: Concept 2, the identity-anchored ask.
  - Bottom: Concept 3, the Story CTA, plus the measurement plan.
- **Loop fed:** acquisition (wave 2) via a referral loop. Also engagement, since the swap gives the finisher a reason to come back to the result.
- **Metrics it should move:**
  - **Wave-2 finishers ÷ wave-1 finishers** (target ≥ 0.3 by 10-11).
  - **Attested pairs** (target ≥ 3).
  - **Neither is measured yet**, and both are targets on assumed volumes.
- **Spec map:**
  - The reciprocal swap is a hand version of Brotherhood's attesting-peer gate.
  - Per-sender invite attribution is **in spec, not built**. `astra-reveal-loop.md` says "track via per-card UTM/ref code", and nothing in the app catches it.
  - The one-tap reveal share is **in spec, not built**.

## Where I'm uncertain

- **Test length conflicts across sources.**
  - The latest app commit `da8d56f` says "test length 10 min".
  - Friends-kit variant B says "about 25 minutes".
  - The `0002_events.sql` header says a "20-minute intake".
  - The templates use `<N>`. Kenneth should fill in his own timed run, and fix variant B before sending it.
- **Reveal fields are unverified on prod.** I did not confirm that the live reveal shows House + archetype + shadow by name. Concept 1 depends on it.
- **The link is unknown.** The domain decision (`os/altego/beta-launch/2026-10-04-domain-decision.md`) points alt-ego.org at Render. I didn't verify that the cutover finished, so `{{link}}` stays a placeholder.
- **Referrer behavior per messaging app is not tested** on this deploy. The channel split in step 3 is directional.
- **All ratio targets assume the kit's 40 invited / 17 finishers,** and those are themselves assumptions.
