---
agent: ferrari
query: Decode the FORMAT that let a 456-follower Erly account do 1.4M views — does format beat follower count, and what rule transfers to the 41 rendered reels?
date: 2026-09-17
mode: analyze
platforms: [tiktok, instagram, youtube_shorts, x, reddit]
subject: Erly (Glacier Labs LLC) — @biancawakesup and the alarm-app persona-account lane
top_finding: The 08-31 premise does not survive contact with the primary surface — the breakout was 15.8M views (not 1.4M), it happened 2026-05-03 (not 08-15→08-22), and the SAME creator running the IDENTICAL template today does 800–7,300 views. Format is the price of a lottery ticket, not the cause of the reach.
ingest_diagnostic:
  successful_live: [tiktok, instagram]
  blocked_with_workaround: [youtube_shorts, x]
  fully_blocked: [reddit]
  notes: "TikTok fully opened this run for the first time in this lane — SSR profile JSON + /embed/@handle videoList + per-video detail JSON + yt-dlp asset pull, all first-hand. Instagram og-tags via facebookexternalhit UA give follower/post counts (bios still gated). Reddit REGRESSED: old.reddit.com/search.json now 302s to a login wall (reason=lor2), and www.reddit.com/search.rss returns a generic feed that ignores q= — the 09-14 route is dead. Wayback CDX recovered an archived 2026-05-28 profile snapshot that dates the follower count."
---

# Erly — the format that did 15.8M views, and why reproducing it produced 7,313

## TL;DR

The steer's premise was built on a vendor claim that does not survive a primary check: @biancawakesup's breakout was **15.8M views on 2026-05-03**, not 1.4M in August, and the account held **1,669 followers three weeks after it** (archived), not 456. The format is fully recovered and fully transferable — but the same creator running the byte-identical template on 2026-08-21 and 2026-09-17 does **3,723 and 7,313 views**, and a sibling Erly persona account running the same creative daily does **289–663**, so **format is the entry ticket to a heavy-tailed draw, not the cause of the reach.**

---

## Reference list (refreshed this run)

Delta off 2026-09-14. **The 08-03 / 08-21 / 09-14 cull decisions carry forward intact** — nothing culled was re-added, nothing un-culled on one week of data. Every app-level figure below is from **Apple's `lookup` / `search` API, first-hand 2026-09-17**.

- **Added: Wayk (Dialed Labs Inc.)** — surfaced while resolving Erly's competitive set and it is the bigger story. Released **2026-02-03**, already at **19,213 US ratings / 4.74**, last ship **2026-09-15**. That is *more ratings than Erly* (15,874) in *seven months instead of twelve*, in the identical lane, shipping weekly. Erly was carried as the lane's breakout; on the only scale metric either publishes, **Erly is the number two.**
- **Added (as a lane, not a company): the `<name>wakesup` persona-account template.** Not a startup — a **shared UGC motion** now run by at least three competing alarm apps (Erly, Timey, Snoozless) off the identical handle pattern and the identical bio structure. See the ingest. This is the single most transferable object in the run.
- **Still on, no change (checked, nothing moved):**
  - **Erly (Glacier Labs LLC)** — 15,874 US ratings, ship 2026-09-12. Android (`com.erly.myapp`) is **50K+ installs / 4.7 / 4.93K reviews, last updated 2026-05-07** — four months stale while iOS ships. Reclassify from "breakout" to **"US-iOS single-platform, second in its own category."**
  - **Yope** — 10,452 ratings (10,392 on 09-14), +60 in three days. Alive, routine.
  - **Tomo / Mapo Labs** — 185 ratings, unchanged from 09-14 despite a 2026-09-16 ship. Flat.
  - **Friend**, **PSL / face-rating category** — nothing found.
- **Confirmations on WATCH entries (all three 09-14 flags resolved, none reversed):**
  - **Focustown** — the 09-14 disambiguation flag is **closed**: the tracked entity is **Focustown: Pomodoro Timer, Second Round Inc., released 2026-02-06, 6,345 ratings**. Record the publisher, not the name.
  - **Menace** — the 09-14 miscategorization call **confirmed** against the listing: *"Menace: AI Photo Video Editor," OneClick Commerce LLC.* Still last-shipped 2026-07-26 — now **7.7 weeks dark.**
  - **Shapes (Circle Labs, Inc.)** — 2,578 ratings vs 2,573 on 09-14. **+5 in three days.** Still no ship since 2026-08-13.
- **Archetype – Identity Blueprint (Viral Tech Inc.)** — **20 US ratings**, last ship still 2026-06-20, now three months dark. The 09-14 "cleanest negative control in the library" verdict **holds and strengthens.**
- **Carried culls, unchanged:** Cluely, Limitless, Cal AI, Arc, AirChat, Granola, Raycast; the dev-tool tier and the -maxxing companies (08-03); **GoTall** (dropped 09-14, 6,780 ratings unchanged, stays dropped). Finch's grid-architecture reference decision from 07-30 still survives.

---

## Live ingest

### Entity

| Field | Value | Source |
|---|---|---|
| App | Erly: Wake Up Early | Apple lookup, first-hand 2026-09-17 |
| Publisher | Glacier Labs LLC, artistId 1868871706 | Apple lookup |
| Bundle id (iOS) | `com.jakeglacer.Erly` | Apple lookup |
| Bundle id (Android) | `com.erly.myapp` | Google Play, first-hand |
| Website | **erly.co** | WebSearch → fetched, HTTP 200 |
| Released | **2025-09-03** | Apple `releaseDate` |
| Last ship (iOS) | **2026-09-12**, v1.3.13, *"Bug fixes and performance improvements"* | Apple `currentVersionReleaseDate` |
| Last ship (Android) | **2026-05-07** | Google Play "Updated on" |
| US ratings | **15,874 / 4.79** | Apple lookup |
| Non-US ratings | GB 1,025 · CA 935 · AU 484 · DE 355 · FR 134 | Apple lookup, per storefront |

**Erly is a US-iOS business.** 15,874 of ~18,807 ratings across the six storefronts checked = **84% US**. That is the shape of a business acquired through US TikTok, and it is the reason this decode matters.

`erly.co` is a 494-byte React shell — a download-redirect page with a GA tag and nothing else. **No declared social handles anywhere on the owner's side**, which is why the handle resolution below is pattern-derived and bio-attested rather than owner-declared. Say so when citing it.

### TikTok — **open this run** (first time in this lane)

**Capability note, durable:** `tiktok.com/@handle` returns a full SSR `__UNIVERSAL_DATA_FOR_REHYDRATION__` payload with stats and bio. `tiktok.com/embed/@handle` returns a **`videoList` with per-video `playCount`** — the pagination-free way past the signed `item_list` API, which returned empty. `tiktok.com/@handle/video/<id>` returns diggs/shares/comments/collects/duration. `yt-dlp` pulls the asset. All four worked unauthenticated. **This is the route; write it down.**

#### @biancawakesup — the account the steer is about

- **Accessed (first-hand, SSR JSON, 2026-09-17):** handle `biancawakesup`, display name `biancaaa`, **2,450 followers / 23 following / 144 videos / 2,014,332 total likes.** Not verified, not a TikTok Shop seller, not a commerce account. Account created **2026-02-06** (decoded from `createTime`).
- **Bio, verbatim:** `No more snoozing😴 \nSearch "Erly" on the App store`
- **There is no link.** 20M+ views on the pinned videos and the bio routes to a **search instruction**, not a URL, not a Linktree. Hold that thought for the conversion section.
- **Archived checkpoint (Wayback, `20260528211838`, first-hand id_ fetch):** on **2026-05-28** — three weeks *after* the breakout — the account held **1,669 followers / 94 videos / 1.2M likes.**
- **Blocked:** comment text. `commentCount` is exposed, comment bodies are not. Comment-section ops **not observable without clippings.**

**Top-signal posts (all figures first-hand from the per-video detail JSON):**

| Posted | Views | Likes | Shares | Comments | Saves | Len | Overlay text |
|---|---|---|---|---|---|---|---|
| **2026-05-03** | **15,800,000** | 1,300,000 | **121,500** | 2,910 | 45,459 | 43s | *CRASHING OUT because I had to take a picture of my **LAPTOP** just to turn this off* |
| 2026-05-06 | 3,400,000 | 440,100 | 64,100 | 2,004 | 21,594 | 35s | *…a photo of a **PLUNGER**…* |
| 2026-04-29 | 915,200 | 141,800 | 12,200 | 587 | 5,876 | 48s | *…a mirror selfie on my **IPAD**…* |
| 2026-08-21 | 3,723 | 80 | **2** | 5 | 6 | 45s | *…do **10 squats**…* |
| 2026-09-17 | 7,313 | 554 | 23 | 13 | 18 | 39s | *…**dance for 15 seconds**…* |

Those top three are the account's **three pinned slots** — which is why they surface first in a list that is otherwise reverse-chronological.

- **Cadence (from decoded post timestamps):** near-daily. 08-16, 08-18, 08-19, 08-20, 08-21, 08-31, 09-01, 09-04, 09-16, 09-17. **144 videos since 2026-02-06** ≈ one post every 1.6 days for seven months.
- **Hook pattern:** one template, one variable slot. `CRASHING OUT because I had to [ABSURD TASK] to turn this off`. Every post on the account, breakout and baseline alike.
- **Hashtags:** the identical five on every post — `#foryou #wakeup #alarmnotworking #alarmclock #alarm`. Not a ladder, not rotated, not tiered.
- **Audio:** `original sound - biancaaa` on every post. **No trending audio.** The category's standard distribution lever is unused.

#### @erlyapp — the *owned* brand account

- **Accessed (first-hand):** **984 followers / 82 videos / 27,200 total likes.**
- **Last post: 2025-09-14.** The brand's own TikTok has been **dark for over a year.**
- Its posts are **photo carousels, not video** (`height: 0, width: 0`, photomode cover URLs). Best-ever post 169,500 views.
- **The comparison is the whole iceberg: the owned account has 27,200 lifetime likes. The persona account has 2,014,332 — a 74× gap, run by the same company, in the same window, on the same product.**

#### The sibling persona accounts — the control group

Probing the `<firstname>wakesup` handle pattern returned a **category-wide template**, not an Erly invention:

| Handle | App named in bio | Followers | Videos | Lifetime likes | Recent per-post views |
|---|---|---|---|---|---|
| **@biancawakesup** | Erly | 2,450 | 144 | **2,014,332** | 800–7,300 |
| **@ericawakesup** | **Erly** | 11 | 26 | **615** | 289–663 |
| @emmawakesup | Snoozless | 52 | 26 | 955 | 247–518 (pinned: 57.9K / 31.2K / 26.6K) |
| @kaylawakesup | *(unattributed, same genre)* | 9 | 12 | 666 | 283–3,399 |
| @sarahwakesup | Timey | 0 | 2 | 16 | — |

**@ericawakesup is the control that settles the question.** Same product, same handle pattern, near-identical bio (`No more snoozing. \nSearch "Erly" on the App Store.`), posting **every single day 09-09 → 09-16** with captions like *"Erly is the only alarm that gets me up 😭😭"* — and pulling **289 to 663 views a post.** Erly is running at least two of these. One of them made 2.01M lifetime likes; the other made 615.

**@emmawakesup reproduces the exact shape for a competitor:** three pinned outliers (57.9K / 31.2K / 26.6K, all August) sitting on top of a 247–518 baseline. Its 09-15 caption — *"My alarm made me take a pic of running water before it would turn off😭😭"* — is **bianca's creative, run by Snoozless.** The format isn't even proprietary.

### Instagram

- **Accessed (first-hand, og tags via `facebookexternalhit` UA):** **@erly.app** — *"Erly: Wake Up Early"* — **3,367 followers / 39 following / 10 posts.**
- **@biancawakesup does not exist on Instagram.** Confirmed by response-size fingerprint: the logged-out shell for a real profile carries og tags; for an absent handle it returns a 624,9xx-byte tag-less shell. `biancawakesup`, `bianca.wakesup`, `erly_app`, `erlyapp.co`, `erly.official`, `wakesupearly` all returned the absent fingerprint. **The winning creator is TikTok-only.**
- **@erlyapp** (IG) — 69 followers / **0 posts**. Parked handle.
- **Blocked:** bio text, captions, post-level engagement. Not recoverable without clippings.
- **Cadence:** 10 posts against 3,367 followers. Erly is not running Instagram as a channel.

### YouTube Shorts

- **`@erlyapp` and `@ErlyApp`: hard 404.** `@erly` resolves to *"Erly Briseño"* — an unrelated person (`externalId UCN5BC2USPAjbcwPgU01s6nw`).
- **Erly has no YouTube presence.** Absent, confirmed — not blocked.

### X

- **`x.com/erlyapp` exists but is not this company** — og description: *"erly is a complete business solution software with Accounting, HR, Payroll, Onboarding…"*. Different product, name collision.
- **`x.com/JakeGlacer`** — *"Jake Glacer,"* matching the iOS bundle id `com.jakeglacer.Erly`, so plausibly the founder. **3 followers, 1 following, joined Jun 2018.** Dormant.
- `erly_app`, `getErly`: HTTP 404.
- **Erly has no functioning X presence.** Timelines remain gated; profile existence and og description were readable.

### Reddit — **BLOCKED (regression)**

The 09-14 route is **dead.** `old.reddit.com/search.json` now returns **HTTP 302 → `/login/?reason=lor2`** — a hard login wall, on both a browser UA and a descriptive bot UA, on search and on plain subreddit listings alike. `www.reddit.com/search.json` serves HTML instead of JSON. `www.reddit.com/search.rss` returns HTTP 200 with a well-formed Atom feed that **ignores the `q=` parameter entirely** — it returned r/mieten, r/Tonsillectomy and r/mtg for a query of "erly alarm" — and 429s after two calls.

**This is a block, not a zero.** No claim about Erly's Reddit presence is made in this brief. Five consecutive runs, one three-day window of access on 09-14, now closed again.

---

## Decoded patterns

### The format, recovered frame by frame

The 15.8M asset was pulled with `yt-dlp` and probed with `ffmpeg` — 720×1280, 30fps, 43.4s. Contact sheet at 3.6s intervals below.

**Structure:**

- **0.0–3.5s — the face, alone.** Extreme close-up. Eyes screwed shut, brow furrowed, hand clamped on her forehead, satin bonnet on, half-buried in bedding. No product, no context, no setup. Just a person visibly *losing it.*
- **3.5–10s — the product's own screen.** Her hand reaching to an iPad showing Erly's alarm UI: **"Wake Up! 3:42"** and an orange action button. Then the passcode keypad. The timestamp is the proof — this genuinely is 3:42 in the morning.
- **10–38s — the consequence, in one unbroken handheld shot.** The app's in-app mission UI is live on screen: floating 3D object icons, an AR-style "Laptop" target reticle, the Erly wordmark sitting in the corner of its own interface. She stumbles around a dark bedroom hunting the physical object the app demanded. Camera swings wildly. Frames are motion-blurred to the point of abstraction.
- **38–43s — resolution.** The MacBook, found and photographed through the app. Mission complete.

**Format facts that matter, each measured not inferred:**

1. **Zero scene cuts.** `ffmpeg` scene detection at thresholds 0.30 *and* 0.12 found **no cut anywhere in 43.4 seconds.** This is one continuous take. Not a 1.5-second-cut reel. Not an edit.
2. **43 seconds, not 8.** The five sampled posts run 35s / 39s / 43s / 45s / 48s. This account has no short-form posts.
3. **The overlay text is one static sentence, held for the entire runtime.** Top third, white, heavy stroke, four lines. No karaoke captions, no caption cascade, no text animation, no b-roll. The sentence *is* the script.
4. **29 of 35 seconds are non-verbal.** The ASR track on the 3.4M post carries nothing until **00:29.66**, then: *"Where is it? It's right here. I did it. I did it. I did it. Thank you."* The first 85% of the video is alarm noise, breathing and rustling. **Speech appears only at the payoff.**
5. **The product is on screen for ~90% of the runtime** — but never as a demo. It's on screen because it is *doing something to her*, and its own UI carries the branding at zero production cost.
6. **The face is mandatory and un-fakeable.** This is 3:42am, no makeup, bonnet on, mid-anguish, genuinely awake because the app made her be. Not a single frame of this is generatable.
7. **Zero production value is a feature.** 540p source, blown highlights, motion blur, an unmade bed, a phone held wrong.

### Hook

**Type: self-deprecating complaint as proof.** *"CRASHING OUT because I had to take a picture of my LAPTOP just to turn this off."* The hook is a **grievance against the product**, and it works because the grievance is the strongest possible claim the product could make. She is not saying it works. She is **visibly, unhappily, 3:42am proof that it works.** Praise is a claim; a complaint is evidence.

The template's variable slot is the escalating-absurdity engine: LAPTOP → PLUNGER → IPAD → 10 SQUATS → DANCE FOR 15 SECONDS. Each is a curiosity gap you have to watch 43 seconds to close.

### Loop

**There is no loop.** Nothing in this brings the viewer back and nothing pulls in the next user. There is no invite, no streak-share, no friend code, no artifact, no comment mechanic. It is **paid-style creative running organically** — a top-of-funnel spray whose only downstream instruction is *"search the App Store."* What retains is the product's streak mechanic, which the content never mentions.

What the **share rate** shows is that the distribution is *social*, not algorithmic-only: **121,500 shares against 2,910 comments — a 42:1 share-to-comment ratio.** Compare the mature 08-21 baseline post: 2 shares, 5 comments, 0.4:1. The breakout wasn't just *served* to more people, it was **sent person-to-person at 14× the per-view rate** of the same creator's ordinary work. That is the one genuinely causal signal in the whole dataset, and it is **direct ground-truth validation of the SEND-FIRST rule Ferrari already wrote into `areas/alt-ego/ig-format-spec.md` on 08-06** — arrived at independently, from the other direction.

### Buyer

Someone who has already lost the fight with their own alarm and finds it funny rather than shameful. The creative never argues that waking early is good. It assumes you already failed this morning, and it offers **a punishment you'd enjoy watching someone else take.**

### Cadence read

Near-daily per persona account, across a **portfolio** of persona accounts, indefinitely, with the same template and the same five hashtags. The owned brand accounts (TikTok dark 12 months, IG 10 posts, YouTube absent, X absent) are **not a channel** — they are a formality. **The entire company runs on one motion: seed persona accounts, post the same creative every day, wait.**

### Metric being optimized

**Impressions, and nothing else — and the account is not instrumented to capture anything past them.** Evidence, all primary:

- **View-to-follow ≈ 0.012%.** 20.1M views across the three pinned posts → **2,450 total followers** on the account, ever, across 144 videos. Even attributing every follower to those three posts.
- **Follower growth after the breakout is flat.** 1,669 on 2026-05-28 (archived) → 2,450 on 2026-09-17. **+781 followers in 3.7 months on ~50 more posts.**
- **The bio has no link.** 20M views routed to *"Search 'Erly' on the App store."* No attribution, no deep link, no measurement.
- **The app's review velocity peaked two months BEFORE the breakout.** Apple's customer-review RSS (338 reviews, mostRecent, 10 pages): 2026-03 **89** · 2026-04 55 · **2026-05 40** · 2026-06 42 · 2026-07 21 · 2026-08 14. *Caveat, stated plainly: the RSS feed is a ~2% sample of 15,874 ratings, reviews are not installs, and rating prompts fire on their own schedule. This is directional, not conclusive.* The archived App Store rating counts — **5.4K on 2026-03-06 → 16K on 2026-08-07 → 15,874 today** — are too coarse to isolate May and do not contradict it.

**So: 15.8M views produced no measurable follower step, no measurable review step, and no link to click.** Close to pure impression.

---

## The steer's five questions, answered against primaries

**(1) Do the 456 followers and 1.4M views re-source? No — the 08-31 entry fails on all three of its load-bearing facts.**

| 08-31 claim | Primary finding, 2026-09-17 | Verdict |
|---|---|---|
| "1.4M views" | Top post is **15,800,000**. No post on the account is at 1.4M; the nearest is 915,200. | **Wrong, and understated by 11×** |
| "456-follower account" | **1,669 followers on 2026-05-28** (Wayback, three weeks post-breakout); 2,450 today. 456 is not verifiable at any checkpoint. | **Unverifiable; downgrade** |
| "in the 08-15→08-22 window" | Breakouts are **2026-04-29, 05-03, 05-06**. The actual 08-15→08-22 posts did **4,527 / 2,087 / 4,274 / 2,747 / 3,723**. | **Wrong by 3.5 months** |

This is **date-inflation, exactly the failure mode flagged in the standing instrument notes** — a vendor pushed a spring event into a live window, and the follower figure and view figure travelled with it. The 08-31 caveat about lightreel.ai / socialgrowthengineers.com was correct to flag them, and the flag was correct to act on.

**(2) The exact format.** Recovered above, frame by frame, from the downloaded asset. 43s, single continuous take, face-first for 3.5s, product UI on screen from 3.5s onward, one static overlay sentence, no trending audio, no cuts, 540p, no speech until the last 15%.

**(3) How many posts preceded the breakout?** The account opened **2026-02-06**. The first breakout (915K) landed **2026-04-29** — **twelve weeks in**. It held **94 videos by 2026-05-28**. **Not a first-post breakout.** The order matters: 915K on 04-29 → *then* the template was re-run and did 15.8M on 05-03 → *then* 3.4M on 05-06. **The account found the template, and then the template got a draw.**

**(4) Did the reach convert?** **Barely, and only to followers — 0.012% of views. To anything past that, unmeasurable by design:** no link in bio, no app-store attribution surface, review velocity peaked two months earlier. Treat it as **impression.**

**(5) The one transferable rule** — below.

---

## The rule for Midas — applicable to all 41 rendered reels without regenerating one

> **Put the overlay sentence in the first frame, state the cost the thing charged you, and make it a complaint — then let the existing footage run underneath it, uncut and unexplained.**

Every component is a **text-and-cover edit**, not a re-render:

1. **One static sentence, top third, held for the whole runtime.** Not a caption cascade, not karaoke. The 15.8M post carried four lines of white stroked text for 43 unbroken seconds. Whatever the 41 reels currently open with, **the sentence is the script and the footage is the evidence.**
2. **Frame it as a complaint about a cost, never as a benefit.** `CRASHING OUT because I had to [X]` is the structure. For Alt. Ego the slot is what the system made him confront, not what it gave him. A grievance is proof; praise is a claim. This is a **rewrite of the overlay line only.**
3. **One variable slot, run as a series.** The template is identical across five posts; only the object changes. The 41 reels should be **one sentence with 41 different completions**, not 41 different ideas — the recognition is what makes post #12 work.
4. **Optimize the line for a send, not a save.** The breakout's 42:1 share-to-comment ratio is the only causal signal here, and it independently confirms the SEND-FIRST rule already in `ig-format-spec.md` (08-06). Ask of each of the 41: *would a man send this to one specific friend who does this exact thing?* If the honest answer is no, the line is wrong regardless of how good the cut is.
5. **Stop treating length as a constraint.** 35–48 seconds, single take, no cuts, at 540p. Production value contributed nothing measurable. **Do not spend another hour of Pagani's finishing time chasing polish on this corpus.**

**And the rule that is not about format at all, which is the actual answer to the steer:**

> **One account cannot carry this. The motion is a portfolio, and the modal outcome of running this exact format is a few hundred lifetime likes.**

Five accounts running the identical template, first-hand today: **2,014,332 / 955 / 666 / 615 / 16 lifetime likes.** The winner has 895× the second place. Erly runs at least two of these itself and its second one has **615 likes across 26 videos.** Within the winner, **3 posts out of 144 carry essentially all of the reach**, and the same creator running the same template four months later does 7,313.

---

## Connect to Alt. Ego

- **Funnel stage served:** top — cold reach from a zero-audience account.
- **Loop fed:** acquisition. Note honestly that **Erly demonstrates no loop at all** — this decode contributes nothing to engagement, retention or monetization, and the 08-21 artifact-as-distribution finding remains the only real loop research in this lane.
- **Metric it should move:** **sends per reach** on the first 10 posted reels. Not follows, not saves. Follows are what Erly's 15.8M *failed* to produce at any meaningful rate; sends are the only thing in this dataset that separates a breakout from a baseline.

**The direct answer Maybach asked for:** *does the empty account stop being a blocker?* **Yes — 7 followers is genuinely not the constraint.** @biancawakesup did 915K views as a twelve-week-old account and @emmawakesup did 57.9K with 52 followers. TikTok's FYP is engagement-weighted, and the primary data confirms it end to end.

**But the corollary is the one that should change the plan:** *format does not substitute for distribution either.* The identical format, run by the identical creator, four months later, does 7,313 views. **Format is the price of a ticket in a heavy-tailed lottery.** The operational consequence is not "post better," it is **"post more, from more surfaces, for longer than feels reasonable."** 41 reels from one account is a thin book. 144 posts over seven months from a *portfolio* is what the winner actually did — and even that produced one hit and one 615-like failure.

**What this does NOT license:** running fake persona accounts. Erly's motion is a seeded-creator portfolio with no disclosure visible on any post checked (`isAd: false`, no `adAuthorization`, no #ad) — which is the 06-22 disclosure problem this lane has already ruled on. **Copy the format and the volume discipline; do not copy the account structure.** Alt. Ego's version of "more surfaces" is Kenneth's own face on more platforms and a genuinely disclosed creator program, not a farm of invented women.

---

## Where I'm uncertain

- **Reddit is BLOCKED, not zero.** The 09-14 route closed. Whether the alarm-app or self-development lane discusses this motion on Reddit is unknown and this brief asserts nothing about it. **Five of six runs blocked.** This is now the lane's standing capability hole and it will not be closed by trying the same two URLs again — it needs an authenticated clipping or an API credential.
- **"456 followers" is unfalsified, not disproven.** I could not reach a checkpoint at 2026-05-03. It is plausible the account held ~456 when the video posted and reached 1,669 by 05-28. **What is disproven is the date and the view count**, and a figure carried from a source that got two of three facts wrong should not be carried on the third.
- **No paid amplification was found, but absence is weak evidence.** All five posts carry `isAd: false` and no `adAuthorization` — so these could not have run as Spark Ads. That does **not** rule out off-platform paid seeding, TikTok Promote, or a creator-fund arrangement. The 0.77% share rate and the 42:1 share-to-comment ratio look organic. I would not bet the plan on it.
- **The May attribution is directional only.** The review-RSS histogram peaking in March is a 2% sample and reviews lag installs. A Sensor Tower / Appfigures download curve would settle whether 15.8M views moved installs; I have no access to one, and the two aggregator figures in circulation (50K+ Google Play, "250K+ downloads" from a search summary) disagree and are **not primary** — the 50K+ is Google Play's own string and is Android-only.
- **I could not enumerate Erly's full creator portfolio.** TikTok's `/discover/` pages return an SEO shell with no creator data, and `item_list` is signature-gated. Five persona accounts were found by **guessing the handle pattern** — there are almost certainly more, and the true base rate (hits per account seeded) could be far worse than 1-in-5. If it is 1-in-20, the "post more" conclusion gets much more expensive and Kenneth should know before committing.
- **What would reverse the recommendation:** if a second @biancawakesup-scale breakout lands on a *different* Erly account in the next 60 days, the draw is more repeatable than this data suggests and volume is cheaper than stated. Conversely, if @biancawakesup's daily posting stays at 800–7,000 through October — **it is already four months into that baseline** — the template is exhausted and even the volume argument weakens. Both are one `tiktok.com/embed/@handle` call to check, free, worth running monthly.
