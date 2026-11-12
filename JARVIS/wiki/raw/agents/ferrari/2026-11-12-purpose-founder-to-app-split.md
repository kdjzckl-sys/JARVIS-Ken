---
agent: ferrari
query: "Purpose (the Mark Manson app, App Store id6749098156): when a big founder audience exists, do the founder's own posts carry the app, and does the brand account do any work at all?"
date: 2026-11-12
mode: analyze
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Purpose (AI mentor app, Mark Manson) - founder accounts vs @purpose brand accounts
top_finding: PENDING
steer: "[maybach 2026-11-08]"
ingest_diagnostic:
  successful_live: []           # PENDING
  blocked_with_workaround: []   # PENDING
  fully_blocked: []             # PENDING
  notes: "PENDING"
---

# Purpose: founder-to-app distribution split

## TL;DR
PENDING

## Reference list (refreshed this run)
PENDING

## Live ingest (analyze mode only)

### Instagram
PENDING

### TikTok
- Handle resolution (tt_probe.py SSR, run as-is, 2026-11-12):
  - `@markmanson`: nick "Mark Manson", **120 followers, 1 video, 1 heart, not verified, empty bio, no link**. Not a live founder channel: either a squatter or a dead stub. Not counted as Manson's.
  - `@purpose.app`: nick "Purpose", bio "Your career growth app 🚀", 219 followers / 9 videos. **A different app** (career growth), not Manson's Purpose. Excluded.
  - `@purposeapp`: nick "Purpose", bio "Download Purpose: Self Growth Journal on App Store!", 2 followers / 3 videos. **A different app** (self-growth journal). Excluded.
  - `@getpurpose.app`: does not exist (statusCode 10221).
  - `@iammarkmanson`: nick "Mark Manson", bio "#1 NYTimes Bestselling Author of "The Subtle Art of Not Giving a F*ck"", link `linktr.ee/markmanson`, **427,000 followers, 3.6M hearts, 835 videos** (not verified badge per SSR). **This is the founder's TikTok**, confirmed by his own Linktree, which links `tiktok.com/@iammarkmanson`.
- **Bio does not name Purpose.** The bio sells the book; the only path to the app is the Linktree, where Purpose is link 3 of 3 (below).
- Per-post captions / last-30 counts: **NOT REACHED**. tt_probe.py reads profile SSR only, and `yt-dlp` is not installed on this box (`yt-dlp`, `py -m yt_dlp` and the hermes venv all missing), so the 30-post metadata pass the Co-Star run used is unavailable this run. Per data rule 6, no scraper written to replace it.
- Brand TikTok: **none found** for Manson's Purpose. Every "Purpose" TikTok checked is a different app (above). The purpose.app homepage is a 5.6 KB SPA shell with zero social links in the HTML.

**Founder link hub (read 2026-11-12, `curl -L linktr.ee/markmanson`, `__NEXT_DATA__` link list):**
1. "NEW PODCAST: Failure, Solved" -> mrk.mn/failure
2. "Sign Up for My Newsletter – Your Next Breakthrough" -> mrk.mn/CDrRIx2
3. **"Sign Up for PURPOSE" -> `purpose.app/web-payment-lp-bonus-course`**
Socials listed on the same Linktree: instagram.com/markmanson, tiktok.com/@iammarkmanson, x.com/iammarkmanson, youtube.com/channel/UC0TnW9acNxqeojxXDMbohcA, facebook.com/Markmansonnet. **No Purpose brand account is linked from the founder hub.** The app link goes to a **web payment landing page with a bonus course**, not the App Store: the founder funnel routes around Apple's cut and sweetens the sign-up with a content bonus (inference from the URL slug; the page body was not read).

### YouTube Shorts
- Accessed (live, `curl -L` of `youtube.com/channel/UC0TnW9acNxqeojxXDMbohcA/shorts`, 1.3 MB SSR, 2026-11-12): handle `@IAmMarkManson` (the channel his Linktree links), the 32 most recent Shorts with title + view count. Subscriber count did not render in the SSR (not reached).
- **Channel description names the app:** "...Co-Founder of Purpose AI. Host of the Solved Podcast." Channel links: `markmanson.net/newsletter` first, `purpose.app` second, then Spotify.
- **Last 30 Shorts: 0/30 titles name Purpose, an app, AI or a mentor.** Every title is an evergreen self-help / relationship hook ("Why Instant Chemistry Is a Red Flag", "You Can Only Be Two of These Three", "Nietzsche's Marriage Test", "5 Lies Men Are Told About Being a Man").
- **Median views, last 30 Shorts: 42.5K** (range 1.4K on the newest to 138K; the 3 newest are still accruing at 1.4K-4.1K). The two older Shorts just past the 30 window: 197K ("You Can Only Be Two of These Three") and 17K.
- Cadence: 32 Shorts visible in the first SSR page; dates do not render in the grid, so the posting rate is **not reached** (no per-post dates without a second fetch per Short).
- Hook pattern: second-person problem or contrarian frame in the title ("Why You...", "Stop Saying...", "If They Leave, Your Boundary Worked"), numbered frameworks ("3 Questions", "The 4-Part Friendship Test", "4 Stages of Love"), and philosopher-name borrowing ("Nietzsche's Marriage Test").
- Top-signal Shorts (by views, last 32):
  1. "You Can Only Be Two of These Three" - 197K
  2. "Why Instant Chemistry Is a Red Flag" - 138K
  3. "I Met My Wife by Explaining Russian Grammar" - 109K
  4. "Choosing a Partner? Don't Make This Mistake" - 85K
  5. "5 Lies Men Are Told About Being a Man" - 75K
- Per-Short description CTA (does each Short carry a purpose.app link?): SHORT_DESC_PENDING
- Comment-section ops: not observable without clippings.
- Brand YouTube: none found (no channel linked from purpose.app's HTML or the founder hub).

### X
PENDING

### Reddit
PENDING

## Decoded patterns (analyze mode)
PENDING

## Connect to Alt. Ego
PENDING

## Where I'm uncertain
PENDING
