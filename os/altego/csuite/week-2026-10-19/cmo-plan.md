# CMO plan: GTM week Mon 2026-10-19 to Sun 10-25

ferrari (CMO), for PRISM, 2026-10-17. Text only. Nothing written, posted or sent, and nothing rendered. The only network reads were two small curl+grep reads of live www.alt-ego.org/app and the landing page, to check the copy. Saved by PRISM.

## TL;DR

Instagram can't deliver 20 reveals this week. @altdotego starts from 7 followers and 0 posts, and there's no link-tap rate of our own yet.

The 20 come from Kenneth's warm network: 1:1 texts, group chats, referral asks to people who already finished, and his personal IG with his face on camera. The @altdotego 10-day test runs alongside as the reach and measurement lane.

On close rate: the birth step is already off the path on live, which projects to about 55%. The biggest remaining leak is expectation. The app promises "About 10 minutes"; the last measured run took about 25.

## Verified live today (10-17)

- **GTM P1 and P2 are shipped.** On live /app, birth data is opt-in after the reveal. "Both are required" has 0 hits and "Unlock your full" has 4. The friend path runs prompts → dilemmas → reveal + Origin Card, and "Share your Origin Card" is live.
- **"About 10 minutes" is still live** in three places: `#entry .entry-meta` (alt-ego-app.html ~L4725), the landing hero ("Free. Sign in with Google. About 10 minutes.") and the landing closer ("...get your read in about 10 minutes. Free.").
- **"47 active members" is still in /app** (2 hits). Receipts posts and any Brotherhood claim stay out.
- **Possible phase-indicator bug.** The assessment screen reads "Question 1 of 8", and its phase indicator hard-codes "Mapped" and "Aligned" as `done`. Friend-path users never see those steps, so this needs a check on a phone.
- **No per-channel source names without a code change.** The `?via=` allowlist is `kenneth|altdotego|test` only, in the shape `<source>-ep<N>`. Group chats, Discord and Reddit need the workaround below.

## 1. Funnel math (20 new reveals)

Baseline: 7 days to 10-07, from `os/altego/dashboard/latest.json`. Counts are distinct anonymous visitors and include Kenneth's own and test sessions.

| Step | Count |
|---|---|
| Landing | 42 |
| CTA click | 22 |
| App view | 21 |
| Gate view | 20 |
| Intake start | 15 |
| Birth abandon | 6 |
| Prompt 1 view | 11 |
| Prompt 8 submit | 5 |
| Reveal view | 5 |
| Intake complete | 6 |

| Step | Rate | Label |
|---|---|---|
| Close rate (complete / start) | 40% today (6/15). **~55% projected post-P2** (6/11 past birth) | SOURCED. The projection assumes the post-birth leak holds; n=11, tests included |
| Start / landing | 35.7% (CTA 52%, app→gate 95%, gate→start 75%) | SOURCED, warm traffic. Cold reel-traffic rate UNSOURCED, probably lower |
| Landings needed | ~112 at a 50% close (40 starts). ~140 at 40%, ~102 at 55% | Derived |
| IG reach → link taps | Illustrative: 112 landings needs 56k / 22k / 11k reach at 2 / 5 / 10 taps per 1k | **UNSOURCED**, 0 posts |
| Text/DM → start | Planning number 40% | **UNSOURCED**. The tracker never logged invites |

**The plan builds to ~40-50 starts**, so 20-25 reveals at a 50% close. Every per-channel rate is UNSOURCED.

| Channel | Volume | Expected starts |
|---|---|---|
| 1:1 texts | 45 sent at 40% | ~18 |
| Group chats | 4-6 drops at ~3 each | 12-18 |
| Referral ask to completers | ~10 × 0.5 | ~5 |
| Personal IG (Story + 4 founder reels) | | ~5 |
| @altdotego | 7 followers | 0-3 |
| Discord / Reddit | | 0-5 |

Texts plus group chats carry about 75% of the goal. **Main miss risk:** if texts convert at 20% instead of 40%, the week lands near 15 reveals. Tuesday's per-tag read will show it.

## 2. Day-by-day calendar

**Ground rules**

- Kenneth posts and sends everything by hand. All copy is draft.
- @altdotego follows the stress-test schedule:
  - 12:00 ET, one post a day.
  - Bio link swapped to that day's tag.
  - One /posted line per post.
  - For the 10 days: no Story link stickers, boosts, pins or other posts. Story reshares without a sticker are fine.
- The calendar assumes ep1 goes out Mon 10-19. If ep1 and ep2 go out Sat/Sun, shift every @altdotego slot up two. Tags follow posting order, not dates.
- Mon-Thu are the heavy marketing days, because Auctus calls are Fri+Sat. Fri and Sat are post-and-reply only.
- Share only www.alt-ego.org, never onrender.

**Channel tags (no code change): reserved N ≥ 100 on the `kenneth` source**

| Tag | Channel |
|---|---|
| kenneth-ep101 | Personal Story sticker |
| kenneth-ep110 | 1:1 texts |
| kenneth-ep120 | Group chats |
| kenneth-ep130 | Referral ask |
| kenneth-ep140 | Discord |
| kenneth-ep150 | Reddit |

- Founder reels keep `kenneth-ep<script#>` (1-23), so the two ranges can't collide.
- Do NOT `/posted` these channel tags or put them in views.json, or gt-adapt will score them as posts.
- First touch wins: someone who saw a reel and then got a text is credited to the reel.

### Mon 10-19

- **@altdotego ep1:** `2026-10-08b-which-one/which-one_1080x1920.mp4`.
  - Bio link `?via=altdotego-ep1`, caption `captions/d01-which-one.md`.
  - Then: `/posted altego --draft os/altego/marketing/2026-10-16-reel-stress-test/captions/d01-which-one.md --platform instagram --via altdotego-ep1`.
- **Before posting:** run `via-e2e.mjs ... test-ep999` and refresh the snapshot. That gives the post-P2 baseline close rate, which nobody has measured yet.
- **Personal Story:** screenshot of his own Origin Card, link sticker to `www.alt-ego.org/?via=kenneth-ep101`. Text: "built a test. it called me out. what's yours?"
- **Founder script 01, "I took my own test":**
  - Film it (all founder-captured: selfie at a window, 3 takes, 3s screen recording of his real card).
  - Post on personal IG at a fixed evening time, bio `?via=kenneth-ep1`.
  - Caption: "Built it. Took it. The Shadow part stung. What did yours say?"
- **Texts batch 1:** 15 one-to-one (copy A). Log the invite count in tracker.md.

### Tue 10-20

- **@altdotego ep2:** `2026-10-14-angle-b-magician/angle-b-magician_1080x1920.mp4`, `?via=altdotego-ep2`, /posted with d02.
- **Texts batch 2:** 15 (copy A).
- **Group chats:** the 2 he's most active in (class, team), copy B.
- **Film script 15:** "They both took my test. Now they have to guess each other's worst trait." Needs two on-camera yeses from friends who completed. Post it Wed.

### Wed 10-21

- **@altdotego ep3:** `2026-10-14-angle-c-caregiver/...`, `?via=altdotego-ep3`, /posted with d03.
- **Founder ep15 on personal IG:** bio `?via=kenneth-ep15`. Caption: "they had to guess each other's worst trait. [what actually happened]." Only true lines.
- **Referral ask:** to everyone who has completed (copy C).
- **Group chats:** 2 more (copy B).

### Thu 10-22

- **@altdotego ep4:** `2026-10-14-angle-a-sage/...`, `?via=altdotego-ep4`, /posted with d04.
- **Founder script 07:** "My site said this takes 10 minutes. I timed it. [N]."
  - Gate: Kenneth's own timing is done AND the app/landing copy already shows the real number.
  - If the gate fails, post script 06 instead: "6 out of 15 people quit my app at the same question", payoff "so I moved it after your result".
  - Tag kenneth-ep7 or kenneth-ep6.
- **Recovery texts to known abandoners (copy D).** PRISM pulls the list of signed-in users with onboarding_complete=false.
- **Discord:** only servers he's already in, only in a self-promo/projects channel, rules read first (copy E).

### Fri 10-23 (Auctus call day)

- **@altdotego ep5:** `2026-10-08-jester-quiet-car/...`, `?via=altdotego-ep5`, /posted with d05.
- 10 minutes: answer every text, comment and Story reply.
- Check the Reddit gate.

### Sat 10-24 (Auctus call day)

- **@altdotego ep6:** `2026-10-07-gym-split/out/altego-gym-split_1080x1920.mp4`, `?via=altdotego-ep6`, /posted with d06. Known flaw: the "which one are you?" line is ~8px at feed scale. It posts as-is, since there are no renders on this box.
- **Personal Story:** reshare friends' tagged cards (their tag = consent), no sticker.
- **Reddit (copy F)** only if both gates pass:
  - share rate ≥ 25% (Golden GTM Ring 3), AND
  - an account with real post history.

  Expect skip. That's fine.

### Sun 10-25

- **@altdotego ep7:** `2026-10-08b-sage-research/...`, `?via=altdotego-ep7`, /posted with d07.
- **Founder script 22 (weekly):** "[N] people started my personality test this week. Here's what I shipped and what broke."
  - N from the same-day snapshot, or use the no-number fallback hook. Tag kenneth-ep22.
  - If 20+ completes really landed, use script 04 instead ("[N] people have taken my test. Here's what they got."). Its gate is 20+ completes.
- **PRISM:** `via-readout.mjs --days 7 --json` plus the week-close scoreboard.

### Ask copy (Kenneth's voice)

Fill the brackets from his real result. [N] = his measured minutes. Until he's timed it, use "about 25 min" and never "10".

**A. 1:1 text**
> yo I finally got my app to a point where you can actually use it. it's a personality test, gives you your type and your shadow, the trait you don't want to hear. mine said [TYPE], shadow [SHADOW], which is annoyingly accurate. takes about [N] min. take it and tell me if yours is wrong www.alt-ego.org/?via=kenneth-ep110

**B. Group chat**
> need like 10 people from this chat for 20 min. I built a personality test called Alt. Ego, you get your type and your shadow. free, google sign in, about [N] min. mine says [TYPE] / [SHADOW]. drop yours in here when you get it, I want to see who's what www.alt-ego.org/?via=kenneth-ep120

**C. Referral ask (to completers)**
> appreciate you doing the test. one more ask: who are the 2 people you'd most want to compare yours with? send them this or just give me their names and I'll text them myself www.alt-ego.org/?via=kenneth-ep130

**D. Abandoner recovery**
> you started my test the other day and dipped, that's on me, the site said 10 min and it's longer than that. you're close to your result. if you've got [N] min tonight, finish it and tell me what made you stop www.alt-ego.org

No new tag here, since first touch already credits them. Add "it saves where you left off" only if a phone test confirms mid-intake resume works. That's unverified.

**E. Discord**
> built a free personality test, you get your type, your shadow and a card at the end. about [N] min. I'm after honest 'this is wrong about me' feedback more than anything www.alt-ego.org/?via=kenneth-ep140

**F. Reddit self-post (gated)**
> **Title:** I built a free archetype test. This is my card, roast it.
> **Body:** College freshman, built this over the last year. 8 questions and a set of either/or choices, then it gives you a type and a shadow. Mine's in the image. If yours comes out wrong, tell me which part, that's the data I actually want.

Link per the sub's rules, `?via=kenneth-ep150`.

## 3. Close-rate levers, ranked by expected lift

No lift number is sourced. The ranking comes from where the measured leak sits and how many starters each fix touches.

### 1. Make the time promise true and show the route

- **Change:** "About 10 minutes" becomes Kenneth's measured post-P2 median ("About [N] minutes. Free."), in `#entry .entry-meta` (~L4725) and in the index.html hero note and closer.
- **Change:** `#assessment .q-counter` becomes "Question 1 of 8, then quick either/or choices, then your card".
- **Fix:** the phase indicator, if it shows "Mapped · Aligned" as done.
- **Why it's #1:**
  - The leak sits after birth: 11 at p1, down to 5 at p8.
  - It touches every starter and carries no engineering risk.
  - It's the Golden GTM P4 rule ("measure it; don't claim it").
  - It unblocks founder script 07.

### 2. Recover abandoners, in product and by hand

- **Product:** on `#entry`, a signed-in user with a partial intake sees "Pick up where you left off (question 5 of 8)". Mid-intake restore is unverified, so phone-test it first. If it doesn't work, it's a product fix in the entry/goToIntake path, gated through ANVIL.
- **By hand:** copy D to each named abandoner. The traffic is warm and Kenneth knows these people, so each recovery is +1 reveal. Example: 40 starts with 20 drops, recover a quarter = +5 reveals, +12.5 pts. The recovery rate is UNSOURCED.

### 3. Show the payoff before the work

- **Change:** a static Origin Card preview on `#entry` and on the first assessment screen, with "At the end: your type, your Shadow, and a card you can post". This is the Instafest mechanism #2: value visible before boredom sets in.
- **Optional:** a one-line partial read at the q8 → dilemma handoff ("Leaning Sovereign or Sage. The next choices decide it."). It touches scoring display, so it goes through an ANVIL gate. Smallest certainty of the three.

### Not this week

- **Don't cut dilemmas.** There was no measured loss there (5 → 5), and the dilemma fix moved top-1 from 45.9% to 51.1%. A wrong card doesn't get shared.
- **Noted, outside close rate:** the Google gate loses 25% before the start (20 → 15). That hits starts, not the close-rate metric.

## 4. Scoreboard: 5 numbers, read daily

| # | Number | Target / pace | Source |
|---|---|---|---|
| 1 | New reveals this week | 20, pace 3/day | `intake_complete` d1/d7 from `/api/events/funnel` via `ALTEGO_ADMIN_TOKEN=... node os/altego/dashboard/snapshot.mjs`. Subtract Kenneth's and test sessions; cross-check via-readout's `intake_complete_signed_in`. |
| 2 | Close rate, d7 | ≥ 50% | intake_complete / intake_start, same source. Monday's first read is the real post-P2 baseline (latest.json is stale, 10-07). |
| 3 | Intake starts, d1 | ~6/day | Same. If under 4 by Tue night, double Wed's group-chat drops. |
| 4 | Starts and completes per tag | which channel is carrying | `node os/altego/attribution/via-readout.mjs --days 7`, across kenneth-ep1xx (channels), kenneth-ep<script> (founder) and altdotego-ep1..7 |
| 5 | @altdotego 72h per post | reach + external link taps per 1k reach | IG insights by hand, entered in the stress-test table / scores.json `observed_72h`. Register each post once via /posted. Founder-reel views go in attribution/views.json as kenneth-epN. |

**Watch, not scored:**

- birth_abandon (should now be ~0)
- p1_view → p8_submit
- share_card_shared / completes (decides the Reddit gate)
- the invited count in tracker.md (turns the text rate from UNSOURCED into data)

## Where it's uncertain

- The ~55% projection rests on n=11 pre-P2, tests mixed in. Monday's snapshot replaces it.
- Every per-channel rate is UNSOURCED, and the tracker has 0 rows. Log invites daily.
- Mid-intake resume is unverified. Copy D and lever 2 depend on it.
- The ~25 min figure was measured pre-P2 on the birth-first flow. Kenneth's own timing replaces it. No minutes number goes on camera before then.
- Not checked: whether IG shows per-reel link taps on @altdotego, and the size of Kenneth's personal following.
- The calendar shifts by two if ep1/ep2 post this weekend.
