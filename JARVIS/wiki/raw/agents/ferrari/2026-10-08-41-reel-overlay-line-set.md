---
agent: ferrari
query: "CREATE: overlay-line set for the 41 rendered reels (Erly rule), maybach 2026-09-28 #2"
date: 2026-10-08
revised: 2026-10-11
mode: create
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: 41-reel overlay-line set, one grievance stem, text-and-cover only, render-tested on all 41; all five platforms checked for owned account + format source
top_finding: "Stem \"I built this app and now I have to admit ___\" x 41: 13 reels ship with one ffmpeg pass, 6 need a re-render for failed card claims. New on 10-11: Reddit (PullPush archive) shows Erly's engine is a paid creator farm, 30+ creators at $300/mo base for 1 video/day on TikTok + IG + YT Shorts, and its winning persona runs ONE fixed caption on 10/10 recent TikToks and 48/48 visible YouTube Shorts (YT median 1,400 views, about 35% of the TikTok median). That's the case for a fixed stem plus a same-day YouTube cross-post. @altdotego exists only on Instagram (7 followers, 0 posts); X and Reddit have no account and are out of scope for this set."
ingest_diagnostic:
  successful_live: [instagram, tiktok, youtube_shorts]
  blocked_with_workaround: [x, reddit]
  fully_blocked: []
  by_platform:
    instagram: "native og:description via facebookexternalhit UA, HTTP 200. @altdotego 7/5/0 posts; @erly.app 3,499/39/10; refs @getfocustown, @msgtomo, @finchcare. Captions, comments, insights blocked (not needed for create)."
    tiktok: "native SSR __UNIVERSAL_DATA_FOR_REHYDRATION__ + /embed/@handle videoList, HTTP 200. @altdotego statusCode 10221 = no account. @biancawakesup, @ericawakesup, @focustown, @texttomo, @finchcare counts + dated views."
    youtube_shorts: "native channel page, HTTP 200/404. @altdotego and /shorts 404 (755 B) = no channel. @biancawakesup FOUND (Erly persona, joined 2026-02-05, 114 subs, 163 videos, 48 Shorts with view counts). Channel RSS feed 404, so no upload dates."
    x: "native x.com/altdotego = HTTP 404 'User Profile Not Found' shell, which gives no profile fields for real accounts either. Workaround api.fxtwitter.com: altdotego/altego/altegoapp 404 'User not found'; syndication timeline hasResults:false. Erly: @JakeGlacer 3 followers via fxtwitter; @erly_app 404."
    reddit: "native www.reddit.com .json = HTTP 403 'blocked by network security'; old.reddit search.json = 302 to /login/?reason=lor2; /user/altdotego/.rss = 404 empty Atom. Workaround: Arctic Shift author=altdotego {data:[]}; PullPush q=alt-ego.org 0 hits; PullPush 'erly alarm' 13 hits, 7 about the app (incl. the Erly creator-recruitment post)."
  notes: "All pulls 2026-10-11 from this box (curl). The 41-reel frame geometry and claim checks were measured on-box 2026-10-09 (ffmpeg 8.1.1) and not re-run; the reel corpus still counts 41 altego-* folders on 10-11. Safe zones come from official ad-spec pages. Reddit's native block is the same lor2 login wall the 09-17 run hit; the third-party archives close the gap for public posts only, at archived scores."
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-10-11T00:45:41, source: autoresearch_loop }
---
# 41-reel overlay-line set (Erly rule), render-tested, five-platform check

## TL;DR
Ship the stem *"I built this app and now I have to admit ___"* on the 13 READY reels, on Instagram first, with reel #5 leading, and cross-post the same file to a new YouTube Shorts channel the same day. Erly's own persona does exactly that: one caption on 48/48 Shorts and 10/10 recent TikToks. X and Reddit have no Alt. Ego account, and the format source doesn't use X at all, so both are out of scope for this set.

## Reference list (refreshed this run)
Pulled 2026-10-11 through native IG og tags and TikTok SSR/embed JSON. Every number below is first-hand from this box unless it says otherwise.
- **Still on, re-pulled:**
  - **Erly**, the format source for this rule. Details are in the platform blocks below. **Upgraded:** this run found a YouTube Shorts leg and a Reddit-sourced cost model. The 09-17 decode recorded YouTube as absent, but the channel joined 2026-02-05, so that run missed it rather than it being new.
  - **Finch** (decoded 07-28). TikTok @finchcare has **481,644 followers / 2,252 videos / 12,899,240 likes**, up from ~477K in the 07-28 brief. It posted 8 times from 09-28 to 10-09 at **1,116â€“13,300 views** (embed, dated). IG @finchcare shows **641K / 0 following / 2,255 posts**. The 07-28 brief had 498K. I can't explain a +143K gap from two reads, so treat it as unverified. Finch stays on the list as the only reference still posting near-daily.
  - **Focustown** (decoded 09-29). IG @getfocustown is at **3,771 / 4 / 7 posts**, up from 3,396 / 7 posts on 09-29: +375 followers in 12 days with zero new posts. TikTok @focustown shows 239 followers / 37 videos / 884 likes, with the latest embed post on **2025-02-01**. I didn't confirm that handle is the company's. Focustown stays because the 09-29 creator-farm read is the same engine as Erly's, which this run confirmed with a primary recruitment post (below).
  - **Tomo** (decoded 08-31). IG @msgtomo is at **15K / 129 / 14 posts** (og rounds), up from 13.1K / 127 on 08-31. TikTok @texttomo has **1,971 followers / 1 video / 79,643 likes**, against 1,966 on 08-31. That's flat, with one video. **On watch for drop:** the owned short-form is dormant, and growth is coming from IG without posts.
- **Added:** none as companies. **Candidate, not added:** *Wayk*. u/collegeappdeveloper (r/InstagramMarketing, 2026-05-10, via PullPush) names it as running the same "crashing out" alarm format. I didn't verify any Wayk handle this run, so it isn't listed.
- **Dropped / held off:** MANDEM stays closed (09-25: no funnel). The agent-file baseline (Cluely, Granola, Linear, Vercel, Cursor, Lovable, Replit, Perplexity, Friend, Limitless, Tana, Notion, Arc, Raycast, Cal AI, AirChat) wasn't re-checked and stays off this list. None of them is a format source for a faceless, text-led identity reel, and this create run is scoped to the 41 rendered reels.

## Live check: all five platforms (2026-10-11)

| Platform | Alt. Ego owned (@altdotego) | Erly (format source) | Native fetch | Workaround used |
|---|---|---|---|---|
| Instagram | **exists: 7 followers / 5 following / 0 posts** | @erly.app 3,499 / 39 / 10 posts | og tags OK | none needed |
| TikTok | **no account** (statusCode 10221) | @biancawakesup 2,468 / 161 videos; @ericawakesup 42 / 50 | SSR + embed OK | none needed |
| YouTube Shorts | **no channel** (HTTP 404) | **@biancawakesup: 114 subs / 163 videos** | channel page OK | RSS 404, so no dates |
| X | **no account** | @JakeGlacer (likely founder) 3 followers, dormant | 404 shell only | api.fxtwitter.com, syndication |
| Reddit | **no account or posts found** | 7 archived posts about the app | 403 / login wall | PullPush, Arctic Shift |

### Instagram
- **Accessed:** og:description via the `facebookexternalhit/1.1` UA.
  - `instagram.com/altdotego/`: HTTP 200, 976,982 B, **7 Followers, 5 Following, 0 Posts**. That's unchanged since the 07-30 baseline, so none of the 41 has posted.
  - `instagram.com/erly.app/`: HTTP 200, 959,180 B, **3,499 / 39 / 10 posts**, up from 3,367 / 10 on 09-17. That's **+132 followers in 24 days with zero posts**, so Erly's IG growth is spillover, not a channel.
- **Blocked:** captions, comments, insights, Reels plays. None of these is needed to write overlay lines.
- **Safe zone:** top 14% (â‰ˆ269 px at 1080Ã—1920), bottom 35% (672 px), 6% per side (â‰ˆ65 px). Source: Meta Ads Guide, Instagram Reels (facebook.com/business/ads-guide/update/video/instagram-reels), specced at 1440Ã—2560 and converted to pixels.

### TikTok
- **Owned:** `tiktok.com/@altdotego` returned HTTP 200 (369,533 B) with `webapp.user-detail.statusCode = 10221` and no userInfo. A real account returns 0. **No account exists at that handle.**
- **Erly, @biancawakesup** (the 15.8M persona). SSR stats: **2,468 followers / 23 following / 161 videos / 2.0M likes**. The stats object rounds likes; the exact 10-09 read was 2,019,131. Videos went from 160 to 161 since 10-09.
  - Embed videoList, dated from the video id (UTC). Pinned: 05-03 **15.8M**, 05-06 3.4M, 04-29 915.4K.
  - Last 10: 10-10 **8,356** Â· 10-05 3,902 Â· 10-03 3,988 Â· 10-02 5,024 Â· 10-02 748 Â· 10-01 698 Â· 09-29 7,353 Â· 09-29 1,394 Â· 09-28 **9,261** Â· 09-26 728. **Median 3,945.** That's 10 posts in 15 days.
  - **All 10 carry the identical caption** "Erly is the only alarm that actually wakes me up #foryou #waâ€¦".
- **Erly, @ericawakesup:** 42 followers / 50 videos / 2,184 likes. Last 10 (10-01 to 10-11): 747, 514, **8,516**, 409, 1,066, 269, 244, 340, 1,354, 1,472. **Median 631.** Unlike bianca, erica **rotates the wording** ("â€¦gets me UP", "The only alarm getting me up is the Erly alarm", "The early alarm is the only thing getting me up"). Fixed caption at 3,945 against rotated at 631 is a 6Ã— gap, but bianca has 59Ã— the followers, so this n=2 comparison is confounded and not evidence on its own.
- **Safe zone:** top 240 px, bottom 660 px, 120 px side margins, and a 180 px right action rail over the bottom 1,080 px. Source: TikTok's In-Feed overlay (`In-Feed/Feed.png`, 720Ã—1280 scaled Ã—1.5), linked from ads.tiktok.com/help/article/tiktok-auction-in-feed-ads.

### YouTube Shorts
- **Owned:** `youtube.com/@altdotego` and `/@altdotego/shorts` both return **HTTP 404 (755 B)**. No channel exists. A 404 is an answer, not a block.
- **Erly, new this run:** `youtube.com/@biancawakesup/shorts` returned HTTP 200 (1,232,665 B).
  - Channel `UCU4s1gNTaqO1OmgryYRdeDA`, display name **"biancaaaa"**, description **"No more snoozing / Search "Erly" in the App store"**.
  - The /about page (HTTP 200) shows **114 subscribers, 163 videos, joined Feb 5, 2026**. That's 163 YouTube videos against 161 TikToks, so the persona **mirrors essentially every post to Shorts**.
  - Shorts tab, first 48 loaded: **48/48 captioned "Erly is the only alarm that actually wakes me up"**, plus 3â€“4 of #alarm #alarmclock #wakeup #alarmnotworking (#alarmapp once).
  - Views: **median 1,400, max 9,200, min 7**. 40 of 48 are â‰¥1,000, and the 48 total **76,124**. YouTube rounds these to 2 significant figures.
- **Blocked:** upload dates. The channel RSS (`feeds/videos.xml?channel_id=â€¦`) returned 404, so I can't pair a Short with its TikTok twin. I also can't tell whether the 8 Shorts under 200 views are fresh uploads or duds.
- **Read:** the same creative pulls a **YouTube median of about 35% of the TikTok median** (1,400 vs 3,945, different windows). It's a second lottery ticket at zero extra production cost.
- **Checked absent:** `@ericawakesup` and `@erlyapp` on YouTube both 404.
- **Safe zone:** top 288 px, bottom 672 px, 48 px left, 192 px right (safe box 840Ã—960). Source: Google Ads video specs (support.google.com/google-ads/answer/13547298) and its vertical overlay template, with pixels measured.

### X
- **Owned:**
  - `x.com/altdotego` returned **HTTP 404** with title "User Profile Not Found - X | 404 Error" (37,679 B).
  - Workaround `api.fxtwitter.com/altdotego` returned **{"code":404,"message":"User not found"}**. `syndication.twitter.com/srv/timeline-profile/screen-name/altdotego` returned HTTP 200 with `hasResults:false`.
  - `@altego` and `@altegoapp` both return fxtwitter 404. fxtwitter can't distinguish "never registered" from "suspended", so treat them as unconfirmed availability, not as handles to claim.
  - **No Alt. Ego X account exists.**
- **Erly:**
  - `@JakeGlacer` (fxtwitter): **3 followers / 1 following / 4 tweets / 1 media, joined 2018-06-29, no bio**. It matches the iOS bundle id `com.jakeglacer.Erly` (09-17), so it's plausibly the founder, and it's dormant.
  - `@erly_app` 404s. `x.com/erlyapp` is a different company (09-17).
  - Erly's own recruitment post lists only TikTok, IG and YT Shorts (Reddit, below). **The format source doesn't use X.**
- **Blocked:** native timelines, both owned and Erly. The fxtwitter mirror returns profile fields only.
- **For this set: out of scope.** There's no account, the format source doesn't use X, and X is text-first. The 41 lines would stand as a text-only X series at zero production cost, but only if Kenneth opens a handle. That's not in maybach's posting plan.

### Reddit
- **Native (blocked):**
  - `www.reddit.com/user/altdotego/about.json` and `/r/altego/about.json` both return **HTTP 403 "blocked by network security"** (189,908 B).
  - `old.reddit.com/search.json?q=alt-ego.org` returns **302 â†’ /login/?reason=lor2**, the same wall as 09-17.
  - `www.reddit.com/user/altdotego/.rss` returns **HTTP 404** with an empty Atom shell (481 B), which suggests no such user. That's one signal, not proof.
- **Workarounds:**
  - **Arctic Shift** (`arctic-shift.photon-reddit.com/api/posts/search?author=altdotego`) returns **{"data":[]}**: no archived posts.
  - **PullPush** (`api.pullpush.io/reddit/search/submission/?q=alt-ego.org`) returns **0 hits**. PullPush parsed the domain as the regex `'alt' 'ego.org'`, so this is a weak test.
  - Arctic Shift subreddit search finds **r/AltEgo: 1 subscriber, created 2024-06-01** (created_utc 1717267958). That's two years before Alt. Ego's build. The owner is unknown, and it isn't a channel.
- **Erly via PullPush ("erly alarm", 13 hits; 7 are about the app, 6 are "properly"/"early"-type false matches).** Scores are as archived, not live.
  1. **u/ugcmika, r/BrandsCreators 2026-08-30, and r/UGCForTech 2026-08-29** (score 1, 0 comments each), recruiting creators for Erly:
     - Ask: *"retainer opportunity for an alarm app, Erly. I'm the Outreach Coordinator, and we currently have 30+ creators on the team. It's $300/month base + up to $1k in bonuses! The campaign is 1 video per day, for 30 days, posted on TikTok, Instagram, and YouTube shorts."*
     - Format: *"a simple face + demo showing the app, NO talking heads! I'm able to bulk over a week's worth in a hour!"*
     - Requirement: two filming devices, and creators must be in the US or Canada.
  2. **u/collegeappdeveloper, r/InstagramMarketing 2026-05-10**, "The top 10 formats on Instagram for UGC this week", format #1:
     - *"The 'Crashing Out' Alarm Clock Takeoverâ€¦ (Erly, Wayk)â€¦ What REALLY makes it work is the EXTREMELY loud sound in the first 2 seconds, + â€¦ very out of pocket CTAs."*
     - The author claims "1 billion+ views on Instagram Reels". That claim is unaudited, and the post links lightreel.ai, the vendor the 09-17 run already flagged as a commercial source.
  3. **u/Wild_Instruction152, 2026-07-26**, the same organic-looking user mention ("I've been using this app called erlyâ€¦") cross-posted to r/Christianity, r/Bible, r/TrueChristian, r/adventist and r/SeventhDayAdventism (0â€“2 comments each). Five identical posts in one day is a seeding pattern, but I can't prove it from the archive.
  4. **u/TillSuperb1173, r/ProductivityApps 2026-09-29**, a competitor (ScreenFuel) naming Erly as the activity-alarm category reference.
- **This closes the lane's standing Reddit hole for public posts.** It's been blocked or empty on five of six runs through 09-17. The route is the PullPush and Arctic Shift archives, not reddit.com. Comments and live scores are still unreachable.
- **For this set: out of scope.** Alt. Ego has no Reddit account, so there's no karma history, and low-karma posts get filtered in most subs. The stem *"I built this app and now I have to admit ___"* is the one frame Reddit's anti-marketing immune system tolerates ("I built thisâ€¦"). It's the natural opener for a future text self-post, but no subreddit's rules were checked this run.

## Decoded: the engine behind the Erly rule (new evidence, 2026-10-11)
- **Loop, in cause-and-effect order:**
  1. Erly pays **30+ creators** **$300/mo base** (up to $1K bonus) for **1 face+demo video/day Ã— 30 days**, posted to **TikTok + IG + YT Shorts** (u/ugcmika, 08-29/08-30).
  2. My arithmetic on the post's own figures: that's **$10/video at base**, up to $43/video with the full bonus, and **â‰¥900 videos/month per platform, â‰¥2,700 placements/month, â‰¥$9,000/month base payroll**. Whether all 30 creators are active is unknown.
  3. Every placement is one draw in an engagement-weighted feed. The draws are heavy-tailed: one persona produced **915.4K â†’ 15.8M â†’ 3.4M in eight days (04-29 to 05-06)**, then fell back to a **698â€“9,261 baseline**.
  4. The bio CTA is **"Search 'Erly' on the App Store"** on TikTok and YouTube alike. It converts attention into **store search, not follows**: bianca has 2,468 followers on 2.0M likes, about 1 follower per 810 likes.
  5. Installs fund the next month of creators.
- **Metric being optimized:** App Store search, then installs. The owned brand accounts aren't the channel: @erly.app has 10 IG posts and grew +132 with zero posts.
- **Hook (taxonomy):**
  - Erly runs a **pattern interrupt** (a deafening alarm in the first 2 s, per u/collegeappdeveloper) carried by a **testimonial line** ("the only alarm that actually wakes me up").
  - Ours is a **mistake/confession hook** with an identity payload, delivered as silent on-screen text with no audio interrupt.
- **What transfers to the 41:**
  1. **One fixed line on every post.** Bianca runs a single caption on 10/10 recent TikToks and 48/48 visible Shorts. That's the strongest primary evidence the lane has produced for a fixed stem, and it's why this set uses one stem rather than 41 ideas.
  2. **Mirror every post to YouTube Shorts.** That's 163 YT vs 161 TikTok for bianca, and YouTube returns about 35% of the TikTok median at zero extra production cost.
- **What doesn't transfer:**
  - **Account multiplicity.** Alt. Ego has one account and 0 posts, not 30+ paid personas. That's one ticket a day, not thirty.
  - So the 41 can't forecast reach off Erly's outlier. The metric below is relative to Alt. Ego's own baseline.
- **Spec map:**
  - Fixed stem: **in spec, not built.** It's this set; the overlay pass hasn't run.
  - Same-day YT cross-post: **new.** It isn't in maybach's posting plan, and there's no channel yet.
  - Paid creator farm: **new, and deliberately not proposed.** There's no budget line, and it conflicts with the founder-led voice.

## Concepts (create mode)

One stem ships, because the series only works if the same opening words repeat on every post (Erly evidence above). All three concepts are **video**: the existing 41 reels, each with one static overlay held for the full runtime. **Production path: zero generated frames.** FLUX.1-schnell and LTX-Video aren't used, because maybach's 09-28 spec is "text-and-cover only, no regeneration". The only step is one on-box ffmpeg drawtext pass per reel. Every shot is the existing render. There are no founder-captured shots, and nothing new to generate.

### Concept 1: "Nobody warned me" (top / curiosity)
- **Stem:** *"Nobody warned me self-improvement meant admitting ___"*
- **Rejected.** The grievance targets the genre, not the product. Erly's line names the product ("Erly is the only alarmâ€¦"); this one names nobody.

### Concept 2: "I built this app and now I have to admit" (mid / identity), **PICKED**
- **Platforms:**
  - **Instagram Reels**: the primary surface, and the only account that exists.
  - **YouTube Shorts**: same file, same day, once a channel exists. All 41 run 14.5â€“33.0s, inside even the original 60s Shorts cap, so length is no gate.
  - **TikTok**: claim @altdotego first. Its safe-zone geometry is already cleared.
  - **X / Reddit**: out of scope (see above).
- **Funnel stage:** mid (identity). It feeds the top through sends.
- **Hook (first 7 words / first frame):** *"I built this app and now Iâ€¦"*, white Arial Bold 46 px with a 6 px black stroke, at x=120, y=300.
  - It wraps at 32 characters into exactly 3 lines on all 41. Line 1 is always "I built this app and now I have" and line 2 opens "to admitâ€¦".
  - Lines run 15â€“22 words, which meets golden-recipe rule #1, "15+ words": 6.17x, n=9/6 accounts, P 0.988 (`os/altego/showcase-lab/GOLDEN-STRATEGY.md`).
- **Shot list:** unchanged render. The overlay holds from 0.0s to the end and sits above the baked hook card, which starts at yâ‰¥575 on frame 1.
  - **25 of 41** baked hooks are negation-led (regex `n't|never|lying|no|stop`), and **les-00004 [MKT]** says contrarian openers lose: 0.29x vs 2.36x, n=13/7 accounts, P 0.946. The overlay makes the first thing read a confession instead of a contrarian claim. That's reasoning, not a measured result.
  - The line also fits **les-00003 [MKT]**, which favors a caption-style line over frame 1 in product reels: 3.95x vs 1.93x, n=7/5 accounts, P 0.977.
- **Caption:** keep each reel's existing `spec.json` caption. The one fix is #7 (the Brown claim, C1 below), and that reel is held anyway.
- **CTA:** unchanged. Every outro already carries the 09-05 send-first line ("Send this to the one whoâ€¦").
- **Production path (free, on-box, geometry tested 10-09).** One pass per reel, writing next to the source and never overwriting `reel.mp4`:
  ```
  ffmpeg -i reel.mp4 -vf "drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':textfile='overlay.txt':fontsize=46:fontcolor=white:borderw=6:bordercolor=black:line_spacing=8:x=120:y=300" -c:v libx264 -crf 18 -preset medium -c:a copy reel-overlay.mp4
  ffmpeg -i cover.jpg -vf "<same drawtext>" -q:v 2 cover-overlay.jpg
  ```
  - **Geometry:**
    - `cover.jpg` is 1080Ã—1920.
    - The rendered box spans **y=300 to 454â€“463 px** on all 41. That's 12 px under YouTube's 288 px top band, the strictest of the three.
    - The widest line is 756 px, so the right edge lands at 876 px. That clears TikTok's 960 px and YouTube's 888 px right limits, and TikTok's 120 px left margin.
  - **Windows gotcha, measured:** `overlay.txt` must use **LF** line endings. With CRLF the line pitch doubles, the box bottom moves from 463 to **585 px**, and 17 reels collide.
  - **Known wordmark issue:** the baked "ALT. EGO." wordmark sits at about y=145â€“160 px, inside all three platforms' top bands, so platform UI covers it in-feed. Fix it on the next render; it doesn't block this set.
- **Metric it should move:** sends per reach (see Connect).

### Concept 3: "Took my own test" (bottom / action)
- **Stem:** *"Took my own test. Now I have to admit ___"*
- **Use:** only on the Astra/reveal reels, since about 25 of the 41 aren't reveal reels. Keep it as an IG Story-sticker line, not the feed stem.

## The set: 41 lines, render-tested (measured 2026-10-09, carried unchanged)

**Method:**
- Each reel was decoded at 2 fps and quarter resolution. For every reel I logged the highest row below the wordmark holding **white/grey card text** (R,G,B>150, â‰¥4 px) or a **purple index label/accent** (B>170 and Bâˆ’G>60, â‰¥2 px), across the whole runtime.
- Clearance = that row minus the overlay's bottom edge. "â‰¥ +16" counts as clear.
- A 0.25-scale contact sheet of all 41 at their worst frame confirmed the text collisions.
- Maybach's 10-04 directive (`areas/alt-ego/maybach/directives.md:13`) still requires full-size QA by pagani. A contact sheet isn't QA.

**Status key:**
- **READY:** ffmpeg pass, clear, no checkable claim in the cards.
- **READY, unchecked #:** clear, but a card carries a number I didn't verify.
- **LABEL:** the overlay crosses a purple "01/02/03" label or accent mid-reel. Cosmetic, and Kenneth's call.
- **RE-RENDER (text):** white card text sits inside the overlay box.
- **RE-RENDER (claim Cn):** a baked card claim failed its source check (C1â€“C3 below).

| # | Reel (`areas/reels/queue/altego-â€¦`) | "â€¦now I have to admit ___" | Top px: text / text-or-label | Clearance | Runtime | Status |
|---|---|---|---|---|---|---|
| 1 | 4-requirements-for-real-personal-growth | every app I paid for hit 2 of 4. | 640 / 576 | +186 / +122 | 23.7s | READY, unchecked # |
| 2 | 40-hours-that-s-what-the | I never put real hours into changing. | 672 / 572 | +209 / +109 | 14.5s | RE-RENDER (claim C3) |
| 3 | 80-of-adults-stop-developing-the | I'd mistaken plateauing for being finished. | 636 / 576 | +173 / +113 | 32.0s | RE-RENDER (claim C2) |
| 4 | a-quiz-doesn-t-build-you | no quiz I ever took changed me. | 684 / 604 | +221 / +141 | 27.5s | READY, unchecked # |
| 5 | accountability-from-people-who-won-t | my friends were too nice to tell me the truth. | 696 / 632 | +242 / +178 | 17.6s | READY |
| 6 | ai-builds-your-curriculum-from-your | my reading list was random for years. | 416 / 340 | -47 / -123 | 28.1s | RE-RENDER (text) |
| 7 | ai-does-the-work-you-get | AI was doing my thinking and I got weaker. | 508 / 432 | +45 / -31 | 27.1s | RE-RENDER (claim C1) |
| 8 | ai-made-effort-cheap-development-isn | my effort stopped proving anything. | 564 / 476 | +101 / +13 | 28.8s | LABEL |
| 9 | books-don-t-build-you-a | saving articles was never learning. | 696 / 632 | +233 / +169 | 17.9s | READY, unchecked # |
| 10 | brotherhood-builds-your-inner-circle-by | my inner circle was built on proximity, not fit. | 508 / 424 | +45 / -39 | 25.9s | LABEL |
| 11 | chatgpt-can-t-develop-you-here | I was asking ChatGPT for something it can't do. | 636 / 560 | +173 / +97 | 30.1s | READY, unchecked # |
| 12 | every-identity-app-made-the-same | I was imitating better models, not becoming me. | 672 / 632 | +209 / +169 | 27.5s | READY |
| 13 | every-self-help-app-is-lying | I bought horizontal growth sold as transformation. | 696 / 628 | +233 / +165 | 24.3s | RE-RENDER (claim C3) |
| 14 | most-people-never-find-their-matched | I never met the people actually built like me. | 464 / 376 | +1 / -87 | 25.6s | RE-RENDER (text) |
| 15 | most-self-development-has-no-destination | my self-improvement had no destination. | 640 / 576 | +186 / +122 | 26.8s | READY, unchecked # |
| 16 | most-self-help-is-horizontal-growth | every new skill left my mind exactly the same. | 696 / 632 | +233 / +169 | 18.2s | RE-RENDER (claim C3) |
| 17 | self-knowledge-isn-t-journaling-it | journaling never told me who I am. | 660 / 580 | +206 / +126 | 31.1s | READY |
| 18 | society-built-you-to-stop-at | I stopped at the stage school trained me for. | 512 / 432 | +58 / -22 | 27.3s | RE-RENDER (claim C2) |
| 19 | the-first-thing-alt-ego-does | I was taking quizzes when I needed an initiation. | 672 / 632 | +218 / +178 | 22.0s | READY |
| 20 | the-life-you-re-building-is | the life I was building was someone else's. | 672 / 632 | +218 / +178 | 22.5s | READY |
| 21 | the-reveal-no-personality-test-can | my personality test only repeated what I told it. | 604 / 524 | +141 / +61 | 26.6s | READY |
| 22 | there-are-people-built-exactly-like | I never looked for the people built like me. | 696 / 632 | +233 / +169 | 20.2s | READY |
| 23 | this-is-what-your-identity-reveal | what I call myself isn't what my answers show. | 556 / 468 | +93 / +5 | 24.9s | LABEL |
| 24 | this-isn-t-onboarding-it-s | a preferences screen never knew me. | 468 / 384 | +14 / -70 | 27.3s | RE-RENDER (text) |
| 25 | three-worlds-one-brain-four-graphs | what I knew never showed up in what I did. | 416 / 340 | -47 / -123 | 27.3s | RE-RENDER (text) |
| 26 | three-worlds-one-brain-no-app | my apps never talked to each other. | 516 / 432 | +62 / -22 | 24.7s | LABEL |
| 27 | type-is-stable-your-stage-isn | I kept reading my type when my stage was the problem. | 512 / 432 | +49 / -31 | 29.0s | LABEL, unchecked # |
| 28 | what-would-your-full-potential-look | I'd never seen where my gaps actually are. | 696 / 632 | +233 / +169 | 17.0s | READY |
| 29 | what-you-think-you-are-what | my self-report and my data don't agree. | 684 / 604 | +221 / +141 | 28.1s | READY, unchecked # |
| 30 | you-can-fake-being-dumb-you | I can't fake being further along than I am. | 636 / 560 | +173 / +97 | 29.4s | READY, unchecked # |
| 31 | you-can-t-fake-a-higher | the sentence test saw through how I wanted to look. | 556 / 380 | +93 / -83 | 25.6s | LABEL |
| 32 | you-don-t-know-yourself-your | my calendar knows my priorities better than I do. | 696 / 624 | +233 / +161 | 18.0s | READY |
| 33 | you-optimized-for-someone-else-s | I got better at someone else's blueprint. | 660 / 580 | +197 / +117 | 33.0s | READY |
| 34 | your-brotherhood-isn-t-a-group | I was posting content instead of proof. | 696 / 632 | +233 / +169 | 30.4s | READY |
| 35 | your-calendar-doesn-t-know-who (37ce27) | I scheduled around tasks, never around who I am. | 572 / 476 | +110 / +14 | 23.0s | LABEL |
| 36 | your-calendar-doesn-t-know-who (5d561a) | some of my commitments are renting my time. | 480 / 384 | +17 / -79 | 27.3s | LABEL |
| 37 | your-identity-is-computed-not-guessed | every label I'd been given was a guess. | 696 / 632 | +233 / +169 | 19.6s | READY |
| 38 | your-identity-isn-t-guessed-it | my last personality result was a chatbot guessing. | 560 / 472 | +97 / +9 | 25.6s | LABEL |
| 39 | your-old-self-doesn-t-leave | getting better felt like losing something first. | 512 / 432 | +49 / -31 | 26.9s | LABEL |
| 40 | your-personality-type-is-fixed-your | knowing my type never moved my stage. | 660 / 584 | +197 / +121 | 32.8s | READY |
| 41 | your-reading-list-has-no-architecture | nothing I read ever added up to anything. | 508 / 432 | +45 / -31 | 26.1s | LABEL |

**Totals:** READY 13 Â· READY with an unchecked number 7 Â· LABEL 11 Â· RE-RENDER for text 4 Â· RE-RENDER for a claim 6.

**Encoding:** all 41 `spec.json` files are clean UTF-8 (101 em-dash sequences, 0 U+FFFD, 0 double-encoded). The 10-08 "mojibake" flag was a cp1252 console artifact.

### Claim checks behind the six RE-RENDER (claim) rows
- **C1, Brown (#7).** The card says *"At Brown, 86 students got an AI-available take-home. Same exam in-person, no tools, average dropped from 96 to 48."*
  - Supported: Roberto Serrano's ECON 1170 take-home midterm (2026-03-05) had 86 takers who averaged 96, with 40 perfect scores (Fortune 2026-06-29, fortune.com/2026/06/29/roberto-serrano-brown-university-massacre-ai-cheating; Inside Higher Ed 2026-07-08, insidehighered.com/node/213911; TNW).
  - Not supported: the ~48 (IHE: **48.6**) was the **in-person final, a different exam**, sat by **59 students**. 18 dropped and 9 skipped; Fortune reports "27 dropped", of whom 22 had perfect midterms. "Same exam" and "86" are both wrong.
  - Corrected card: *"At Brown, 86 students took an AI-available take-home midterm and averaged 96. When the final went in-person with no tools, the 59 who sat it averaged 48."*
  - Two more caveats: the cheating is Serrano's allegation with no ruling, and the Ars Technica URL on `JARVIS/wiki/pages/sources/2026-07-08-brown-ai-cheating-in-person-final.md` didn't turn up in two searches.
- **C2, "80% stop developing" (#3, #18).**
  - Daniels et al. 2018, citing Cook-Greuter, puts US adults at ~10% preconventional, **~80% conventional** and ~10% postconventional (PMC6208876).
  - Rooke & Torbert ("Seven Transformations of Leadership", HBR Apr 2005; 6,000+ managers; read via the people-shift.com summary and management-issues.com 2005-04-22) give Opportunist 5 / Diplomat 12 / Expert 38 / Achiever 30 / Individualist 10 / Strategist 4 / Alchemist 1.
  - Verdict: "~80% *measure at* conventional stages" holds. "**Stop** developing" overstates a one-time snapshot, and "the Achiever is the ceiling" is contradicted by the 15% who score above it.
- **C3, the 40-hour floor (#2, #13, #16).** The paper is Daniels et al. 2018, *J Adult Dev* 25(4):229â€“241, doi 10.1007/s10804-018-9289-x. The problems:
  - The sample is **n=122**, not the 123 printed on #2.
  - Only the 45â€“50 h group (n=73) showed a significant gain. The difference between it and the 10â€“20 h group was **not significant** (F(1,120)=1.32, p=.25), and there was no control group.
  - So "40 hours minimum" (#2, #16) and "sub-20h produces zero advancement" (#13) claim more than the authors tested.

**Unchecked numbers in 8 reels** (Kenneth's call, or a check next run):
- #1 and #4: the "2 of 4" framing.
- #9: 47 articles.
- #11: "Manners et al. (2004), replicated in Daniels et al. (2018)". Daniels exists; "replicated" wasn't checked.
- #15: 99% of apps.
- #27: personality "barely changes after 25".
- #29: "82% of meetings produce no decision", which has no source in the spec.
- #30: "14,000+ scored protocols".

### Posting order for Midas (IG now, YT Shorts the same day once the channel exists)

| Slot | Reel | World | Runtime | Top room (incl. labels) | Why this slot |
|---|---|---|---|---|---|
| 1 | **#5** accountability-from-people-who-won-t | Brotherhood | 17.6s | +178 px | Most top room of all 41, no research claim in the cards, and Brotherhood is maybach's under-covered world (09-13) |
| 2 | #28 what-would-your-full-potential-look | Higher-Self | 17.0s | +169 px | Shortest READY reel, closest to les-00001's â‰¤15s |
| 3 | #32 you-don-t-know-yourself-your | Astra | 18.0s | +161 px | Rotates the world |
| 4 | #37 your-identity-is-computed-not-guessed | Astra | 19.6s | +169 px | No checkable claim |
| 5 | #22 there-are-people-built-exactly-like | Brotherhood | 20.2s | +169 px | Closes the baseline window (posts 1â€“5) |
| 6â€“12 | #12, #17, #19, #20, #21, #33, #34, #40 (pick 7) | mixed | 22.0â€“33.0s | +61 to +178 px | Test window, judged against posts 1â€“5 |

#7 is no longer the lead. The 10-08 version picked it for "the Brown proof", and that's the card that fails C1.

## Connect to Alt. Ego
- **Funnel stage served:** mid (identity), feeding top-of-funnel through sends.
- **Loop fed:** acquisition, as a single-account send loop rather than Erly's multi-account lottery. The cause-and-effect chain:
  1. The overlay gives a confession worth forwarding.
  2. The baked outro asks for the send.
  3. Each send puts the reel in front of a non-follower.
  4. A profile visit leads to `alt-ego.org/app`.
- **Metric it should move:** **sends per reach** on @altdotego (north star: Instagram reach). There's no absolute target, because the account has **0 posts as of 2026-10-11**.
  - **Decision rule:** take the median sends/reach of posts 1â€“5 as the baseline. If the median of posts 6â€“12 doesn't beat it, retire the stem and test a second-person identity stem ("you are X", **les-00002 [MKT]**: 7.88x vs 2.12x, n=14/8 accounts, P 0.999) on the next 7.
  - Our own [GT] posts overrule every borrowed lesson the moment they exist.
- **Secondary metric (once YouTube exists):** YT Shorts views Ã· IG reach for the same reel, post by post. Erly's benchmark is YouTube at about 35% of TikTok (n=1 persona, rounded counts, unpaired windows), so treat it as a sanity floor, not a target.

## Where I'm uncertain
- **Truth gate (hard).** All 41 lines are first-person claims by Kenneth, so he strikes or rewrites anything that isn't his experience before it posts. Check these first:
  - #5 (friends too nice)
  - #1 ("every app I paid for")
  - #31 (implies he took the sentence-stem test)
  - #29 (implies he has data contradicting his self-report)
  - #38 ("chatbot guessing")
- **Stem vs les-00002.** The ledger's strongest hook lesson is a *second-person* identity hook. This stem is a *first-person founder confession*, which isn't a cell any lab measured. The fixed-line evidence (Erly) supports repetition, not this wording. The decision rule above is how the wording gets tested.
- **Duration conflicts with les-00001** (â‰¤15s on brand accounts: 3.34x, n=21/9 accounts, P 0.990).
  - Only #2 (14.5s, held under C3) is under 15s. The median is 26.6s and the range 14.5â€“33.0s.
  - On #7, 3 cards Ã— 3s = 9s of a 27.1s runtime, so cutting `secondsPerCard` alone can't get under 15s. A â‰¤15s variant means re-templating. I'm flagging it, not resolving it.
- **What LABEL means.** The purple detector (B>170, Bâˆ’G>60) can't tell an index label from purple background imagery. Some of the 11 LABEL rows may only overlap imagery, which is harmless under a 6 px stroke.
- **Measurements are two days old.** The geometry and claim checks are from 10-09 and weren't re-run on 10-11. The corpus still holds 41 `altego-*` folders, but I didn't diff the files.
- **Platform data limits:**
  - YouTube view counts are rounded to 2 significant figures, and the channel RSS 404 means no upload dates.
  - PullPush scores are archived snapshots.
  - fxtwitter can't separate "unregistered" from "suspended".
  - The PullPush `alt-ego.org` query degraded to a regex, so "0 Reddit mentions" is weak evidence.
  - Erly's Instagram persona leg (the recruitment post says IG too) wasn't located. 09-17 found @biancawakesup absent on IG at 7 handle variants, and I didn't re-check.
- **Safe zones** come from ad specs; no platform publishes an organic Reels/Shorts zone. The bottom band was spot-checked on only #3 and #7, where the lowest card or outro text ends around yâ‰ˆ1,125, above the 1,248 px line.
- **The decision is still open.** grep of `runtime/agent-replies/` for "option 3" returned 0 files on 10-11. Per maybach 10-04 (`areas/alt-ego/maybach/directives.md:9`), this is backlog prep for Option 3, not a launch item. Nothing posts, and opening a YouTube or TikTok account is Kenneth's call.

