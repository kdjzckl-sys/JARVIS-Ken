# Instagram competitors: Alt. Ego (2026-11-08)

This is a staged board verdict. Nothing in it posts, sends or charges. Kenneth decides every move.

> **PRISM spot-check (11-08, after the run).**
> - Run `wf_0bd84502-b6b`: 11 Opus agents, 0 errors, about 25 min, 208 tool calls, 1.21M subagent tokens. Script: `os/altego/workflows/ig-competitors-altego.js`, PRISM's fork of OUTCRY's `os/career/workflows/ig-competitors.js`.
> - **Confirmed by PRISM:**
>   - Purpose's App Store listing (id6749098156) shows $19.99, $149.99, $12.99, $6.99, $119.99 and #84.
>   - Purpose has a **6th price point the agents missed: $69.99/yr ($5.83/mo billed annually).** That is more evidence that Purpose is price-testing.
>   - Co-Star's listing (id1264782561) shows $8.99, $11.99 and $2.99.
>   - `/via` counts only landing_cta_click, intake_start and intake_complete (`server/routes/events.js:619` at live `bc43909`), so the price events never reach the per-tag readout.
>   - The Instagram in-app note is at `alt-ego-app.html:4914`.
> - **Correction to "Kenneth's call #1" (age floor):** the fork is already closed. Kenneth set the age floor at 16 on 2026-10-18. The "18+" comes from a stale line in `.claude/agents/maybach.md` (the agent definition, which belongs to the kernel, not PRISM), and that line needs updating. The question that's still open is narrower: are group features (the BM-2 pod, Circle) 18+ only, or gated by ultron? That was already proposed on 11-02. BM-2's adults-only pod fits either answer.
> - **Not re-checked:** Purpose's 539 ratings, and every follower count, which are single logged-out reads through a summarizer.

---

## What the board could not resolve

1. **Whether being on Instagram gets anyone in this lane more installs.** Every scale argument on the board uses follower counts. Those are a stock built up over years, not a measure of current flow. The only flow-like numbers we could read point the wrong way:
   - @purpose.app has 14.1K followers and posts almost daily. Both reels read on 2026-11-08 got 4 likes and 0 comments.
   - The Purpose app has 539 US ratings and ranks #84 in Health & Fitness, even with a 2.3M-follower founder behind it.
   - Logged-out pages never show play counts. The Meta Ad Library and Social Blade both returned 403.
   - The skeptic asked how fast rating counts grow from 11-08 to 11-22, compared with posting and ad activity. Nobody was assigned that question, so it is still open.
2. **Whether Kenneth's personal account can drive acquisition.** His follower count is not in the evidence. At Purpose, the founder's audience does not carry over to the product: Mark Manson's "Comment X" asks send people a free guide by DM, not to purpose.app (directed brand read, 11-08). Only Alt. Ego's own tagged funnel can answer this.
3. **Whether the non-astrology identity lane is open, or just doesn't pay.** It is thin on Instagram. Dimensional has 13.2K followers and hasn't posted since 2026-04-22. 16Personalities has no official account. But nothing we read can tell "open" apart from "Instagram doesn't pay psych-test brands" or "reach here is bought with paid ads we can't see."
4. **Whether Purpose's onboarding gives users a named type.** It runs a personality assessment of about 10 minutes and about 40 steps, then reads back "tendencies, blind spots, and strengths" as a chat message (markmanson.net/subscribed, 11-08; ScreensDesign walkthrough, third-party). No page we read shows a type, an archetype or a shareable card, but nobody ran the onboarding. That narrows the shadow as a differentiator; it does not confirm it.
5. **Two forks that only Kenneth can close.**
   - **Age floor.** The live floor is 16 and the Maybach charter says 18+. Every group move depends on this. Purpose's own App Store listing is rated 18+ (11-08).
   - **Astrology.** The intake opens with birth details and the reveal promotes a birth chart. Meanwhile the research advice is to "avoid the astrology tone."
6. **Whether Instagram traffic can get past the reveal.** This is seat-reported and was not re-checked:
   - Live sign-in is Google only, because email is off (RESEND is unset).
   - The app tells people in Instagram's built-in browser to open the page in their regular browser.
   - (inference) A guest's answers probably don't carry over to Safari.
7. **Whether the summarizer reads are exact.** It reported four pinned posts on @markmanson, but Instagram only allows three. Every count is a rounded display figure read once.

## What the board settled

- **Instagram is readable logged out at profile level.** The 10-28 wall was not a hard gate. Profiles and single reel pages (likes, comments, captions) render. Play counts and the /reels/ tab do not.
- **A free basic reveal is the norm in this lane, and the money is in the deeper read.** Co-Star, The Pattern, Dimensional and 16Personalities all give the base reveal away. Co-Star and 16Personalities sell the deeper read as a one-time purchase ($8.99–$11.99; €29). That makes the 11-02 pricing doc's premise ("the read is a one-time moment; bill what recurs") half wrong.
- **Purpose's prices are confirmed first-party:** $19.99/mo, $149.99/yr, and a 7-day trial. The App Store also lists $6.99/wk, $12.99/mo and $119.99/yr, which (inference) looks like price testing. No funding round was found. The seller is listed as Why Not Now LLC and the site footer says Purpose Growth, Inc.
- **Purpose has no group or peer layer inside the app.** That holds across the App Store description, 25 release notes (Apr 23 to Nov 6, 2026), the site, and a third-party walkthrough. It does run a Discord with 1,323 members, created 2025-11-03. "Purpose is 1:1" is true of the app, not of the brand.
- **The Pattern's Linktree deep links are App Store redirects,** not web-rendered readings (918-byte stub, 11-08). The idea of borrowing The Pattern's web content link is dead.
- **Co-Star is active on Instagram** with weekly text carousels and no reels in its last 12 posts. It was only dormant on TikTok. Umax last posted on Instagram 2026-09-12, so it is near-dormant, not dead.

---

## Moves

How moves were judged:
- **SURVIVES:** the skeptic's challenges against the move's evidence were answered by the directed research.
- **UNPROVEN:** they were not. The move may run as a test only.
- **FLAGGED:** the move breaks a hard constraint, or needs Kenneth's decision.

### (1) Business model

**BM-1. SURVIVES: add a one-time deeper read next to Core on the price tap, which charges nothing.**
- **Move:**
  - Keep the reveal free and keep the Core $19.99 tap.
  - Add a third option: the friend compatibility report. It rides the existing `?c=` compare link and was scoped as a one-time add-on in the 11-02 tiers doc, but is not built.
  - Price it one-time, inside the lane's range. Kenneth sets the number.
  - Anchor on Co-Star's $8.99, not Dan Koe's $99. Koe's buyers are a creator-business audience.
- **Evidence:**
  - **Co-Star**, US App Store listing id1264782561, 11-08 (verified): Advanced Chart - Relationships $8.99, Advanced Chart - Self $8.99, Your Year Ahead $11.99. The only recurring item is Pro-Star at $2.99/mo.
  - **16Personalities** premium-profile page, 11-08 (third-party): €29 one-time. The page says the free test shows "around 5%" of the insights. The US-dollar price was not read.
  - **The Pattern**, listing id1071085727, 11-08 (verified): the base Pattern is free. Depth is in Go Deeper+, from $14.99/mo to $83.99/yr.
  - **Dimensional**, listing id1520060596, 11-08: Plus subscription plus credit packs. A third-party teardown says the paywall shows after about 10 AI Counselor messages.
  - **Purpose**, listing id6749098156: five live price points (verified).
  - **Dan Koe**, thedankoe.eden.so, 11-08 (verified): everything is one-time, $99–$299.
- **Skeptic check: answered.** The objection was that the one-time price anchor rested on one creator (Koe) and that no identity-reveal app had been priced. The business-model directed pass priced four. Still unverified: whether any of them paywalls during onboarding, before the reveal. That needs an install.
- **Falsifier:**
  - With at least 40 completed reveals, the one-time tap rate is no higher than the Core tap rate. Then subscription-first stands.
  - Zero compatibility taps from `?c=` arrivals means the compare link doesn't carry purchase intent.
  - Fewer than 40 reveals by day 14 means the test is limited by traffic and decides nothing.
- **14-day test:**
  - Agents add the option to the existing tap, with the same "not ready yet, want in?" note.
  - Kenneth approves the copy and price before deploy. Nothing is charged and nothing is built behind the button.
  - Read taps as X of Y completed reveals per `?via=` tag, excluding debug runs. Results stay internal.
- **Constraints:** clean.

**BM-2. SURVIVES (narrowed): the reason to pay for Core is the group. Collect interest as an opt-in for one hand-run 18+ pod, and never sell the group publicly until it exists.**
- **Move:**
  - Rewrite the Core tap to name the group ("a small matched group that holds you to the plan").
  - Replace "want in?" with an email opt-in for a pilot pod.
  - From opted-in finishers aged 18+, Kenneth hand-forms one pod of 5–8 people, matched by archetype and goal.
  - He runs it over email with weekly check-ins and one video call he hosts.
  - On day 14 he asks the price question. No code beyond the opt-in field.
- **Evidence:**
  - Purpose has no peer, group, friends or sharing feature in the app. Sources: App Store description and 25 release notes, v1.14.6 (Apr 23) to v2.6.0 (around Nov 6); purpose.app; /about. All read 11-08, verified. A ScreensDesign walkthrough agrees (third-party).
  - Purpose's community lives off the app: a Discord named "Purpose" with 1,323 members, created 2025-11-03 (Discord invite API, 11-08, verified).
  - People pay monthly for a group built around a person: skool.com/adonis charges $47/mo and has 665 members, rated 4.9 from 65 reviews (11-08, verified).
  - Finch also keeps community off the app, on Discord and a Facebook group (linktr.ee/finchcare, 11-08).
- **Skeptic check: answered narrowly.**
  - The skeptic's "Brotherhood is vacant" challenge is answered for the closest rival: the directed product pass found no peer accountability inside Purpose.
  - The broad version is withdrawn. Purpose does claim "community" through its Discord, and SelfHealers Circle runs therapist-led groups inside a members' app. SelfHealers is not used as evidence here (see dissent).
  - The business-model seat's objection that Core at $19.99 is "Purpose's price for less product" is upheld: Purpose has a live mentor, an assessment and Quests. This move responds by testing the group before selling it.
- **Falsifier:**
  - Fewer than 10% of at least 40 price-screen viewers leave an email; or
  - fewer than 4 pod members complete the week-2 check-in; or
  - fewer than 2 say yes to "keep this group at $19.99/mo when it launches."
  - Any of these means the group doesn't carry Core's price. Price Core on plan and mentor alone, and run the next test at Purpose's $12.99.
  - Fewer than 40 price-screen views makes the test void.
- **14-day test:** days 1–2, deploy the copy and opt-in. Days 3–14, run the pod. Day 14, ask the price question and record yes or no. Nothing is charged.
- **Constraints:**
  - The pod is 18+ only, because the age floor is 16. ultron signs off the contact channel before the first invite.
  - Email capture is inbound only: no Instagram DMs, no automation.
  - The group stays out of all public copy until it exists.
  - A pod recruited from Kenneth's own network is acceptable, but mark it as biased.
  - Confirm the opt-in field works inside Instagram's built-in browser (P-2).

**BM-U1. UNPROVEN: Kenneth's personal account as the acquisition engine, with a creator offer ladder behind it.**
- **The claim:** on Instagram, people out-scale apps by 1.2x to 163x (Robbins 13M, LePera 8.9M, Manson 2.3M, Koe 1.7M, versus Co-Star 1.9M and Finch 649K; 11-08). Purpose and SelfHealers both sell through a founder's bio.
- **Why it's unproven:** four seats challenged it, and the directed brand pass backed the challenge.
  - @purpose.app reels get 4 likes and 0 comments on 14.1K followers.
  - Manson's "Comment X" asks send people a free guide, not purpose.app.
  - No conversion data was read, and Kenneth's own audience size is not in evidence.
- **Disposition:** don't build Manson's ladder (lead magnets, then courses, then a cohort, then a community). Measure the founder funnel at Alt. Ego's scale through BR-U1 and P-1.

**FLAGGED (business model):**
- **Hamza-style Instagram group chat ("Join 2600+ members in a group chat with me") or an open Skool.** It would mix 16–17-year-olds with adult strangers, which makes it a security call for ultron. It is also a make-money-online offer, outside the self-development lane. Not a default.
- **SelfHealers Circle as proof the Circle tier works.** No price or member count was read, and it is therapist-led. Alt. Ego's mentor is explicitly not therapy. Dropped.
- **"Match Purpose's price" as an argument.** Purpose itself is testing prices from $6.99/wk to $19.99/mo. A list price is not willingness to pay.
- **"Purpose bills on the web."** This rests on a URL that returned 404. It is also moot: Stripe on the web was already chosen on 11-02 because of fees.

### (2) Brand and marketing

**BR-1. SURVIVES (narrowed): own the named shadow. Pairs with P-3.**
- **Move:**
  - Every bio, hook and caption leads with a named archetype's shadow.
  - Retire "Know · Build · Prove". "Prove" promises Brotherhood, which isn't wired yet.
  - Keep these phrases out of public copy, because others hold them or they aren't true for Alt. Ego today:
    - "AI mentor": Purpose's line, and Alt. Ego's mentor is scripted.
    - "blind spots": Purpose's wording for its results.
    - "Becoming": Wishew.
    - "new version of yourself": LePera.
  - Change the @altdotego bio to the BRAND-FROM-GROUND line: "Who you are, and the version of you that gets in the way. 12 archetypes. Free read below."
  - Change the name field to a search phrase such as "Alt. Ego | Archetype Test". Kenneth edits both by hand.
- **Evidence:**
  - Bios read 11-08 (verified). None of them names a shadow:
    - LePera: "create a new version of yourself"
    - Wishew: "The first social network of Becoming"
    - The Pattern: "reveals the deeper patterns shaping you"
    - Dimensional: "Understand your personality, relationships, and purpose"
    - Co-Star: "Blame the stars."
    - Purpose: "your AI mentor / Clarity → Growth → Real Change"
  - Purpose reads back "tendencies, blind spots, and strengths," with no named type on any page read (markmanson.net/subscribed, purpose.app, App Store; 11-08).
  - @16personalities is a fan account (30.7K, last post 2020-07-08), so test-search terms have no official brand owner on Instagram.
  - The shadow hook family scored 3.01x (n=16) and 7.88x (n=14) in the earlier labs. Those were TikTok and YouTube; it is untested on Instagram.
- **Skeptic check:** no seat challenged the bio-language evidence. The directed product pass narrowed it: "blind spots" is taken, but a named type plus a named shadow is not, as far as anything we read shows.
- **Falsifier:** in matched pairs (same archetype, same format), shadow-first hooks fail to beat archetype-first or strength-first hooks in both pairs. Measure intake starts per 1,000 views by `?via=` tag, plus shares and comments per 1,000 reach. If the shadow loses, go back to outcome language.
- **14-day test:**
  - Half of Kenneth's founder reels (BR-U1) open on a named shadow, half on the archetype.
  - On @altdotego, Warrior and Lover each get one shadow-first Shadow Roll and one strength-first line, at least 3 days apart.
  - Each reel gets its own tag through a Story link sticker posted by hand.
  - Read at +72h and on day 14.
- **Constraints:** Kenneth films and posts; agents draft scripts only. Never "identity intelligence" (Reg. 4551031). No numbers in copy.

**BR-2. SURVIVES (internal evidence): sell only the free read until the Instagram path past the reveal is verified. Pairs with P-2.**
- **Move:** reels, captions and bio calls to action promise the free read and nothing past it: no plan, no group, no worlds, no mentor. This holds until P-2 confirms that someone in Instagram's built-in browser can continue without redoing the test.
- **Evidence:**
  - From the brand seat, reading deploy branch origin/beta/friends-2026-10-05 @bc43909 and alt-ego-app.html line 4914 (seat-reported 11-08, not re-checked): /api/auth/config returns email:false, and Instagram in-app users are told Google sign-in won't work there.
  - Competitor funnels hand off once and cleanly: Co-Star goes to its own /download page, Umax goes straight to the App Store, and The Pattern's deep link is an App Store stub (11-08).
- **Skeptic check:** this isn't a competitor claim, and nothing challenges it.
- **Falsifier:** the P-2 phone check shows answers survive "Open in browser" and sign-in completes. Then lift the restriction.
- **14-day test:** from day 1, the copy rule applies to every ferrari and midas draft. Lift it only on a P-2 pass.

**BR-3. SURVIVES (the mechanic is verified; reach is what the test measures): use Instagram's Collab feature on the first reels.**
- **Move:**
  - Shadow Roll reels invite the friend on camera as co-author.
  - "Did we get you right?" posts from Kenneth's personal account invite @altdotego as co-author. That puts brand content on his personal grid, which is his call.
- **Evidence:**
  - Collab credits read from post paths and grids, 11-08:
    - @melrobbins: 3 of her last 12 posts (People, /figuringout.co/reel/DfXYBZ7M5yK/, /kerrywashington/reel/DfVmiwkv82r/).
    - @thepattern: a carousel credited to @dreamsisterjane, re-confirmed by the directed pass.
    - @thedankoe: newest post credited to @edendotso.
    - @itswishew: one reel credited to "Jay".
    - @dimensional.me: a collab with INNI on 2026-02-01.
  - Brand accounts posting alone into a small base don't grow: @purpose.app gets 4 likes and 0 comments on daily reels, and @itswishew posts about 0.8 reels a day to 1,790 followers (11-08).
- **Skeptic check:** collab credits come from post URLs, not alt-text, so the skeptic's objection about grid parsing doesn't reach them. Whether collabs add reach is untested, and that is what the falsifier measures.
- **Falsifier:** collab posts don't beat their solo twins on accounts reached, non-follower share and reveals per tag, in both pairs. Then drop collabs; they aren't worth asking friends for consent.
- **14-day test:** within the @altdotego slate, each Warrior and Lover shadow line posts once solo and once as a collab, each time with a different adult friend. Compare at +72h.
- **Constraints:** adults only, with written consent to their face and co-authorship before posting. Invites are personal, never cold, and accepted by hand.

**BR-U1. UNPROVEN (the highest-value test): founder reels on Kenneth's personal Instagram, run to measure the funnel rate, not to grow followers. Pairs with P-1.**
- **Move:**
  - 6–8 reels Kenneth films himself over 14 days, about 4 a week.
  - One call to action per reel: "find your shadow, link in bio".
  - One bio link straight to the free reveal, with a source tag (`alt-ego.org/?src=kig` or `?via=kenneth-epN`). No Linktree.
  - @altdotego keeps its own tag and stays the proof surface.
- **Evidence:**
  - Koe's bio goes to his own storefront, which opens with a 7-option self-description quiz (thedankoe.eden.so, 11-08).
  - Co-Star goes to its own /download page.
  - Manson goes bio, then Linktree, then "Sign Up for PURPOSE" (11-08).
  - Counter-evidence: Purpose has 539 US ratings behind a 2.3M-follower founder.
- **Why it's unproven:** the directed research backed the challenge to the founder-transfer premise (see dissent). It runs only as a measurement of Kenneth's own number.
- **Falsifier:** across at least 6 reels, any of these means his account isn't the acquisition engine at its current size:
  - fewer than 25 tagged reveal starts;
  - link taps under 0.5% of accounts reached;
  - kig visitors completing or tapping a price at a lower rate than direct traffic.
  - If it fails, shift the next 14 days to collabs with accounts he already knows (invited personally), or to the campus and Seton Hall channel.
- **14-day test:**
  - Kenneth films and posts by hand. Agents draft hooks and captions only. No stock footage, no AI video.
  - Read Instagram Insights (reach, non-follower share, profile visits, link taps) and tagged completions on days 7 and 14.
  - Metrics stay private. No comment-keyword DM tool.

**BR-U2. UNPROVEN (test only): a carousel-versus-reel test, plus three pinned posts on @altdotego. Pairs with P-4.**
- **Move:**
  - Pin three posts on the empty grid:
    1. A "12 shadows" type-only carousel: one slide per archetype, shadow names only where the engine has verified them, and a last slide pointing to the free read.
    2. The first "Did we get you right?" collab.
    3. The first Shadow Roll.
  - Then run up to 3 pairs. Each pair is one archetype's shadow as a tag-yourself carousel built from Origin Card data, and the same shadow as a reel Kenneth films. Post the two a few days apart at the same time of day.
- **Evidence:**
  - Grids read 11-08:
    - @costarastrology: no reels in its last 12 posts, all weekly text carousels from Jun 25 to Nov 5 (re-confirmed on a third read).
    - @finchcare: 11 of 12 static.
    - @thedankoe: 8 of 12 carousels.
  - Person-led accounts post reels 1 to 2.7 times a day.
  - LePera and Robbins each pin 3 conversion posts.
  - BRAND-FROM-GROUND (10-28) treats carousels as a side lane.
- **Why it's unproven:** the second half of the skeptic's format-mix challenge stands. No carousel reach or engagement was read for any account, and what a 1.9M-follower legacy base is fed says nothing about a 0-post account.
- **Falsifier:**
  - Carousels score at or below their paired reel on shares plus saves per 1,000 reached in at least 2 of 3 pairs, or produce zero intake starts. Then carousels stay a side lane.
  - External link taps stay under about 2% of profile visits once visits pass about 200. Then the pinned set isn't converting. (The 2% is a starting assumption, not a benchmark.)
- **14-day test:**
  - midas drafts in Canva from the engine's ARCHETYPES copy and Origin Card data, with no stock and no AI imagery.
  - Kenneth reviews, publishes and pins by hand.
  - Read on day 14 and treat the result as directional, since the first posts on a 0-post account are noisy.

**BR-U3. UNPROVEN (test only): the default ask is "comment your archetype" or "send this to the [Archetype]", plus a Story link sticker posted by hand. No DM promise.**
- **Evidence:** the directed brand pass read 11 reels on 11-08 and compared comments per like:
  - Question prompt or no caption (@dimensional.me): 11–12%.
  - "Comment X and I'll send you my free guide" (@markmanson): 1.0–4.5%, with a flat 34–51 comments per post however many likes it got.
  - Link in bio (@thepattern 0.5–1.0%, @purpose.app 0%).
- **Why it's unproven:** only 11 reels, likes-based, with no clean no-ask control. The TikTok ask rule (2.71x) is untested on Instagram, and plays can't be read.
- **Falsifier:** across the slate, posts with an ask don't beat posts without one on comments per 1,000 reach. Then drop the ask rule from the Instagram playbook.
- **14-day test:** runs inside the existing slate, with no extra posts.

**FLAGGED (brand and marketing):**
- **Comment a keyword, get a DM** (Manson's "Comment DREAM…", BRAND-FROM-GROUND's "comment READ"). Links in comments aren't clickable, so this means either manual DMs or an auto-DM tool. An auto-DM tool is new outward automation and needs Kenneth's decision; it is never a default. A manual READ is fine only on posts Kenneth commits to answer the same day.
- **Posting daily from the brand account the way Purpose does.** The evidence is against it (4 likes and 0 comments, 11-08).
- **Proof or traction copy** ("Trusted by 250k+", "98%", "#1"). This breaks the hard constraint: no usage numbers in public copy. Purpose's own proof is weak anyway: 539 ratings and "Lorem ipsum" left in its testimonials.
- **Umax-style looksmaxxing** is an audience signal only, never a brand template. It's outside the self-development lane.
- **The Pattern's content deep link** is dropped (it's a stub). Co-Star's own /download page is already live for Alt. Ego as the single bio link in PROFILE.md.

### (3) Product (each move paired with its brand move)

**P-1, paired with BR-U1 and BR-1. SURVIVES: instrument the Instagram funnel per tag before changing anything.**
- **Move:**
  - Add price_view and price_tap, split by Core, Circle and the one-time option, to the per-tag /via readout. Use the same anon_id join it already uses for intake.
  - Add step events for Instagram-sourced visitors: landing, birth details submitted or skipped, prompts done, reveal shown, card shared, price screen.
  - Score every reel on reveals and taps per 1,000 views. Intake starts become secondary.
- **Evidence:**
  - Per the brand seat (seat-reported 11-08): /via joins only landing_cta_click, intake_start and intake_complete (origin/beta/friends-2026-10-05 @bc43909, server/routes/events.js around line 619). price_tap is logged (line 70) but shows up only site-wide in /steps.
  - No account exposes play counts logged out (directed brand pass, 11-08), and the Ad Library returned 403. Alt. Ego's own funnel is the only flow number the board can get.
- **Skeptic check:** this is the board's answer to the founder-transfer and follower-ratio challenges, and nothing challenges it.
- **Falsifier:**
  - If ranking tags by taps per 1,000 views and by starts per 1,000 views gives the same top and bottom series, starts were a good enough proxy. Drop the extra join.
  - If no tag produces a tap, the tap can't be measured at this volume. Stop treating it as the sale signal.
- **14-day test:**
  - Days 1–4, before founder reel #1: forge adds the events, ultron does a snippet check, Kenneth deploys.
  - Log each post with `/posted --via`, and enter views into views.json at +72h.
  - Run via-readout on day 14.
- **Constraints:** counts only. No birth data and no written answers go to analytics; user content stays on the Anthropic path. Use a Story sticker per reel, because a single bio link credits clicks from older reels to whichever tag is current.

**P-2, paired with BR-2. SURVIVES (a check, not a build): verify on a real phone that Instagram traffic can continue past the reveal.**
- **Move:**
  - From an Instagram bio link on a phone, run the reveal in Instagram's built-in browser.
  - Tap "Open in browser" and record whether the answers carry over and sign-in completes.
  - If they don't, Kenneth chooses between turning on email codes (a RESEND key, reviewed by ultron) and carrying the guest run across.
- **Evidence:** brand seat, seat-reported (dissent below). A desktop check can't rule out a mobile failure.
- **Falsifier:** the answers carry and sign-in completes. Then there's nothing to fix; lift BR-2.
- **14-day test:** phone check on days 1–2, decision by day 3. Any fix ships before the day-7 read of the founder reels.
- **Constraints:** turning on transactional email is a key and config change. ultron gates it and Kenneth decides.

**P-3, paired with BR-1. SURVIVES (conditional): make the shadow the headline of the Origin Card and the landing page, but only if BR-1 favors the shadow.**
- **Evidence:**
  - originCardData already carries the shadow but headlines with "The " + archetype (product seat, alt-ego-app.html).
  - Purpose reads back blind spots with no named type or shareable card on any page read (11-08).
- **Falsifier:** if BR-1's falsifier fires, the card and the landing page stay as they are.
- **14-day test:** spec it only. Nothing ships inside the 14 days; the ship decision comes from the day-14 read.

**P-4, paired with BR-U2. UNPROVEN: render the 12 carousel tiles from Origin Card data.**
- **Move:** render the 12 archetype and shadow faces from Origin Card data as static 1080×1350 tiles. Someone who sees a carousel and takes the test then gets the same face on their own card. The existing Story share and `?c=` compare link carry the loop.
- **Evidence:**
  - Co-Star's "tag yourself" sign posts (a third-party description, Her Campus, undated).
  - The Origin Card is already a 9:16 canvas drawn from archetype ids, with Story share and `?c=` (product seat).
  - Wishew shipped a share card to Instagram Stories in its 4.0 release and stayed flat at 144 US ratings. That comes from bugatti's 11-04 brief via the skeptic and was not re-read. A share card alone is not a proven loop.
- **Falsifier:** card sharing among completers is under 3%. Then the card isn't a growth loop, and reels shouldn't sell it as one. The BR-U2 falsifier also applies.
- **14-day test:** rendering work only. Read share_card_generated and share_card_shared on day 14.

**P-5, paired with keeping brand copy neutral on astrology. SURVIVES (a read, no build): settle the astrology fork from Alt. Ego's own events.**
- **Move:**
  - On day 14, pull intake_start, intake_birth_submit, intake_abandon and intake_complete, plus Origin Report unlocks, by tag. Put a one-line read in front of Kenneth, with the thresholds below set in advance.
  - Brand pairing: until that read, copy neither sells astrology nor positions against it. Use "12 archetypes"; avoid "birth chart" and "past your sign".
- **Evidence:**
  - Per Astra-logic.md (product seat): the intake runs birth details, then a mock chart, then 8 prompts. The birth step has been optional since P2. The reveal says "Your birth chart adds a deeper read on top of this."
  - On Instagram, astrology holds the big identity audiences: Co-Star 1.9M and The Pattern 352K (follower stock, 11-08).
  - Koe opens on a self-description quiz that asks for no personal data (11-08).
- **Skeptic check:** "avoid the astrology tone" is unproven (product-seat dissent). This read replaces it with Alt. Ego's own number.
- **Decision rules (set in advance):**
  - If 40% or more of Instagram-sourced starters abandon at birth details, move one quick choice that needs no personal data ahead of it.
  - If under 25% abandon, leave the order alone.
  - If at least 50% submit birth details and they complete at or above the rate of people who skip, the astrology layer pulls people through. Keep it, and bridge from it rather than avoiding it.
  - Under 30 starts, make no call.
- **14-day test:** read only. No copy or flow change ships inside the 14 days. Positioning is Kenneth's call; if birth details leave the front door, suggest `/compass refresh` rather than editing anything.

### Filming budget (the binding constraint)

All the slates together come to about 10–12 reels Kenneth films himself in 14 days:
- 6–8 founder reels (BR-U1, which also carries the BR-1 hook split);
- 4 Shadow Rolls on @altdotego (2 archetypes, shadow-first and strength-first), half of them as collabs;
- up to 3 carousels, which need no filming.

If he can't film that much, cut from the bottom: first the BR-U2 carousel pairs, then the BR-3 collab twins. Keep BR-U1 and BR-1, since they share one slate.

---

## Protected dissent

These are the fatal or major challenges the directed research didn't answer, quoted verbatim and attributed to their seat. Where a challenge was partly answered, the answered part is stated and the full text is still quoted.

### The founder account as the acquisition engine (all four seats; the directed brand pass backed the challenge)

**skeptic.** Target: the conclusion that Kenneth's personal account should be the acquisition engine.
> "Survivorship bias, plus a flow number that points the other way. The sample is hand-picked famous creators: Robbins, Shetty, LePera, Manson and Koe. The many self-dev creators who sell nothing were never read. The one conversion proxy any stream pulled undercuts the claim. A 2.3M-follower founder who calls himself Chief Growth Officer has an app with 539 US ratings, ranked #84 in Health & Fitness, with a third-party mirror showing about 24K downloads and Lorem ipsum still in its testimonial slots. Finch runs a faceless illustration account, has 649K followers and 773K ratings. Wishew's 11-04 bugatti recheck shows US ratings flat at 144 despite daily reels and paid ads. Follower counts are a stock; nothing read measures flow. The pattern also only transfers if the founder already has an audience, and Kenneth's personal follower count is not in the evidence."

**business_model.** Target: "persons beat apps by two to three orders of magnitude."
> "Audience size shows where reach piled up over a decade of bestsellers and podcasts. It says nothing about how well a founder funnel converts. The one founder-to-app funnel we can measure, Purpose, points the other way: about 11 months after launch (2025-12-04), a 2.3M-follower founder who calls himself Chief Growth Officer has 539 US App Store ratings and a #84 rank in Health & Fitness. Finch has no founder face and 773K ratings. The 'orders of magnitude' wording also overstates the streams' own data: the content stream's range is 1.2x to 37x, and 163x holds only for Manson against his own app. Kenneth's personal account starts from a small base, and no stream sized how long it takes to build an audience or what an install costs that way. Copying the channel is defensible. Treating it as proof that the channel converts is not."

**brand_marketing.** Target: "Kenneth's personal account is the acquisition engine."
> "This reads follower counts as if they were funnel output, and it gets the cause backwards. Manson, Robbins, Shetty and LePera spent years building audiences on books and podcasts before they had any product. The 163x founder-to-app ratio actually shows that a founder's audience does not carry over to the product. Purpose has had a 2.3M-follower 'Chief Growth Officer' promoting it since its 2025-12-04 launch, and after about 11 months it has 14.1K IG followers and 539 US App Store ratings. No stream read a single conversion number. Keep the mechanism (a face plus one specific ask) and drop the scale argument. Kenneth's account doesn't start with an audience, so the person-led example that actually applies is Status's small-account maker confession, not Manson's offer ladder."

**product.** Target: "@markmanson is 163x @purpose.app."
> "Selection bias. Every person-account in the set (Manson, Robbins, Shetty, LePera, Koe) was famous before its product launched, through bestsellers, Netflix or ten years of posting. The ratio measures fame they already had, not how well a channel works from zero, and no conversion data was read. The direction matches the 10-28 Kenneth-as-maker rule, but the ratio cannot size anything. It also must not be used to justify building Manson's ladder (7 free lead magnets, 4 courses, a cohort, a community). That is a content business Alt. Ego does not have, and building it would be the product trying to fix a distribution problem."

### The "open" non-astrology lane and the follower ratios (open: no plays read, no ad data)

**skeptic.** Target: "the non-astrology identity lane on Instagram is open."
> "This is absence of evidence. It rests on 5 brand accounts. The streams list as unread: Archetype, Status, Headway, BetterMe, Rosebud's real handle, and the whole MBTI/archetype meme-creator layer. A 30.7K fan page on a brand that has no official account suggests demand sits with creators, not apps. The Meta Ad Library returned 403, so the paid layer was invisible, and paid is where Imprint (and per bugatti, Wishew) actually acquire users. An empty organic lane next to an active paid lane means the lane is bought, not open. Dimensional going dormant on IG fits 'IG did not pay off for a psych-test brand' at least as well as it fits 'open lane'."

**skeptic.** Target: the Instagram-to-TikTok follower ratios. (The directed pass read likes and comments on 11 reels; plays are still unread. The Pattern's 0.2% likes per follower supports the stock-not-reach reading.)
> "The two sides were read 11 days apart (TikTok on 10-28, IG on 11-08), and the IG side is a rounded display passed through a summarizer. More important, follower stock reflects account age. Co-Star's IG was built from 2017 to 2020, before US TikTok scale. A 5x ratio of accumulated followers says where an audience was collected, not where reach is earned today. No post-level reach, views or engagement were readable on IG for any account."

**brand_marketing.** Target: "the non-astrology identity lane on Instagram is open."
> "An empty lane is not the same as an opportunity. Dimensional, the lab's best reel teacher, ran an IG account, let it go dormant at 13.2K and kept a TikTok 4x larger. 16Personalities, the biggest test brand, never built an IG at all. Co-Star's 1.9M followers piled up over years, and it now feeds them weekly static carousels. That is an old base, not proof that a reveal earns new reach on IG today. 'Open' and 'doesn't pay' fit the same facts, and with no post-level plays read, nothing separates them."

**business_model.** Target: the same claim. Partly answered: the directed business-model pass priced four identity-reveal apps, so the lane now has a revenue side. Whether Instagram pays psych-test brands is still open.
> "An open lane can also be a lane that doesn't pay. The biggest psych-test business, 16Personalities, runs no official Instagram and makes its money from a one-time premium profile reached through search (11-02 tiers doc). Dimensional let Instagram go dormant at 13.2K followers, 0.23x its TikTok. That fits Instagram not paying for psych-test brands just as well as it fits an opening. Prior bugatti work (2026-11-07 birth-chart brief) found the lane's money in The Pattern (sustained top-40 grossing, no disclosed round) and Nebula (a web quiz into a subscription, an FTC defendant). Both charge for the read itself. None of today's streams priced a single identity-reveal app, so the 'open lane' claim has no revenue side at all."

**product.** Target: "avoid the astrology tone; the lane is open." (Open; P-5 is the board's response.)
> "An empty lane is not proof of demand. Dimensional made TikTok work (56.3K) and stalled at 13.2K on IG. That reads at least as plausibly as 'IG doesn't pay for the psych-test format' as it does 'open lane'. The product is also already in astrology: Astra-logic.md says the intake runs birth intake, then a mock chart, then 8 free-text prompts, and the reveal screen says 'Your birth chart adds a deeper read on top of this' next to 'Unlock your full Origin Report'. 'Avoid the astrology tone' is a product decision dressed as a copy note. It should be decided from Alt. Ego's own funnel events, not inferred from competitor follower counts."

### Core at $19.99 and the group (backed by the directed product pass: Purpose has a live mentor, an assessment and Quests; its group is off the app)

**business_model.** Target: "$19.99 is no longer a guess."
> "A rival publishing a price doesn't show people will pay it. Purpose lists five live price points ($6.99/wk, $12.99 and $19.99 a month, $119.99 and $149.99 a year), which says Purpose itself hasn't settled on a price, and 539 ratings suggests low paid volume. 'Funded' has no support: no stream shows a Purpose round, and the seller is Why Not Now LLC. The bigger revenue problem is what Core contains today. At $19.99 it is Purpose's price for less product: Purpose's AI mentor is live, while Alt. Ego's mentor is scripted (model key off) and its group isn't wired (Brotherhood invites and matching, per the 11-02 tiers doc). So 'win on the group' rests on a feature that doesn't exist yet. Until it does, matching the price means matching Purpose's price with a weaker product."

**brand_marketing.** Target: "Core has to win on the group" and "Purpose's daily posting is the threat." (The directed product pass narrowed the shadow further: Purpose reads back "blind spots".)
> "Purpose's daily-posting account is the best evidence that posting often on a brand account doesn't build an audience: 14.1K followers after about 11 months, even with a 2.3M founder. Wishew posts about one reel a day to 1,790 followers on roughly $7.2M raised. The real threat is Purpose's offer: the same $19.99/mo, the headline 'An App That Knows You', and know-yourself-then-build-yourself in one sentence. The group would set Alt. Ego apart, but Brotherhood invites and matching aren't wired, so under the real-or-absent rule it can't appear in public copy yet. Today the only difference Alt. Ego can claim is the shadow."

**product.** Target: "the Brotherhood wedge holds." Partly answered: Purpose's in-app features were read through release notes and a walkthrough, and no group was found. The facts that the group is unbuilt and that the age floor is unsettled are still open.
> "Both streams say they only read profile headers, Linktrees and first-party landing pages. Neither saw inside any app, so 'the wedge holds' is not established. The claim also asks the product to make its case with the one layer that does not exist yet: the 11-02 pricing doc says Brotherhood invites and matching are not wired. Matching strangers into a group under a 16+ age floor puts minors with adult strangers, which is a security call and not a sprint item. The comps cited are adult-membership models (SelfHealers Circle pods, Hamza's $47/mo Skool and his '2600+ members' group chat), so copying them hits the age floor directly. The Maybach charter calls the bet '18+' while the live floor is 16. Kenneth has to settle that fork before the group can justify a price."

**skeptic.** Target: SelfHealers Circle as proof that PRISM's Circle design works. (Open; not read.)
> "No price, no member count and no retention were read. 'Already running' is not the same as 'working'. The product is licensed-therapist group healing, while Alt. Ego's mentor scope is explicitly not therapy (pricing doc 11-02). The analogy imports a clinical frame Alt. Ego cannot offer and should not market."

### Wishew, and how grid reads are interpreted (open)

**skeptic.** Target: Wishew treated as minor because it has 1,790 followers. (The Ad Library wasn't read logged in.)
> "This is the vanity-metric error in reverse. Wishew is the funded company on the board (about $7.2M of equity filed) that shipped 4.0 on 10-19 with peer-awarded Reputation Points and a share card to IG Stories, per the 11-04 bugatti brief. The streams judged it on organic IG followers and could not see its paid reach, because the Ad Library returned 403. 'Instagram is a paid-ad surface for Wishew' is an inference with zero ad data behind it. The useful skeptic read cuts both ways: funded, shipping the share loop, and still flat at 144 US ratings. That is a warning against assuming a share card plus 'becoming' language converts."

**skeptic.** Target: format mix and posting cadence taken from the grids. Partly answered: Co-Star's no-reel grid was re-confirmed on a third read. The reach half is open.
> "The method shows a fault inside the same read. The summarizer reported 4 pinned posts on @markmanson, and Instagram allows only 3. Some grid parses are therefore wrong, and format labels taken from alt-text cannot be trusted until checked against a logged-in view. Even if accurate, format mix describes what winners post, not what reaches anyone. Co-Star posting static carousels to a legacy 1.9M audience is not evidence that carousels earn reach for a 0-post account."

### Alt. Ego's own funnel (open; handled by moves P-1, P-2 and BR-U3, not by research)

**brand_marketing.** Target: how content gets scored (the ?via= readout).
> "The per-tag readout counts only landing_cta_click, intake_start and intake_complete (deploy branch origin/beta/friends-2026-10-05 @bc43909, server/routes/events.js, /via query around line 619). price_view and price_tap are logged (line 70) but appear only in the site-wide /steps report, never per tag. So every content lesson the fleet learns rewards starting the test, not wanting to pay. The single bio link makes this worse: the attribution README notes that clicks from older reels get credited to whichever tag is in the bio now."

**brand_marketing.** Target: the live path from Instagram into the app after the reveal.
> "Live sign-in is Google only: /api/auth/config returns email:false because RESEND is unset. The app tells Instagram in-app users 'Instagram's built-in browser can't sign in with Google... Open in browser' (alt-ego-app.html line 4914). Only the email version of that message promises 'your answers stay'. The guest run sits in that browser's sessionStorage and localStorage, so (inference) the answers don't carry over to Safari. An IG viewer can get the reveal and tap a tier, but continuing into the worlds, the part Core actually charges for, means leaving Instagram and probably redoing the test. Until email codes are on, reels and the bio should sell the free read only: no plan, no group, no worlds."

**brand_marketing.** Target: the "comment READ and I'll send you the link" step in the founder funnel. (Manson's keyword asks draw a flat 34–51 comments; which DM tool he uses is unverified.)
> "Links in IG comments aren't clickable, so every READ turns into a manual DM. Status's version of this format drew 448-517 comments, which would be a full day of DMs for each post that works. An unanswered READ is also a broken promise sitting publicly under the post. The only way to scale it is a comment-keyword auto-DM tool, which is new outward automation and needs Kenneth's decision, not a default. Make the default ask 'send this to the [Archetype]' or 'comment your archetype', with a link sticker in a Story for each post. Use READ only on posts Kenneth commits to answer the same day."

**Answered, so not quoted:**
- The skeptic's "Brotherhood is vacant" challenge: the narrower claim was adopted after the directed product pass.
- The product seat's challenge on borrowing The Pattern's deep link and Co-Star's /download page: the deep link turned out to be an App Store stub, and the single bio link is already live.

---

## Kenneth's calls

1. **Age floor.** 16 (live) or 18+ (charter). Every group move waits on this. Purpose's app is rated 18+.
2. **Astrology fork.** Decide after the P-5 read on day 14. Positioning change goes through `/compass refresh`, never a direct edit.
3. **Comment-keyword auto-DM tool.** Yes or no. It is outward automation and is off by default.
4. **Brand collabs on his personal grid** (BR-3).
5. **Turning on email sign-in codes** if P-2 fails. It needs a RESEND key and an ultron review.
6. **Price and copy for the one-time option** (BM-1), and whether to launch the 18+ pilot pod (BM-2).
7. **Next research pass.** This is the skeptic's question the board didn't assign:
   - Re-read US App Store rating counts and ranks on 11-22 against the 11-08 baselines: Purpose 539 and #84 Health & Fitness; Finch 773K; Co-Star "Chart #58 Lifestyle"; plus Wishew, The Pattern and Dimensional.
   - In Kenneth's logged-in browser, read only: Meta Ad Library active ads for Purpose, Wishew and Imprint, and play counts on the /reels/ tabs. Nothing is liked, followed or DMed.

---

## Competitor table

| Account | Followers (date, source) | Offer | Price (date, source) | Funnel |
|---|---|---|---|---|
| @costarastrology (Co-Star) | 1.9M IG, 2026-11-08 logged-out profile read (3 streams); TikTok 351.5K, 10-28 ACCOUNTS.md | Free natal chart, daily horoscope, friend compatibility; paid deeper reads | Advanced Chart - Self $8.99, Advanced Chart - Relationships $8.99, Year Ahead $11.99, Crush Report 5-pack $2.99, question packs $4.99–$11.99, Eros $8.99, Pro-Star $2.99/mo (App Store id1264782561, 11-08) | Bio to costarastrology.com/download, then install; weekly text carousels, 0 reels in last 12 |
| @thepattern | 352K, 11-08 profile read; TikTok 85.9K, 10-28 | Free core Pattern and basic bonds; Go Deeper+ subscription; Connect+ dating | $14.99/mo, $29.99/qtr, $83.99/yr; profile slots $9.99–$19.99 one-time; Connect+ $24.99/qtr (id1071085727, 11-08) | Bio to linktr.ee/thepattern; deep links are App Store stubs; about 1.6 posts/wk; reels read: 799 likes/4 comments, 708/7 |
| @dimensional.me | 13.2K, 11-08; TikTok 56.3K, 10-28 | Free personality profile; Dimensional Plus (AI Counselor, more assessments); credits | Plus $59.99 / $44.99 / $19.99 (cadence not labeled); credits $4.99 / $9.99 (id1520060596, 11-08); soft paywall after about 10 counselor messages (third-party) | Bio to dimensional.me; dormant on IG since 2026-04-22 |
| @16personalities (fan account, not the brand) | 30.7K, 11-08; last post 2020-07-08 | Brand: free test; Premium Career Suite | €29 one-time (16personalities.com/premium-profile, 11-08, served in EUR; USD unread) | No official IG; the brand is reached through search |
| @purpose.app (Purpose) | 14.1K, 11-08 | AI mentor app: about 40-step personality assessment read back in chat, goals, Quests (Manson's courses); Discord off-app (1,323 members, 11-08) | $19.99/mo, $149.99/yr, 7-day trial; IAPs also $6.99/wk, $12.99/mo, $119.99/yr (purpose.app plus id6749098156, 11-08); 539 US ratings, #84 Health & Fitness | Bio to linktr.ee/hey.purpose (includes Discord), then iOS; near-daily posts; 2 reels read at 4 likes / 0 comments each |
| @markmanson | 2.3M, 11-08; about 2.2M on 2026-08-25 (CreatorDB, third-party) | Books, podcast, newsletter, free lead magnets, 4 paid courses, VALUES Sprint, SOLVED community, Purpose | Course prices unread; Purpose as above | Bio to linktr.ee/markmanson, then "Sign Up for PURPOSE" (web-payment link 404 on 11-08); "Comment X" asks for a free guide by DM; about 2.7 posts/day |
| @the.holistic.psychologist (LePera) | 8.9M, 11-08; 8,971,011 on 2026-08-31 (CreatorDB, third-party) | SelfHealers Circle: 9 live therapist-led group sessions/mo in a members' app; free journals and workbooks | Unread | Bio to linkin.bio, then waitlist; 3 pinned conversion posts; about 0.9 posts/day |
| @thedankoe | 1.7M, 11-08; 1,755,038 in Oct 2026 (IQFluence, third-party) | Eden storefront: courses, Human 3.0 plan with AI coach, Dan Koe AI; Eden SaaS; nootropic | Launchpad $99, Human 3.0 $99, 2 Hour Writer $150, Mental Monetization $225, Dan Koe AI $299, all one-time (thedankoe.eden.so, 11-08) | Bio to storefront, which opens with a 7-option route quiz; carousel-first, about 2/wk |
| @cultleaderhamza | 230K, 11-08; 233K at −1.92%/mo (IQFluence, third-party) | Free IG group chat ("2600+ members"); Skool for educational content creators (make money online) | $47/mo, 665 members (skool.com/adonis, 11-08); conflicting third-party claim of $129/mo | Bio to group chat, then Skool |
| @finchcare (Finch) | 649K, 11-08; TikTok 482.1K, 10-28 | Self-care pet app, Finch Plus, merch, UGC creator program | Plus IAPs $5.99–$69.99 (durations not labeled), Guardian $7.99 (id1528595748, 11-08); 773K ratings at 4.9, #15 Health & Fitness | Bio to linktr.ee/finchcare (feedback, merch, creator program, download, Discord, Facebook group); illustration posts about 0.9/day |
| @umax.app | 125K, 11-08 (landscape stream only); TikTok 43.9K | Looksmaxxing face-analysis app | Unread | Bio straight to App Store; last post 2026-09-12 |
| @itswishew (Wishew) | 1,790, 11-08 (verified badge) | "Social network of Becoming"; about $7.2M equity filed (watchlist) | Unread | Bio to wishew.com plus 2 links; about 0.8 reels/day; paid reach unread |
| @melrobbins | 13M, 11-08 | Podcast, book, Pure Genius Protein | n/a (media and consumer goods) | Bio to Apple Podcasts plus 2 links; about 2.25 posts/day; collabs on 3 of last 12 |
| @jayshetty | 18.9M, 11-08 | Podcast, Netflix, coaching (unread) | Unread | Bio to Netflix plus 4 links; Linktree removed |
| @mindvalley | 2.6M, 11-08 | Membership ("20M+ members" is company copy) | Unread | Bio to start.mindvalley.com/learn-more |
| @imprintapp (Imprint) | Walled (empty page, 11-08) | Unread | Unread | Meta ads ran 2026-07-29 to 10-26 (10-28 lab) |
| Rosebud | Handle unresolved (@rosebud.app is an empty account) | Unread | Unread | Unread |

**Walled sources:**
- Meta Ad Library: 403 logged out, so no ad start dates or creative for any account.
- Instagram play and view counts: not shown on any logged-out grid or reel page. The /reels/ tab renders empty, and grid captions and likes are alt-text only.
- @imprintapp: empty page. Rosebud's real handle: unresolved.
- Purpose pages: purpose.app/web-payment-lp-bonus-course returned 404. The join.heypurpose.com quiz and the SOLVED bundle pages need a browser to render. Purpose's onboarding result screen was never observed (not run). Its Google Play listing was truncated. TechRadar was truncated or 403.
- linktr.ee/jayshetty: removed. linkin.bio/theholisticpsychologist: JavaScript shell only. SelfHealers Circle price and waitlist: unread.
- Social Blade: 403. HypeAuditor, IQFluence, Qoruz and CreatorDB: search snippets only.
- 16Personalities: /profiles returned 404, and the US-dollar price is unread.
- Whether The Pattern or Dimensional paywall during onboarding: needs an install.
- A raw curl of Instagram was blocked by the permission classifier.
- Not attempted: Archetype, Status, Headway, BetterMe, Huberman, Daily Stoic, Habitica, SVRN, an @altdotego self-check, and Kenneth's personal account size.

**Evidence quality:**
- **Total:** 79 findings, using the labels the streams themselves assigned. 54 come from the landscape, content and model streams; 25 from the three directed passes.
- **Split:** 61 verified (77%), 6 third-party (8%), 12 unverified (15%). The streams alone: 43 / 2 / 9. The directed passes: 18 / 4 / 3.
- **What "verified" means here:** one logged-out read on 2026-11-08, through WebFetch's summarizer, of Instagram's rounded display figures.
- **Two labels are generous.** The content stream's @imprintapp row records an empty page but is marked verified. The landscape stream's identity-lane row is marked verified but tags itself as inference.
- **No play count was read for any account.**

Nothing posts or sends. Every move above is staged, and Kenneth decides.
