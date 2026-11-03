---
agent: ferrari
query: "Wishew 4.0 post-launch social read, BOUNDED (maybach 2026-11-01): is anyone posting about 4.0; does any post show RP / the reputation page / a share card; score the top 5 by per-account median"
date: 2026-11-03
mode: analyze
platforms: [tiktok, instagram]
subject: Wishew (@itswishew, wishew.com) — 4.0 post-launch social presence
top_finding: "Wishew is posting about 4.0 daily on TikTok (11 posts since 10-20, opening with 'WISHEW IS NOW LIVE') but none of the 11 captions mention RP, reputation, Helpful marks, money or a share card. Reach is flat: best post of 30 = 1.26x the account median (731 views); post-launch median 1.01x; +38 followers in 22 days. No third-party posting found."
ingest_diagnostic:
  successful_live: [tiktok]
  blocked_with_workaround: []
  fully_blocked: [instagram]
  notes: "TikTok: profile SSR counts via os/altego/competitor-reels-lab/tools/tt_probe.py + headless Playwright profile grid (views per post, captions from cover alt text, dates decoded from video ids). 30 posts read, then TikTok threw a login modal. No yt-dlp, no media downloaded. IG: native fetch on @itswishew and @wishew_app returned no profile meta (login wall), and search snippets did not surface the account. YT Shorts / X / Reddit are out of scope per the steer (IG + TikTok only)."
bounds_honoured: "last 30 posts, IG + TikTok only, counts from profile pages, no bulk download; state.md line + queue comment written before the pull"
---

# Wishew 4.0: post-launch social read (bounded)

## TL;DR
Wishew is posting about 4.0 every day on TikTok, and it is the only one: 11 posts since 10-20 sell "unmute your Goal, post your first Move, find your people." None of them mention Reputation Points, money or a share card, so the status-gates-money mechanic is shipped but not marketed. Reach is flat and tiny. The best of 30 posts ran 1.26x the account's 731-view median, nothing broke out, and the account gained 38 followers in 22 days of near-daily posting.

## Answers to the steer, in order

**(1) Is anyone posting about 4.0?** Yes, but only Wishew itself.
- The launch post went up on TikTok **2026-10-20 15:17Z**, about 18.5 hours after v4.0.0 hit the App Store (10-19 20:50Z, bugatti 10-21 T1). The caption reads "WISHEW IS NOW LIVE. Unmute your Goal. Post your first Move. Find your people." `[tt-grid 11-03]` Bugatti's "no release announcement found" (10-21 T1) still holds for press and the web. The social announcement exists and was a day late.
- Since then: **11 posts in 14 days**, published at 15:00–16:40Z (about 11:00 ET), with a 3-day gap from 10-24 to 10-27. `[tt-grid 11-03; dates decoded from video ids]`
- Before that, there was a 10-day "Day N" mock-news teaser in New York (10-02 to 10-12), then **7 days of silence while the binary shipped** (10-13 to 10-19). `[tt-grid 11-03]`
- **Third parties:** none found. Two standard web searches turned up only the 2024 launch press and store listings. Four creators are tagged inside Wishew's own posts as subjects or interviewer (Xander Maddox, Raissa Valentim, Melanie Santos, Sarah Elizabeth Hill). Whether any of them reposted was not checked (out of bounds).

**(2) Does any post show RP, the reputation page or a share card?** Not in any caption.
- I ran a keyword scan over all 11 post-launch captions (reputation / RP / points / helpful / fund / donate / badge / rank / card). It found **0 hits**.
- "Share" appears once, as a verb ("Share it on Wishew"). "Support" appears once, meaning emotional support ("support doesn't have to look a certain way").
- The 4.0 nouns that are marketed are **Goal** (9 of 11 captions) and **Move** (3 of 11).
- **Limit:** this is a caption-only read. The videos were not watched (no download, per the bound), so an on-screen UI shot of the RP pill can't be ruled out. The react-native-view-shot tripwire (bugatti 10-23) **stays unfired on social evidence.**

**(3) Top 5 scored by the 10-28 lab method** (each post's views over the account's own median; the median is 731 over the last 30 posts):

| # | Posted (UTC) | Views | Multiple | Era | Hook (from caption) |
|---|---|---|---|---|---|
| 1 | 2026-01-09 | 918 | **1.26x** | v3 | "Some wishes and personal projects are about friendship and connection…" |
| 2 | 2025-05-01 | 867 | 1.19x | v3 | "Less noise. More meaning. Where wishes and realness matter more than algorithms." |
| 3 | 2025-12-11 | 859 | 1.18x | v3 | "'What's your wish?' Bologna. Unmuted by Wishew." (street interview) |
| 4 | 2026-10-02 | 857 | 1.17x | teaser | "Good morning, New York. Something unusual is happening…" (mock-news Day 1) |
| 5 | 2026-10-09 | 798 | 1.09x | teaser | "Day 8… there's a new social network behind it all." |

- **Best post-launch post:** 10-21, 778 views, **1.06x**. Ballet audition story, ending "WHAT'S THE GOAL YOU'VE BEEN KEEPING QUIET?"
- **Post-launch median** (n=11): 740 views = **1.01x**.
- **Against the 134-reel corpus:** there, any explicit ask ran 2.71x, and the top cells ran 3–11x. Wishew's ceiling across 30 posts is 1.26x. No post on this account breaks out, before or after launch.
- **The launch post itself ran 0.39x** (284 views). The one explicit tag ask ("Tag the one who believed in you 👇", 10-22) ran **0.34x** (248). That is n=1 each, so it is a direction, not a finding.

## Reference list (refreshed this run)
- **Still on:** carried unchanged from the 10-28 / 10-30 list: Imprint, Status, Dimensional, Finch, The Pattern, plus Tomo, Yope, Erly, Instinct, Friend. **Not re-checked this run** because the steer bounded it to one account on two platforms.
- **Added:** none. Wishew doesn't qualify. 1,191 TikTok followers and a 1.26x ceiling is not breakout content.
- **Dropped:** none this run (nothing re-checked, so there's no evidence to drop on).

## Live ingest

### TikTok (@itswishew): live
- **Accessed:**
  - Profile `[tt-ssr 11-03]`: bio "The first social of Becoming. It's time to #BeYourNext", link wishew.com, not verified. **1,191 followers / 4,994 likes / 40 videos.**
  - Against bugatti's 10-12 baseline (1,153 / 4,522 / 29), that is **+38 followers (+3.3%), +472 likes and +11 videos in 22 days**, about 43 likes per new video.
  - Grid: the last 30 posts with views, caption text and dates. TikTok threw a login modal after post 30.
- **Blocked:** per-post likes, comments and shares (these need per-video pages, which are out of bounds), plus the video frames themselves.
- **Cadence:** about one post a day on launch weeks, published around 11:00 ET. Since 10-02: 10 teaser posts, 7 days silent, then 11 launch posts.
- **Format mix (from captions, not watched):**
  - NYC street interviews: "11:11" wish-out-loud asks, and "Who made you believe in yourself? One question. One marker. Central Park."
  - Tagged user-story profiles: a pastry chef, an ex-athlete turned cyclist, a community founder.
  - A mock-news teaser serial.
  - One animated Halloween ghost on a stock sound.
  - Almost every caption ends in an all-caps question ask ("WHAT'S YOUR NEXT GOAL?") plus "Unmute your Goal on Wishew. 🔗 Link in bio."
- **Upcoming tentpole:** the 10-28 post says "He's 2 out of 4. You'll see him again on **11/11**." That makes it a 4-part serial landing on 11/11, the date a wish brand would pick. Separately, the 4.0.0 bundle's `prelaunch_opens_at` default is **2026-11-04T23:00Z**, tomorrow (bugatti 10-12). Expect Wishew's next real public moment between 11-04 and 11-11.
- **Distribution anomaly (inference, not proven):**
  - Views are **bimodal**: 16 of 30 posts sit in a tight 722–918 band, and 14 sit at 75–358. The six posts from 10-27 to 11-02 all land between 722 and 768, a 6% spread.
  - Organic TikTok counts rarely cluster that tightly. The pattern fits paid boosting that buys a fixed view block on some posts.
  - The profile page can't confirm this, but if it's true, organic reach is about 250–300 views a post.
- **Comment ops:** not observable within bounds.

### Instagram (@itswishew / @wishew_app): fully blocked
- A native fetch of both handles returned no `og:description` profile meta (login wall). This matches bugatti 10-12, which got a 401 `require_login`.
- One search pass did not surface the account.
- Still unresolved from 10-12: wishew.com's IG link points to a different handle than the ad account.
- Kenneth's own saved IG ad (the 10-12 trigger) is the only confirmed IG artifact.

### YouTube Shorts / X / Reddit
- Out of scope per the maybach steer (IG + TikTok only). No attempt was made.

## Decoded patterns
- **Hook:** an identity and aspiration confession: "the goal you've been keeping quiet", "the wish you've never said out loud". It runs as street interviews and founder-free user stories. The mock-news teaser ("reports of a sudden rise in ambition") is the best-performing 4.0-era format, and even that only reaches 1.17x.
- **Loop:** a declare-publicly loop. You "unmute" a Goal, post Moves, and "people actually show up for it." The marketing sells the **witness**, not the **ledger**. RP, Helpful marks and Support Payments, the mechanics that turn witnessing into status and money, are absent from every public post.
- **Buyer:** urban 20–35s who have a quiet ambition and no audience for it. The current batch is shot and cast entirely in New York.
- **Cadence read:** daily during launch, timed for European afternoons and the US morning, with a serial structure building to 11/11.
- **Metric being optimized:** installs (link-in-bio on every post). They are not optimizing for shares or follows. No post has a send mechanic, and growth confirms it: +38 followers.
- **Spec map** (gap first: things Alt. Ego has in spec but not built):
  - **In spec, not marketed by Wishew:** peer-awarded status, i.e. Brotherhood's "Prove Yourself". Wishew has shipped it (RP, bugatti 10-21 T2/T3) and has chosen not to put it in a single public post. The "proven by others" angle is still uncontested on social.
  - **In spec, now contested on social:** "go public with your goal and people show up." Wishew owns that line in New York this month, on camera, in the street. Alt. Ego content that runs the same street-interview-in-Manhattan format would read as a copy to anyone who has seen theirs.
  - **New / not in either spec's marketing:** a share artifact. Wishew has a capture library and no share UI (bugatti 10-21 T4) and no share mechanic in posts. The corpus says that gap is worth 0.34x on reach.

## Connect to Alt. Ego
- **Funnel stage served:** top (competitive read; nothing to ship from it directly).
- **Loop fed:** acquisition. It defines what not to copy (NYC street confession) and what to own (the proof and witness artifact Wishew won't market).
- **Metric it should move:** Instagram reach, Alt. Ego's north star. Specifically, Alt. Ego's shadow-roll-call pilots should carry the send/tag ask plus a visible share artifact, the two corpus levers Wishew's posts lack. The target stays the corpus bar (≥2x own median), not Wishew's 1.0x.
- **Threat read:** **low on social, unchanged in product.**
  - Wishew has about 1.2K TikTok followers, a 918-view ceiling and +3% followers in 22 days.
  - The risk named in bugatti 10-21 lives in the shipped RP mechanic (P1: donations buy the 300-RP Funds gate), not in its audience.
  - The tripwire to watch is the first post that **markets** RP, a reputation page or a share card.

## Where I'm uncertain
- **Caption-only read.** No frames were watched, so an on-screen RP pill or share card inside a video would be missed. Clearing Q2 fully needs Kenneth to clip the 11 post-launch TikToks, or a frame read of 2–3 of them.
- **The boosting inference.** The 722–918 cluster is a pattern, not proof. Per-post likes would split paid from organic (paid views with organic-level likes), but that read is out of bounds.
- **Timing: this read may be two days early.** The config launch date is 11-04T23:00Z and the serial lands on 11/11. Suggested next pull: **2026-11-12**, using the same bound. It takes one profile-grid read, about 3 tool calls, with no download. The question for that pull: did 11/11 or the 11-04 "opens" moment change reach, and did RP or a share card appear in any caption?
- **Instagram unresolved.** It's the platform where Kenneth saw the ad, and it's the one I couldn't read. Kenneth's logged-in session reaches it. For a deeper decode, clip https://www.instagram.com/itswishew/ into `queue/clippings/` via the Web Clipper and re-run.

## Data (last 30 TikTok posts, @itswishew, read 2026-11-03)
Views `[tt-grid 11-03]`; date = video id >> 32, UTC; multiple = views / 731.

```
2026-11-02 768 1.05 | 10-31 740 1.01 | 10-30 747 1.02 | 10-29 744 1.02 | 10-28 748 1.02 | 10-27 722 0.99
2026-10-24 285 0.39 | 10-23 271 0.37 | 10-22 248 0.34 | 10-21 778 1.06 | 10-20 284 0.39 (LAUNCH POST)
2026-10-12 780 1.07 | 10-09 798 1.09 | 10-08 793 1.08 | 10-07 782 1.07 | 10-06 358 0.49 | 10-05 760 1.04
2026-10-04 291 0.40 | 10-03 304 0.42 | 10-02 857 1.17
2026-01-09 918 1.26 | 2025-12-29 205 0.28 | 12-23 165 0.23 | 12-22 82 0.11 | 12-17 264 0.36 | 12-11 859 1.18
2025-11-14 91 0.12 | 11-12 316 0.43 | 11-12 75 0.10 | 2025-05-01 867 1.19
```

Sources: TikTok profile https://www.tiktok.com/@itswishew (SSR + headless grid, 2026-11-03); bugatti `JARVIS/wiki/raw/agents/bugatti/2026-10-21-wishew-40-verify-pass.md` (T1–T4, P1–P3; numbers taken, not re-derived); bugatti `areas/alt-ego/bugatti/2026-10-12-wishew-deep-map/brief.md` (10-12 TikTok baseline, IG block, `prelaunch_opens_at`); ferrari `2026-10-28-competitor-reels-brand-from-ground.md` (per-account-median method, corpus multiples); web search 2026-11-03 (no third-party 4.0 coverage; [App Store listing](https://apps.apple.com/us/app/wishew/id6499011917), [2024 launch release](https://www.businesswire.com/news/home/20240430095757/en)).
