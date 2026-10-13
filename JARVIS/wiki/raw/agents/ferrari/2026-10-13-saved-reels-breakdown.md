---
agent: ferrari
query: "find the reels based on the ones i saved": break down the format reels Kenneth saved on Instagram, find comparables, fold into Alt. Ego templates v2
date: 2026-10-13
mode: analyze
platforms: [instagram, tiktok, youtube_shorts]
subject: Kenneth's saved Instagram format reels (@buildingwithandy, @aidendjohnston, @davidbuildss, @try.except10, @udittrathod, @disciplixen, @tamaraamos2, @themoviecanvas, @tksworldhq, @noiseless_life, @marketing.growmatics)
top_finding: The saved "which one are you" reel is a founder-on-camera, type-named conditional list ("If you're curious, you need to travel." x4 beats in 10s, one continuous take, a visual swap every ~2.5s). Across the saved Day-N accounts, posts that open on a joke or claim beat posts that open on the counter, 2.22x vs 0.98x on likes vs own median (n=7 vs 16, P=0.94, open).
ingest_diagnostic:
  successful_live: [instagram]
  blocked_with_workaround: [tiktok, youtube_shorts]
  fully_blocked: []
  notes: "IG logged out: WebFetch of the profile gives a 12-post grid (shortcodes, alt text, followers). The lab's yt-dlp gives caption, likes, comments and the video itself per reel, but NO view count and no duration. 9 reels were downloaded at the lowest rendition, cut-detected with ffmpeg, read frame by frame, and 5 were transcribed with faster-whisper base.en; all video and audio deleted after. TikTok: the saved creators are IG-only (SSR status 10221 = no such user; @davidbuildss on TikTok is a different person). YouTube Shorts search via yt-dlp returned off-format results. X and Reddit: not in scope for this question, not attempted."
---

# Kenneth's saved reels, broken down

## TL;DR
The reference reel is @buildingwithandy's "How to Find your Next Passion": Andy on camera, one 10s take, four beats of "If you're [trait], [move]", a fixed serif title card, and an inset that swaps every ~2.5s. Its sibling "Who to follow based on what's holding you back" uses the same build. That rebuilds AE7. Two other saved formats change the templates too: the Day-N counter belongs in the footer, not the hook, and the founder lane leads with a line the viewer would claim, never the age or the product.

## Reference list (refreshed this run)
- **Still on:**
  - **Finch:** TikTok @finchcare 481,700 followers / 2,253 videos / 12.9M likes (TikTok SSR, pulled this run). Identical to this morning's read, so flat.
  - **Tomo:** TikTok @texttomo 1,968 / 1 video / 79.6K (SSR, this run). Unchanged. Still on watch for a drop.
  - **Focustown:** TikTok @focustown 245 / 37 / 885 (SSR, this run). Unchanged. The creator-farm read from 09-29 stands.
  - **Erly:** not re-pulled this run. The 10-11 numbers stand.
- **Added:** none. @buildingwithandy runs a "founder archetype" quiz behind a comment keyword, which is the same shape as Alt. Ego's free read. But it's a 6,753-follower creator, not a startup with breakout content. It's flagged for bugatti below rather than added.
- **Dropped:** none. Nothing on the list could be measured as 90 days quiet today.

## The saves: what was on disk, and what wasn't
- **Source:** the 10-12 saves sweep (`JARVIS/wiki/raw/manual/2026-10-12-instagram-saved-sweep.md`). It read **1,240 of 1,680+ saves**, newest first, back to about April 2026, through Kenneth's logged-in session. Chrome froze before the rest.
- **What's missing from disk:**
  - **The raw saved list was never stored.** The sweep kept a triage summary only: handles, paraphrased captions, no post URLs or shortcodes, no verbatim captions.
  - About 440 saves were pulled but never read, and anything past 1,680 was never pulled.
  - Because of that, the exact saved post can only be pinned down where the sweep quoted it.
- **The sweep names 105 unique handles across all five OS sections. Alt. Ego's (PRISM) section has 32 creator handles:**
  - **Format references (how a reel is built): 11 handles, 4 formats.**
    - F1, which-one-are-you: @buildingwithandy.
    - F2, Day N until X: @aidendjohnston, @davidbuildss, @try.except10.
    - F3, the 18-year-old founder, cinematic: @udittrathod.
    - F4, a movie scene as a life lesson: @disciplixen, @tamaraamos2, @themoviecanvas, @tksworldhq, @noiseless_life, @marketing.growmatics.
  - **Information (21):** saved for what they say, not how they're built.
    - algorithm: @michaelpkocher, @build.with.linas
    - series strategy: @lanafogarty
    - brand story: @sapienkind, @russ.lockedin
    - frameworks: @billyloveofficial, @chatgptips
    - competitor: @itswishew
    - app-store readiness: @keeran.ai, @dimarussu_, @sanket_agent, @peterstewiestartup
    - fundraising: @gaurang.gadia, @ideaslabglobal, @areen.vc, @akansh.devendra, @brycent, @andros.in.tech, @decodewithrajshamani
    - Claude for Startups: @artificialintelligencestartups, @mattymoe.ai
  - All of these were already worked by PRISM on 10-12 (`os/altego/ig-saves-2026-10-12/README.md`).
- **The reference reels identified (best match, with lineage):**
  - **F1:** instagram.com/reel/DeSF5TpoWPS ("How to Find your Next Passion", 2026-10-09) and instagram.com/reel/DctPioqKuNI ("Who to follow based on what's holding you back", 2026-08-31). The trait-based one, "if you're curious / creative / competitive / meticulous", fits "based on how you're wired" best. Neither caption contains "wired", so the saved post is either one of these, paraphrased, or an older post past the 12-post logged-out grid.
  - **F2:** the saved post is "day 63" (the sweep quotes it). The grid only reaches days 67-78, so day 63 is not reachable. I broke down day 72 (the outlier, instagram.com/reel/DeLhVyuT8G9) and day 78 (a typical day, instagram.com/reel/Dea30_7z7Nl), plus @davidbuildss day 22 (instagram.com/reel/Ddas5F2umjj).
  - **F3:** instagram.com/reel/DcUqeuyTDPv ("I'm Udit & I'm 18", 2026-08-22, pinned), plus his outlier instagram.com/reel/DareUjQIDCo ("Gotta get both").
  - **F4:** the sweep quoted no caption, so no saved post can be pinned down. I broke down @disciplixen's Meet the Robinsons reel (instagram.com/reel/DeMXH_MpFuZ) and @noiseless_life's Allied reel (instagram.com/reel/DYgvlQOTBSy).

## Live ingest

### Instagram
- **Accessed:**
  - Profile grids (logged-out WebFetch, 2026-10-13) for 11 handles.
  - Per-reel caption, likes and comments for 106 posts (the lab's yt-dlp, logged out; `runtime/resume-2026-10-13/work/ig-saves/data/ig_*.jsonl`).
  - Video for 9 reels, broken down from the actual file.
  - Spoken words for 5 (faster-whisper base.en, word timestamps). It mishears accents: "Adi" for Udit, "solo fender" for solo founder. Where it differs, the reel's own burned subtitles are quoted.
- **Blocked:**
  - View counts and duration (not exposed logged out).
  - Anything past the first 12 grid posts (the Reels tab is empty logged out; yt-dlp's IG user extractor is broken).
  - @marketing.growmatics's grid shows /p/ photo posts only.
- **Followers (WebFetch og data, 2026-10-13):**
  - @buildingwithandy 6,753
  - @aidendjohnston 6,252
  - @davidbuildss 903
  - @try.except10 128
  - @udittrathod 2,364
  - @disciplixen 10.5K
  - @tamaraamos2 3,212
  - @themoviecanvas 95K
  - @tksworldhq 99.5K
  - @noiseless_life 3,869
  - @marketing.growmatics 2M
- **Cadence (grid dates):**
  - @aidendjohnston and @disciplixen post daily.
  - @tamaraamos2 posts 3-8 a day.
  - @davidbuildss ran Day 8 to Day 25 of a 30-day series between Aug 27 and Sep 30, so series days don't map to calendar days.
  - @udittrathod posts about weekly.
  - @buildingwithandy has posted near-daily since Oct 4, after a gap from Sep 8 to Oct 4.
- **Score used:** likes ÷ the account's own median likes over the visible grid, with pinned posts (shown ahead of date order, creator-selected hits) excluded from the baseline. It's a **proxy**: the lab scores views. 8 of 12 @themoviecanvas posts and 5 of 12 @buildingwithandy posts show exactly 3 likes, which may be hidden counts. Treat those baselines as soft.

**Breakdowns from the video** (`data/media/*/report.json`; cut counts come from ffmpeg scene detection at 0.30. Where the footage sits inside a black letterbox, the detector misses cuts, so those are counted from a 1-fps contact sheet, ±1s):

| Reel | Length | Hook, first 1.5s (verbatim) | Beats | Pacing | Text style | Founder on camera | CTA | Likes vs own median |
|---|---|---|---|---|---|---|---|---|
| @buildingwithandy DeSF5TpoWPS | 10.05s | Spoken and subtitled: "If you're curious, you need to travel." Title: "How to Find your Next Passion" | curious 0-1.6s · creative 2.2-4.5s · competitive 4.8-6.4s · meticulous 7.1-9.8s | 0 cuts, one take; inset swap every ~2.5s | White rounded box, black serif title; white sans subtitles | Yes, from frame 0 | Caption: comment "Founder" → DM quiz | 5.6x (62 likes, 2 comments) |
| @buildingwithandy DctPioqKuNI | 13.3s | "If you're in debt, you need to follow these people." (0-2.1s). Title: "Who to follow based on what's holding you back." | debt 0-2.1s · no degree 2.6-5.4s · 9-to-5 5.8-9.1s · missed opportunity 9.6-13.0s | 0 cuts; label + 4 portraits swap every ~3.3s | Same, plus a small serif label up top | Yes | Comment "Founder" + "Save this and study the one that's you" | 5.4x (59, 3) |
| @aidendjohnston Day 72, DeLhVyuT8G9 | 91.1s | "Here's the AI stack that I personally use…" Title: "how I save 40 hours a week with AI" | promise + credibility (8B tokens) 0-12s · 1 Engineering 12.4s · 2 Design 32.1s · 3 Testing 40.1s · 4 Content · sign-off "day 72 of posting every day…" at 85.2s | 27 shots, 2.85 cuts/10s; tool logos and screen recordings as cutaways | Top title box; bold caps word-by-word subtitles; numbered section labels | Yes, dorm, handheld mic | Spoken sign-off only: the day count plus "follow … for the journey" (whisper's words are garbled here) | 11.9x (1,322, 21) |
| @aidendjohnston Day 78, Dea30_7z7Nl | 51.2s | "At noon today, [my] $10,000 sign up contest went live." Subtitles "AT NOON TODAY" / "MY $10,000 SIGN-UP"; **cut to his product's contest page at 0.83s** | contest live · leaderboard "technically in third place" · rules, prize, an insurance-settlement aside · App Store page · sign-off "day 78…" at 45.5s | 15 shots, 2.74 cuts/10s | Same caps subtitles; product UI fills most of the frames | Partly | Spoken: UT students, download the app | 0.98x (109, 6) |
| @davidbuildss Day 22, Ddas5F2umjj (pinned) | 15.4s | On screen: "POV: You're on vacation with an oncall software engineer 🚨" | hotel bed, friend on a laptop under the duvet · desert cliff · forest · snowy ridge: the friend works while the other looks at the view | ~3 cuts (≈4s, 7s, 11s), ≈2 per 10s | One small white line, top, over letterboxed landscape footage | No face (backs and turned heads) | None. "Day 22/30 - building tayla in public" in caption footer | 503.6x vs non-pinned median (64,967 likes, 439 comments, 903 followers) |
| @udittrathod DareUjQIDCo | 8.2s | Fixed line: "A Lambo is cool / Having your company name on a building is the real deal" | laptop design grid · studio shoot behind the scenes · cyc wall · sketch on a wall · Udit 4.6-5.8s · crew | 10 shots, 10.9 cuts/10s; landscape 16:9 | Small centered white sans, constant | ~1.3s | None | 50.5x (18,819, 44) |
| @udittrathod DcUqeuyTDPv (pinned) | 40.5s | Subtitles "Hi" / "I'm Udit" / "And at 18" | intro · "curate launches for the next 100 cr brands" · "launch it cold" problem · "I build the crowd" · system · "comment LAUNCH" | 24 shots, 5.7 cuts/10s; landscape | Small lower subtitles | Yes, seated in a hotel lobby, plus B-roll | Comment "LAUNCH" → free framework | 1.4x (508, **68 comments** = 5.9x his median) |
| @disciplixen DeMXH_MpFuZ | 18.2s | Film subtitle: "YOU FAILED" | "AND IT WAS AWESOME" · "EXCEPTIONAL" · "OUTSTANDING" · "FROM FAILING YOU LEARN" · "FROM SUCCESS NOT SO MUCH" · "IF I GAVE UP EVERY TIME I FAILED I NEVER WOULD HAVE MADE THE MEATBALL CANNON" | the film's own cuts, ~9 (≈5 per 10s) | Centered caps serif over a rounded-corner letterboxed clip; watermark | No (Meet the Robinsons, 2007) | Caption: long lesson text | 4.95x (4,839, 12) |
| @noiseless_life DYgvlQOTBSy (pinned) | 14.5s | Fixed top: "She will never know how many reels I saved thinking about her" | shot-reverse-shot between the two leads | ~3 cuts, ≈2 per 10s | Small caps serif, top, over a letterboxed clip | No (Allied, 2016) | None. Caption: a film synopsis | 2,828x vs non-pinned median 38 (107,470, 622) |

### TikTok
- Accessed: public profile SSR counts for 15 handles (this run). The saved creators are IG-only: @buildingwithandy, @aidendjohnston, @try.except10, @udittrathod, @disciplixen, @themoviecanvas, @tamaraamos2 and @noiseless_life return status 10221 (no such user). @davidbuildss on TikTok is a different person (Portuguese-language PC-gaming posts), so it's excluded. @tksworldhq TikTok: 8,864 followers, 93 videos, 35-post median 580 views (lab listing).
- Blocked: TikTok search needs a login, so no view-scored comparables came from TikTok.

### YouTube Shorts
- Tried: a shorts-filtered results-page search through yt-dlp for F1 and F2. It returned off-format results (kids' channels, news, an English podcast). Kept as lineage in `data/comps/search_F*.jsonl`, and not used.
- Used instead, read-only and already scored the lab's way:
  - the startup-reels lab's identity rows (H01: n=14, 8 accounts, 7.88x)
  - the sibling career study's type-naming rows: @personalityhacker, n=9, median 1.87x, 44% breakout, one account (`runtime/resume-2026-10-13/work/career-changers/niche_results.json`)

### X
- Not ingested. Out of scope for "the reels I saved".

### Reddit
- Not ingested. Out of scope.

## Decoded patterns
- **Hook.**
  - **F1:** a conditional that names a type, then gives a move ("If you're curious, you need to travel").
  - **F2 winners:** a viewer resource ("how I save 40 hours a week with AI") or a POV joke about the viewer's job.
  - **F3 winner:** one aspiration contrast line.
  - **F4:** a first-person line the viewer would say about themselves, or the film's own line.
  - Every winner names the viewer's world in frame 1. The losers open on the creator: his product at 0.83s, his age at 1.5s.
- **Loop.**
  - F1 pulls a save ("save this and study the one that's you") and a comment-to-DM quiz. The keyword pulled only 2-3 comments there.
  - F2 is a parasocial daily return: a spoken "follow … for the journey", and a mosaic of every past Day-N cover at the sign-off.
  - F3's keyword CTA pulled 68 comments on a 1.4x post. Comments come from the CTA, not from reach.
- **Buyer:** a 17-24-year-old (ICP H-ICP-1) who keeps score on themselves and already consumes typing and self-improvement content. That's the same viewer as the 10-12 brief.
- **Cadence read:** the saved creators run daily (Aiden, disciplixen) to 3-7 a day (tamaraamos2). Andy's two archetype reels sit among his book and creator posts.
- **Metric being optimized:** F1 saves and DMs. F2 follows ("follow along"). F3 comments (keyword). F4 sends and likes.
- **Spec map** (biggest gap first):
  - **In spec but not built:**
    - **0 reels posted** (`os/altego/cadence/config.json` start: null). Every rule here is borrowed until Day 1 posts.
    - The "WHICH ONE ARE YOU? #N" cover stamp and caption stem (SERIES-PICK). They're staged, waiting on Kenneth's yes.
    - The `?via=` web deploy that AE4 needs.
  - **In spec and built:** the identity line over footage (AE1; 4 finished meme cuts already have this shape). The free read as the only CTA.
  - **New:**
    - the type-named move list (AE7 rebuilt)
    - the counter-in-footer rule (AE10)
    - the founder behind-the-scenes one-liner (AE9)
    - no age on screen

## Concepts

### Concept 1: "if you're a [type], [move]", on Instagram (both lanes)
- Funnel stage: top
- Format: **video**. A Reel, 10-13s, cross-posted to Shorts.
- Hook (first frame): title card "what to do next, based on how you're wired." The first beat is spoken or subtitled: "if you're a Sage, stop collecting answers and ship one."
- Shot list:
  1. One continuous plate (a desk at night) under the fixed title card, 0-13s.
  2. Inset 1, Sage, 0-3s.
  3. Inset 2, Warrior, 3-6s.
  4. Inset 3, Creator, 6-9s.
  5. Inset 4, Caregiver, 9-12s.
  6. End card over the last 1s.
  - Subtitles burn each beat. The founder cut swaps the plate for Kenneth on camera in one take.
- Caption: "save this and find the one that's you. the free read tells you which. link in bio."
- CTA: link in bio.
- Production path (free):
  - Plate and insets: start frames from Cloudflare Workers AI FLUX.1-schnell (`still-cli.mjs`), animated on LTX-Video in Colab. A manual run, since there's no GPU on this box.
  - Kenneth's take: founder-captured.
  - Finish in CapCut or Canva free.
  - Generatable: plate + 4 insets. Founder-captured: the founder cut's take.

### Concept 2: the series counter as a sign-off, on Instagram (@altdotego series; founder Day-N if chosen)
- Funnel stage: mid (return viewing)
- Format: **video** packaging rule on top of AE1-AE3 cuts.
- Hook: frame 1 is the type line ("you're a Creator if your camera roll is 4,000 unfinished ideas"). "#N" appears only on the cover stamp, caption line 2 and the last 2s.
- Shot list: the AE1 plate. The last 2s card reads "which one are you? #N".
- Caption: line 1 is the hook clause, line 2 is "which one are you? #N".
- CTA: take the free read. link in bio.
- Production path: no new render. It's an ffmpeg drawtext pass over the existing meme cuts, and the stamp is set in Canva. 0 founder shots.

### Concept 3: founder behind the scenes plus one claimable line, on Kenneth's personal IG
- Funnel stage: top (founder lane)
- Format: **video**, 8-10s, 8-10 shots, about 1 cut per second.
- Hook: one held line, "a Warrior wants the win. a Sage wants to know why it worked."
- Shot list: whiteboard · laptop code (never the app UI in the first 5s) · the walk to class · gym rack · Kenneth for 1s near the end · desk lamp off.
- Caption: one line plus "link's in my bio."
- CTA: link in bio (`?via=kenneth-ep<N>`).
- Production path: founder-captured only (the real behind-the-scenes clips). Zero generatable shots, on purpose.

## For aston (Auctus-relevant formats among the saves; sweep captions only, not broken down)
- **@theobjectionlab** "scored 90,380 cold calls": a data-scored objection format.
- **@nick_jiggy**: an opener credited with 30+ leads.
- **@kimball.ai**: one `llms.txt` file made ChatGPT recommend a wrap shop. A before/after case-study demo.
- **@preston.chambers1**: a pre-call page SOP.
- **@lvl_aiautomations** "4 problems, 4 AI systems for real estate agents": **already in aston's corpus (35 rows)**.
- **The comment-KEYWORD lead magnet:** the biggest single category in the ANVIL section of the saves.
  - One measured data point from this run: @udittrathod's "comment LAUNCH" reel drew 68 comments, 5.9x his median, on a post at 1.4x likes. @buildingwithandy's "comment Founder" drew 2-3.
  - That fits aston's S03 (keyword posts earn more saves, not more reach).

## For bugatti (watchlist candidate, not written to bugatti's files)
- **@buildingwithandy** ("Andy's Bookclub and Ideas", 6,753 followers, bio "Sold 2 Companies Before 25 / (New Account)", link skool.com/business-playbooks-7321) runs a **"founder archetype" quiz**: "I built a quiz that tells you what type of person and what founder you relate to". It's gated behind a comment keyword and a DM.
- It's creator-scale, but the free-typing-quiz → community funnel is Alt. Ego's own shape. Worth one watchlist line.

## Connect to Alt. Ego
- Funnel stage served: top (AE7 and AE9), mid (the series packaging).
- Loop fed: acquisition (non-follower matching on Reels), with the save and send as the engagement signal.
- Metric it should move: **72h reach against @altdotego's own median, and sends per reach.** Target: the first 5 series episodes with a median ≥1.5x the account's own median once 10 posts exist. That's unmeasurable today with 0 posted, so the first target is simply **Day 1 posted**.

## Where I'm uncertain
- **The exact saved posts.**
  - "Wired" appears in no caption, so the F1 reel is a best match.
  - @aidendjohnston's day 63 is past the grid.
  - No F4 post can be pinned down.
  - A Web Clipper grab of each saved post would settle it: open the saved list and clip each one into `queue/clippings/`.
- **Likes, not views.** Instagram hides views logged out. The saved creators have no TikTok or YouTube twin, and the YouTube search returned off-format results. So **no view-scored comparables exist this run for F2, F3 or F4**. Those formats are scored on IG likes only.
- **Every save-side cell is open or under n=5.** The strongest is F2 counter-later vs counter-first: n=7 vs 16, 2 vs 3 accounts, P=0.94. It's open, and two of the three accounts carry it.
- **Pinned posts are creator-selected hits.** They're excluded from baselines, but @davidbuildss's and @noiseless_life's headline numbers are pinned posts.
- **The disk gate held this run back once.** C: dropped to 1.21-1.30 GB at 17:40-17:50, so downloads waited. The breakdowns ran after it recovered to 2.05 GB at 18:09. Nothing was skipped in the end, except view-scored comparables.
- **Tooling note:** `still-cli.mjs` / LTX-Video were named but not run. Kenneth builds the reels himself.

Brief landed at JARVIS/wiki/raw/agents/ferrari/2026-10-13-saved-reels-breakdown.md — ready to /ingest when you want it processed.
