---
agent: ferrari
query: "CREATE: overlay-line set for the 41 rendered reels (Erly rule), maybach 2026-09-28 #2"
date: 2026-10-08
revised: 2026-10-09
mode: create
platforms: [instagram, tiktok, youtube_shorts]
subject: 41-reel overlay-line set, one grievance stem, text-and-cover only, render-tested on all 41
top_finding: "Stem \"I built this app and now I have to admit ___\" x 41, render-tested: 13 reels are clean to ship with one ffmpeg pass (46px, y=300 to 463). 6 must be re-rendered because their baked card claims fail the source check (the Brown 96->48 was a different exam sat by 59 students, not 86). 4 collide with card text, and 11 cross a purple index label mid-reel. Only Instagram has an account (0 posts); TikTok and YouTube have none at @altdotego."
ingest_diagnostic:
  successful_live: [instagram, tiktok]
  blocked_with_workaround: []
  fully_blocked: []
  notes: "IG @altdotego og:description via facebookexternalhit UA (HTTP 200, 738,071 B): 7 followers / 5 following / 0 posts. TikTok Erly refs via SSR __UNIVERSAL_DATA_FOR_REHYDRATION__ + /embed/@handle videoList (HTTP 200). TikTok @altdotego: HTTP 200 shell, statusCode 10221, no user object = no public account. YouTube @altdotego and /shorts: HTTP 404 (755 B) = no channel, not a block. Safe zones from official ad-spec pages. Claim checks via Fortune / Inside Higher Ed / TNW / PMC. All pulled 2026-10-09 by a research subagent; frame geometry measured on-box with ffmpeg 8.1.1."
---

# 41-reel overlay-line set (Erly rule), render-tested

## TL;DR
I rendered the stem *"I built this app and now I have to admit ___"* onto all 41 reels in `areas/reels/queue/altego-*`, at each reel's worst frame. **13 are ready to ship with one ffmpeg pass.** 6 carry baked card claims that failed a primary-source check and need a Remotion re-render; reel #7's Brown card is one of them, so it is no longer the lead. Post #5 (`accountability-from-people-who-won-t`) first, on Instagram, which is the only one of the three target platforms where Alt. Ego has an account.

## Reference list (refreshed this run)
- **Still on, re-pulled this run:** Erly, the format source for this rule (09-17 decode). Numbers are in the TikTok block below.
- **Still on, not re-checked this run:** Focustown (decoded 09-29), Tomo (08-31), Finch (07-28). MANDEM stays closed (09-25: no funnel).
- **Added / dropped:** none. This is a create run, so only the format source was re-pulled.

## Live check: target surfaces and format source (2026-10-09)

### Instagram
- **Accessed:** @altdotego via og:description, `facebookexternalhit/1.1` UA, HTTP 200, 738,071 bytes. It shows **7 followers / 5 following / 0 posts**, the same as the 07-30 baseline, so nothing from the 41 has been posted.
- **Blocked:** captions, comments and insights. These aren't needed for a create run.
- **Safe zone:** Meta's Reels ad spec reserves the **top 14% (≈269 px at 1080×1920)**, the **bottom 35% (672 px)** and **6% per side (≈65 px)**. Source: Meta Ads Guide, Instagram Reels (facebook.com/business/ads-guide/update/video/instagram-reels). Meta specs at 1440×2560; the pixel figures are converted.

### TikTok
- **Owned:** `tiktok.com/@altdotego` returned HTTP 200 (370,093 bytes) with `statusCode 10221` and no user object. Real accounts return 0. **No public TikTok account exists at that handle.** I didn't check other handles.
- **Erly refresh**, via SSR JSON plus `/embed/@handle`, HTTP 200, dates decoded from video ids (UTC):
  - **@biancawakesup:** 2,468 followers / 160 videos / 2,019,131 likes. On 09-17 it was 2,450 / 144 / 2,014,332, so +16 videos in 22 days. Pinned posts: 15.8M (05-03), 3.4M (05-06), 915.4K (04-29). Latest posts: 10-05 3,870 · 10-03 3,957 · 10-02 5,014 · 10-02 741 · 10-01 698 · 09-29 7,343 · 09-28 9,253.
  - **@ericawakesup** (created 2026-08-19): 40 followers / 48 videos / 2,065 likes. Last five: 305, 243, 269, 1,065, 408. One outlier at 8,508 (10-03).
  - **Read:** the 09-17 reversal test is still unmet. There has been no second breakout on any Erly persona, and daily output sits at 698–9,253. The format is the entry ticket, not a reach forecast. That's why the metric below is relative to a baseline, not a target number.
- **Safe zone:** **top 240 px, bottom 660 px, 120 px side margins.** The right action rail is 180 px wide over the bottom 1,080 px. Source: TikTok's official In-Feed overlay (`In-Feed/Feed.png`, 720×1280 labels scaled ×1.5), linked from ads.tiktok.com/help/article/tiktok-auction-in-feed-ads.

### YouTube Shorts
- **Owned:** `youtube.com/@altdotego` and `/@altdotego/shorts` both return **HTTP 404**, so no channel exists at that handle.
- **Safe zone:** **top 288 px, bottom 672 px, 48 px left, 192 px right** (safe box 840×960). Source: Google Ads video specs (support.google.com/google-ads/answer/13547298) and its vertical overlay template, with pixels measured.
- **Caveat for all three platforms:** these are *ad* specs. No platform publishes an organic Reels/Shorts safe zone.

**What the three specs mean for this set:** the overlay starts at **y=300**, 12 px under the strictest top band (YouTube's 288). The rendered "ALT. EGO." wordmark sits at about y=145–160 px on every reel. That puts it **inside all three top bands, so platform UI covers it in-feed.** It's worth fixing on the next render, but it doesn't block this set.

## Concepts (create mode)

One stem ships, because the series only works if the same four opening words repeat on every post. All three concepts are **video** (the existing 41), with one static overlay held for the full runtime, and nothing is generated.

### Concept 1: "Nobody warned me" (top / curiosity)
- Stem: *"Nobody warned me self-improvement meant admitting ___"*
- Rejected. The grievance targets the genre, not this product. It copies Erly's structure without Erly's mechanism, where the cost is charged *by the thing itself*.

### Concept 2: "I built this app and now I have to admit" (mid / identity), **PICKED**
- **Hook:** the overlay. It wraps at 32 characters into exactly 3 lines on all 41. Line 1 is always "I built this app and now I have" and line 2 opens "to admit…", so post #12 is recognizable from the first line. Lines run 15–22 words.
- **Why it wins:**
  - It's the only stem where the product charges the cost to its own maker, which is Erly's mechanism ("CRASHING OUT because I had to…").
  - It's a caption-style line over frame 1, the shape of ferrari ledger lesson **les-00003 [MKT]** ("open on a meme-text hook" in product-showcase reels: 3.95x vs 1.93x of account median, n=7, 5 accounts, P=0.977, `bin/loops/lessons/ferrari-content.md`).
  - It sits above the baked hook card, which starts at y≥575 on frame 1. **25 of 41** baked hooks are negation-led ("Every self-help app is lying to you", "Books don't build you"; regex `n't|never|lying|no|stop`). Lesson **les-00004 [MKT]** says contrarian openers lose: 0.29x vs 2.36x, n=13, 7 accounts, P=0.946. So the first thing a viewer reads becomes a confession instead of a contrarian claim. That is reasoning, not a measured result.
  - It's backed by the 10-07 golden recipe: native identity line, 3.18x (n=14 posts / 6 accounts, P 0.996), rising to 4.10x without outliers (`os/altego/showcase-lab/GOLDEN-STRATEGY.md:29`).
- **CTA:** unchanged. Every outro already carries the 09-05 send-first line ("Send this to the one who…").
- **Production path (free, on-box, tested geometry):** one pass per reel, writing next to the source and never overwriting `reel.mp4`:
  ```
  ffmpeg -i reel.mp4 -vf "drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':textfile='overlay.txt':fontsize=46:fontcolor=white:borderw=6:bordercolor=black:line_spacing=8:x=120:y=300" -c:v libx264 -crf 18 -preset medium -c:a copy reel-overlay.mp4
  ffmpeg -i cover.jpg -vf "<same drawtext>" -q:v 2 cover-overlay.jpg
  ```
  - `cover.jpg` is 1080×1920 (checked on #5).
  - The rendered box is **y=300 to 454–463 px** on all 41. Its widest line is 756 px, so at x=120 the right edge lands at 876 px. That clears TikTok's 960 px and YouTube's 888 px right limits and TikTok's 120 px left margin. The test sheet was rendered at x=65; moving it right doesn't change any vertical clearance.
  - **Windows gotcha, measured:** `overlay.txt` must use **LF** line endings. With CRLF, drawtext reads `\r` as a second line break, the line pitch doubles, and the box bottom moves from 463 px to **585 px**. That alone made 17 reels collide on my first pass.

### Concept 3: "Took my own test" (bottom / action)
- Stem: *"Took my own test. Now I have to admit ___"*
- This works only on the Astra/reveal reels; about 25 of the 41 aren't about the reveal. Keep it as the Story-sticker line, not the feed stem.

## The set: 41 lines, render-tested

**Method:**
- Each reel was decoded at 2 fps and quarter resolution. For every reel I logged the highest row (below the wordmark) holding **white/grey card text** (R,G,B>150, ≥4 px) or a **purple index label/accent** (B>170 and B−G>60, ≥2 px), across the whole runtime.
- Clearance = that row minus the overlay's bottom edge (measured on a black canvas). "≥ +16" counts as clear.
- A 0.25-scale contact sheet of all 41 at their worst frame confirmed the text collisions.
- Maybach's 10-04 directive (`areas/alt-ego/maybach/directives.md:13`) still requires full-size QA by pagani. A contact sheet isn't QA.

**Status key:**
- **READY:** ffmpeg pass, clear, no checkable claim in the cards.
- **READY, unchecked #:** clear, but a card carries a number I didn't verify.
- **LABEL:** the overlay crosses a purple "01/02/03" label or accent mid-reel. Cosmetic: the black stroke keeps the line legible. Kenneth's call.
- **RE-RENDER (text):** white card text sits inside the overlay box.
- **RE-RENDER (claim Cn):** a baked card claim failed its source (C1–C3 below). The overlay can't fix baked text.

| # | Reel (`areas/reels/queue/altego-…`) | "…now I have to admit ___" | Top px: text / text-or-label | Clearance | Runtime | Status |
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

**Totals:** READY 13 · READY with an unchecked number 7 · LABEL 11 · RE-RENDER for text 4 · RE-RENDER for a claim 6.

**Changes from the 10-08 version:**
- Shortened #24, #25, #26 and #38 so every line holds 3 lines at 46 px.
- Removed the numbers from #2 and #3, because the figures they repeated failed C2/C3.

**Encoding check:** the 10-08 "mojibake" flag was wrong. All 41 `spec.json` files are clean UTF-8 (101 em-dash sequences, 0 U+FFFD, 0 double-encoded), and the em-dashes render correctly in extracted frames. The `�` came from a Windows console decoding the files as cp1252.

### Claim checks behind the six RE-RENDER (claim) rows
- **C1, Brown (#7).** The card says *"At Brown, 86 students got an AI-available take-home. Same exam in-person, no tools, average dropped from 96 to 48."*
  - Supported: Roberto Serrano's ECON 1170 take-home midterm (2026-03-05) had 86 takers and averaged 96, with 40 perfect scores (Fortune 2026-06-29, fortune.com/2026/06/29/roberto-serrano-brown-university-massacre-ai-cheating; Inside Higher Ed 2026-07-08, insidehighered.com/node/213911; TNW).
  - Not supported: the ~48 (IHE: **48.6**) was the **in-person final, a different exam**. **59 students** sat it. 18 dropped before it and 9 skipped it; Fortune reports "27 dropped", of whom 22 had perfect midterms. So "same exam" and "86" are both wrong.
  - Corrected card: *"At Brown, 86 students took an AI-available take-home midterm and averaged 96. When the final went in-person with no tools, the 59 who sat it averaged 48."*
  - The caption's "Same students, in-person, no tools: 48" needs the same fix. That one is free at post time.
  - Two more caveats: the cheating is Serrano's allegation with no ruling, and the Ars Technica URL on `JARVIS/wiki/pages/sources/2026-07-08-brown-ai-cheating-in-person-final.md` didn't turn up in two searches.
- **C2, "80% stop developing" (#3, #18).**
  - Daniels et al. 2018, citing Cook-Greuter, puts US adults at ~10% preconventional, **~80% conventional** and ~10% postconventional (PMC6208876).
  - Rooke & Torbert ("Seven Transformations of Leadership", HBR Apr 2005; 6,000+ managers; paywalled, read via the people-shift.com summary and management-issues.com 2005-04-22) give Opportunist 5 / Diplomat 12 / Expert 38 / Achiever 30 / Individualist 10 / Strategist 4 / Alchemist 1.
  - Verdict: "~80% *measure at* conventional stages" holds. "**Stop** developing" overstates a one-time snapshot, and "the Achiever is the ceiling" is contradicted by the 15% who score above it.
- **C3, the 40-hour floor (#2, #13, #16).** The paper is real: Daniels et al. 2018, *J Adult Dev* 25(4):229–241, doi 10.1007/s10804-018-9289-x. But:
  - The sample is **n=122**, not the 123 printed on #2.
  - Only the 45–50 h group (n=73) showed a significant mean gain. The **difference between that group and the 10–20 h group was not significant** (F(1,120)=1.32, p=.25), and there was no control group.
  - So "40 hours minimum" (#2, #16) and "sub-20h produces zero advancement" (#13) claim more than the authors tested.

**Unchecked numbers in 8 reels.** These are Kenneth's call, or a check next run:
- #1 and #4: the "2 of 4" framing.
- #11: "Manners et al. (2004), replicated in Daniels et al. (2018)". Daniels exists; "replicated" was not checked.
- #9: 47 articles.
- #15: 99% of apps.
- #27: personality "barely changes after 25".
- #29: "82% of meetings produce no decision", which has no source in the spec.
- #30: "14,000+ scored protocols".

### Suggested posting order (Instagram only until other accounts exist)
Post the five shortest READY reels first: **#5** (17.6s, Brotherhood), then #28 (17.0s, Higher-Self), #32 (18.0s, Astra), #37 (19.6s, Astra) and #22 (20.2s, Brotherhood).
- **#5 leads** because it has the most top-of-frame room of any reel (+178 px even counting labels). Its cards make no research claim ("Your friends support you. They won't push back."). And it's Brotherhood, the world maybach counted as under-covered on 09-13.
- **#7 is no longer the lead.** The 10-08 version picked it for "the Brown proof", and that proof is the card that fails C1.

## Connect to Alt. Ego
- **Funnel stage served:** mid (identity), which feeds the top of the funnel through sends.
- **Loop fed:** acquisition. The send-first outro is already baked in, and the overlay gives people a reason to send.
- **Metric it should move:** **sends per reach** on @altdotego (north star = Instagram reach). There's no number to anchor a target to, because the account has 0 posts as of 2026-10-09. Take posts 1–5 as the baseline and judge posts 6–12 against it. Erly's own data (698–9,253 views per post at a fixed template) says to expect variance, not a curve.

## Where I'm uncertain
- **Truth gate (hard).** All 41 lines are first-person claims by Kenneth, so he strikes or rewrites anything that isn't his experience before it posts. Check these first: #5 (friends too nice), #1 ("every app I paid for"), #31 (implies he took the sentence-stem test), #29 (implies he has data contradicting his self-report), #38 ("chatbot guessing"). Nothing posts on my word.
- **Duration conflicts with a ledger lesson.** les-00001 [MKT] says brand accounts should cut reels to **≤15s** (3.34x, n=21, 9 accounts, P=0.990). Only 1 of 41 runs ≤15s (#2, 14.5s, and it's held under C3). The median is 26.6s and the range 14.5–33.0s. The overlay pass can't fix this. On #7, 3 cards × 3s = 9s of a 27.1s runtime, so the hook, outro and readability holds carry about 18s. Cutting `secondsPerCard` alone won't get under 15s. A ≤15s variant means re-templating, so I'm flagging it rather than resolving it.
- **What LABEL means.** The purple detector (B>170, B−G>60) can't tell an index label from purple background imagery. Some of the 11 LABEL rows may only overlap imagery, which is harmless under a 6 px black stroke. I didn't test a 40 px variant, which would gain about 20 px.
- **Safe zones** come from ad specs, and the bottom band was spot-checked on only 2 reels (#3, #7). On those, the lowest card or outro text ends around y≈1,125, above the 1,248 px line.
- **Platforms.** TikTok and YouTube Shorts have no account at @altdotego. For those two the brief covers specs only until Kenneth opens an account; I didn't search for other handles.
- **The decision is still open.** grep of `runtime/agent-replies/` for "option 3" found 0 files, so I have no recorded answer from Kenneth. Per maybach 10-04 (`areas/alt-ego/maybach/directives.md:9`), this is backlog prep for Option 3, not a launch item.
