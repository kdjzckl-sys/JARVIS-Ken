---
agent: ferrari
query: Co-Star social decode — birth-chart category distribution (what job a top post gives the viewer, whether a chart/placement screenshot travels as the share artifact, which formats carry)
date: 2026-11-09
mode: analyze
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Co-Star (astrology app) — official + category accounts
top_finding: "On social, Co-Star's chart doesn't travel. The sign does. 0/30 recent TikTok captions mention a chart or placement, the two breakouts are sign-level culture crossovers (#fragrancetiktok at 29.1x and 12.4x median, shares ~1.4% of views), and the one placement post scored 1.00x. The account has been dark since 2025-08-06."
steer: maybach 2026-11-01 (re-queued by PRISM 2026-11-05 after a no-brief death)
feeds: os/altego/competitor-reels-lab/BRAND-FROM-GROUND.md (shadow-roll-call thesis) — not a new concept
bounds_honoured: "last 30 posts, counts from metadata only, no download; one attempt per platform; no new scripts; brief skeleton written before research"
ingest_diagnostic:
  successful_live: [tiktok]          # lab tt_probe.py (SSR profile) + pinned yt-dlp.exe metadata (30 posts)
  blocked_with_workaround: [instagram, x]   # IG: search snippets + case studies; X: case studies only
  fully_blocked: [reddit]            # 403 on logged-out search.json, not retried
  notes: "YouTube is not walled: @costarastrology resolves with no Shorts or Videos tab, so it is a non-channel. IG (the larger account, ~1.3M undated) is the main gap."
---

# Co-Star — how a birth chart travels on social

## TL;DR
On social, Co-Star's chart doesn't travel. The sign does. On TikTok (@costarastrology, 351K followers), 0 of the last 30 captions mention a chart or placement. The breakouts are sign-level culture crossovers that people *send*: #fragrancetiktok at 29.1× and 12.4× median, shares ~1.4% of views. The one placement-level post scored 1.00×. The account has also posted nothing since 2025-08-06. Comparing charts happens inside the app instead: the friends list shows each friend's big three, and comparing with a non-member reportedly costs $2.99. That backs the shadow-roll-call split: social carries the 12-bucket identity, and the app carries the personal read.

## Reference list (refreshed this run)
- **Still on:** carried unchanged from the 11-03 list: Imprint, Status, Dimensional, Finch, The Pattern, Tomo, Yope, Erly, Instinct, Friend. **Not re-checked this run**, because the steer bounded it to one account.
- **Added:** none. Co-Star **does not qualify** for a list of what is breaking out *right now*: its newest TikTok is 15 months old.
- **Dropped:** none. Nothing was re-checked, so there is no evidence to drop on.

## Live ingest (analyze mode only)

### Instagram
- **walled: instagram** (one logged-out `curl` of the base profile `instagram.com/costarastrology/`, 2026-11-09: HTTP 200, 514 KB JS shell, `<title>Instagram`, no og:description and no follower or post string in the HTML). Not retried, per the run rules.
- Handle: **@costarastrology** is the handle the App Store listing and the press link to (WebSearch result set, 2026-11-09). It is the same string as the verified TikTok handle.
- Followers: **~1.3M** per a Her Campus listicle (search snippet, *undated*, so treat it as a ceiling, not today's count). **870K+** per OMR in 2019 (search snippet). There is no 2026 number. The growth from 870K to ~1.3M is directional only, because the two sources aren't comparable.
- Post format (Her Campus, via snippet): black-and-white **"tag yourself"** grids such as "Taurus bingo" and one catchphrase per sign. That is a **sign-level** artifact (12 buckets), not a personal-chart artifact.
- Cadence, captions, top posts and comment ops: **not observable** (walled). For a caption-level read, clip `instagram.com/costarastrology/` into `queue/clippings/` and re-run.

### TikTok
- **Official account found: @costarastrology** (resolved by probing four candidate handles with the lab `tt_probe.py`, run as-is, 2026-11-09). Bio: "Astrology for real people. From your friends at Co–Star Reality Group." Bio link → the iOS App Store listing (id1264782561). **Not verified.**
- Profile counts (TikTok SSR via tt_probe, 2026-11-09): **351.1K followers · 23.8M hearts · 381 videos** → ~62.5K hearts per video lifetime average.
- Decoys ruled out: `@costar` (status 10222, 0 followers, empty), `@co_star` (82 followers, an unrelated personal account), `@costarapp` (does not exist, status 10221).
- **Accessed:** the 30 most recent posts, pulled as metadata only with the lab's pinned `yt-dlp.exe` (`--flat-playlist --playlist-end 30 -J`, 2026-11-09). That gives caption, views, likes, comments, shares and saves per post. **Blocked / out of bounds:** the video frames (no download) and comment text.
- **Cadence. The account has gone dark.** The newest of the 30 posts is **2025-08-06** and the oldest is 2025-01-02, which works out to ~4.3 posts/month for Jan–Aug 2025 and then **nothing for ~15 months** as of 2026-11-09. Caveat: yt-dlp returns the feed newest-first, so a newer post would have been at the top. Kenneth's logged-in grid is the only way to confirm.
- **Account medians (last 30):** views **21,250**, likes 795, shares 62, saves 50.5, mean length 33.9s. Shares run above saves, and both run well above comments, so the action viewers take is **send**, not discuss.
- **Captions:** 16/30 are blank. 4/30 use an astro term, all at sign level: "pisces moon", "mercury retrograde", "#gemini season", "sagittarius men". **0/30 mention a chart, a placement screenshot, the app, or a download.** Culture hooks: `#fragrancetiktok` ×2, `#thebachelor` ×3 (each tagging two cast handles), plus an interview throwback.
- **Top 5, scored by the 10-28 lab method** (views ÷ account median of 21,250):
  1. 2025-01-23 · **617.9K (29.1×)** · "niche #fragrancetiktok" · 26s · shares 8,392 (1.36% of views) · saves 9,631 (1.56%)
  2. 2025-01-31 · **263.5K (12.4×)** · "ok fine part 2 #fragrancetiktok" · 26s · shares 3,627 (1.38%) · saves 1,982. This is the sequel to #1: they followed up within 8 days.
  3. 2025-06-27 · **196.6K (9.25×)** · no caption · 44s · shares 870 · saves 816
  4. 2025-07-08 · **117.9K (5.55×)** · "❤️" · 7s · shares 1,656 (1.40%) · saves 843
  5. 2025-03-03 · **103.5K (4.87×)** · "tb to when i interviewed this diva" · 53s · shares 91 · saves 158. Plenty of reach, but nobody sent it.
- **The one placement-level caption** ("she's a pisces moon btw") scored **1.00×**, exactly the median. The single post that goes past sign level did not break out.
- Comment ops: comments are thin (the top post has 974 against 8.4K shares). Founder replies, pins and pods are **not observable** without comment text.

### YouTube Shorts
- **No YouTube presence under @costarastrology.** yt-dlp metadata (2026-11-09) shows the handle resolves but has **no Shorts tab and no Videos tab** ("This channel does not have a shorts/videos tab"). No other official channel was found. That makes this platform a **non-channel** for Co-Star, not a wall.

### X
- **walled: x** (one logged-out status check on `x.com/costarastrology`: HTTP 200 JS shell, no timeline without login). Counts and post-level data: not reached.
- From case studies, X is where the **user-made** artifact lives. People screenshot the app's blunt push notifications and post them as memes and tweets (UvA *Masters of Media* 2020 and OMR, both via search snippets). That artifact travels **off** the brand account.

### Reddit
- **walled: reddit** (one logged-out call to `reddit.com/search.json?q="co-star" chart`, top/year: **HTTP 403**). Not retried, and the PullPush archive was not tried, per the one-attempt rule.

## Decoded patterns (analyze mode)
The steer's three questions, answered first:
1. **What job does a top post give the viewer? Send.** Shares beat comments on every top-5 post: 8,392 vs 974 on the #1 post, and 1,656 vs 95 on #4. The account-level ratio of medians is 62 shares / 21,250 views = **0.29%**, and breakouts run at **~1.36–1.40%**. Tagging appears only as brand-side tags of Bachelor cast handles, not as audience tagging (comment text not reachable). Compare happens in the app, not on the post.
2. **Does a chart or placement screenshot travel as the share artifact? No, not on the brand account.** 0/30 captions mention one. The one placement-level post ("pisces moon") sat at 1.00×. The artifacts that *do* travel are (a) the sign-level bucket post on the brand account and (b) the **push-notification screenshot**, which users make themselves and post to X/IG (case studies, 2019–2020). Co-Star also lets users share an individual horoscope as a pre-designed graphic (OMR, via snippet). That is the daily text, not the chart.
3. **Which formats carry? Short sign-level crossovers on a culture rail.** The top two are 26s #fragrancetiktok posts (the second is a sequel shipped 8 days later as "ok fine part 2"). Also #thebachelor reactions (3.76× at best), an interview throwback (4.87× reach but only 91 shares), and two uncaptioned 7–44s posts. Watching the frames is out of bounds, so "signs as niche fragrances" is an **inference** from the caption plus hashtag.

- **Hook:** a 12-bucket identity on a culture rail (fragrance, reality TV). The viewer finds their own sign in under 30s and sends it to the friend it describes. It's flattering or teasing, never a shadow (consistent with BRAND-FROM-GROUND's "competitors flatter").
- **Loop:** brand post → **send** to a friend → the friend installs → a chart after 4 input screens, *before* an account is asked for (bugatti 10-28 T1, an undated ScreensDesign capture) → the friends list shows each friend's sun/moon/rising → **compare is free with a member, $2.99 with a non-member** (one third-party review via snippet) → a paywall nudge to recruit the friend. The chart does travel, but **inside the friend graph, not as a screenshot.**
- **Buyer:** women 18–35 (2023 newsletter; company-sourced, 30M registered accounts; a 2023 Atlantic piece cites ~800K monthly users from third-party data). The gap between registered and active is a big one.
- **Cadence read:** TikTok ~4.3/month Jan–Aug 2025, then dark. IG is the bigger account (~1.3M, undated) but its cadence is unknown (walled). No YouTube. X not reached. The category incumbent **is not on short-form today**.
- **Metric being optimized:** send (shares/views) on social, friend adds in the app.
- **Spec map (lead with in spec but not built):**
  - **In spec, build status not checked this run.** The 12-archetype Shadow Roll (BRAND-FROM-GROUND S1, one archetype per post with 12 in rotation) is structurally Co-Star's 12-sign bucket post with a shadow in place of the flattery. Co-Star's own numbers support the bucket-first design. Whether S1 entries are live on @altdotego wasn't checked in this run.
  - **In spec, a hypothesis now partly supported.** BRAND-FROM-GROUND line 89 says "the part people screenshot is the shadow, not the archetype". The Co-Star read adds that the full personal chart is what *doesn't* travel, so Alt. Ego's birth-first chart (front door since 10-28) belongs in the app, while social shows only the bucket and the shadow.
  - **New (not in BRAND-FROM-GROUND's S1–S4 as read):** (a) the **culture-rail crossover** (12 buckets × a vertical people already send each other, such as fragrance or reality TV), which carried both of Co-Star's breakouts and got a sequel within 8 days; (b) the **member-free / non-member-paid compare** as a recruiting lever. Neither is a concept here. Both are inputs to the thesis.

## Connect to Alt. Ego
- **Funnel stage served:** top (the bucket post gets sent) → mid (an in-app compare pulls the friend in).
- **Loop fed:** acquisition through sends, plus referral through compare.
- **Metric it should move:** shares ÷ views per Shadow Roll post. Use Co-Star's numbers as the bar: **account median ≥0.29%** (parity) and **breakout posts ≥1.3%**. Separately, track how many sends turn into a friend's completed chart once the compare or friends-guess loop ships. Co-Star's paywall says that hand-off is where the revenue sits.

## Where I'm uncertain
- **The read is caption-only.** No frames were watched (out of bounds), so an on-screen chart or placement shot in any of the 30 TikToks can't be ruled out. "0/30" means captions, not pixels.
- **The dormancy could be an artifact.** yt-dlp returns the feed newest-first and the newest post is 2025-08-06, but a 30-second look at Kenneth's logged-in grid would settle it. No 2025–26 press explains why they stopped (one search found nothing on layoffs or a pivot; headcount lists as 21–100, flat).
- **Instagram is the larger account and it's fully walled.** The ~1.3M is from an undated listicle. If the brand moved its effort to IG, this TikTok read misses where Co-Star actually competes now. **For a deeper decode of IG captions and cadence, clip `instagram.com/costarastrology/` into `queue/clippings/` via the Web Clipper and re-run.**
- **The $2.99 non-member compare comes from one third-party review, read via snippet.** Pricing may have changed (the App Store lists a $4.99 "Advanced Chart - Relationships" add-on). Verify it in the live app before it drives a spec decision.
- **Reddit (403) and X (JS shell) were not reached**, so the user-made push-notification artifact is sourced only to 2019–2020 case studies.

## Sources
- TikTok profile and 30-post metadata: `os/altego/competitor-reels-lab/tools/tt_probe.py` and `os/altego/startup-reels-lab/bin/yt-dlp.exe` (metadata only), 2026-11-09. Live, primary.
- [OMR — Co-Star viral](https://omr.com/de/daily/co-star-app-viral) (2019 IG count, horoscope share graphics). Search snippet.
- [UvA Masters of Media — Co-Star as communication](https://mastersofmedia.hum.uva.nl/2020/09/co-star-personalized-astrology-as-a-form-of-communication) (push-notification memes, friend compare). Search snippet.
- [neoads — "Shall we check our Co–Star?"](https://neoads.substack.com/p/shall-we-check-our-costar) (30M registered, women 18–35, influencer moment). Search snippet.
- [Her Campus](https://www.hercampus.com/?p=277976) (~1.3M IG, "tag yourself" grids; undated). Search snippet.
- [Business Insider India — Co-Star compatibility](https://businessinsider.in/Millennials-are-bringing-astrology-back-into-the-mainstream-with-this-popular-iPhone-app-heres-how-to-use-Co-Star-to-see-who-youre-compatible-with/Besides-your-sun-sign-your-rising-sign-and-moon-sign-are-both-considered-significant-Underneath-the-chart-you-can-find-detailed-descriptions-of-what-each-sign-says-about-your-personality-/slideshow/68929995.cms) and [Study Breaks review](https://studybreaks.com/tvfilm/co-star-easy-and-astonishing-astrology-app) (friends list big three, $2.99 non-member compare). Search snippets.
- [App Store listing id1264782561](https://apps.apple.com/us/app/id1264782561?l=en-us) ($4.99 Advanced Chart - Relationships). Search snippet.
- [Bustle — Co-Star AI feature (The Void)](https://www.bustle.com/life/co-star-astrology-app-ai-feature) and [Simplify — Co-Star](https://simplify.jobs/c/Co-Star) (headcount 21–100). Search snippets.
- Internal: `JARVIS/wiki/raw/agents/bugatti/2026-10-28-birth-first-onboarding-benchmarks.md` (T1), `os/altego/competitor-reels-lab/BRAND-FROM-GROUND.md`.
