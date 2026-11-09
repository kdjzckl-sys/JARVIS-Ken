---
agent: ferrari
query: Co-Star social decode — birth-chart category distribution (what job a top post gives the viewer, whether a chart/placement screenshot travels as the share artifact, which formats carry)
date: 2026-11-09
mode: analyze
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Co-Star (astrology app) — official + category accounts
top_finding: PENDING
steer: maybach 2026-11-01 (re-queued by PRISM 2026-11-05 after a no-brief death)
feeds: os/altego/competitor-reels-lab/BRAND-FROM-GROUND.md (shadow-roll-call thesis) — not a new concept
ingest_diagnostic:
  successful_live: PENDING
  blocked_with_workaround: PENDING
  fully_blocked: PENDING
  notes: PENDING
---

# Co-Star — how a birth chart travels on social

## TL;DR
PENDING

## Reference list (refreshed this run)
PENDING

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
PENDING

## Connect to Alt. Ego
PENDING

## Where I'm uncertain
PENDING
