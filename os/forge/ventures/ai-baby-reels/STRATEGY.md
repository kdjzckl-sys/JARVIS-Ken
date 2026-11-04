# AI Baby Reels: STRATEGY

**Written:** 2026-11-04 by the Opus synthesis stage, from the R1-R5 digests (full reports in `research/`).
**Authority:** `decisions/2026-11-04-ai-baby-reels-autonomous.md`. It authorizes paid generation, a $150 launch-week cap, and auto-posting on this venture's own accounts only.
**Builders:** read this file and `contracts/`. Don't read the five research reports.

## 1. Verdict: GO-NARROWED

This is a go only as a scripted, named-cast comedy channel for adults at 2 reels/day. A volume template farm is a no-go. Reach is obtainable: BabyPodcast TikTok clips hit 11M and 4.4M views (dexerto.com, 2025-05-12). Ad income is not, for months. Shorts RPM is $0.03-0.15 (vidiq.com 2026-05-28, shortsync.app 2026-08-12). YPP needs 1,000 subs plus 10M Shorts views in 90 days, and TikTok Rewards needs 10K followers. **Planned ad revenue for month 1 is $0.** The thesis is an audience asset, sold to sponsors at about 50K followers. It costs up to $150 in launch week and about $55-110/mo after that.

Dissent, kept verbatim:
- R1: "Views are obtainable but ad money is thin and policy risk is high."
- R2: "No verified monetization anywhere. YouTube is purging this pattern."
- R4: "Omni's documented dialogue limit may block talking-baby lip-sync, which is the format's core appeal."
- R5: "The main risk is YouTube's channel-level inauthentic-content demonetization, not API access."

Every lane rated its own confidence low or medium. Competitor numbers come from vendor and SEO blogs. R1 and R2 asked Kenneth to hand-pull Social Blade, and that is still owed, but it doesn't block launch.

What the narrowing means in practice:
- no baby-in-peril content, no celebrity audio and no compilations
- a stylized look, never photoreal
- a similarity gate on every script
- Kenneth reviews the first 20 reels himself
- posting pauses on a platform the day it gets a strike

## 2. Positioning

**Channel:** **Nap Time Network**, a fictional TV network run by babies, made for adults. The target handle is `@naptimenetwork`. Channel-setup checks whether it's free and ships fallbacks.

**Sub-formats:** a talking-baby podcast (the only format with sourced traction, per R3), babies in adult jobs, and baby street interviews. All three use one recurring cast: Barry, Margot, Gus and Lolo (`contracts/characters.md`).

**Lead platform: YouTube Shorts.** The lanes conflict here:
- R1 says lead with TikTok 1-min+ videos for Creator Rewards.
- R5 shows that an unaudited TikTok API client can only post SELF_ONLY to a private account. YouTube, IG and FB can be built ourselves today, and YouTube's videos.insert from unverified projects can post publicly as of 2026-11-02.

Resolution: Shorts leads because it can be automated on day 1 and it's the platform Kenneth named. TikTok is an equal discovery bet, posted through a scheduler or by hand. TikTok's 1-minute rule doesn't matter until the account has 10K followers.

**White space:** AI Baby Drama (~19.6K subs, 29.2M views, Social Blade snippet), Sagama Ch, Top3VideosViral and Babystory1m are one-off Shorts virality with no cast. The talking-baby podcast accounts (@trillcontent, @babypodcastt7, Talkin Baby Podcast, BabyTalks AI) run real celebrity podcast audio. That exposes them on likeness and copyright and trips the "unoriginal" trigger. R2 found no sourced competitor with a recurring cast, original scripts or long-form. We take all three.

## 3. Format pillars

| Series (`series`) | Formula | Length | Hook rule |
|---|---|---|---|
| `nap-time-pod` | Two cast babies at podcast mics. The host gives a deadpan adult hot take (rent, LinkedIn, dating apps, 401k). The guest escalates once. The host lands the punchline. | 20-30 s | Frame 1 shows the baby mid-sentence, with a claim of 8 words or fewer on screen |
| `diaper-and-co` | A baby works an adult job at Diaper & Co. One complication escalates twice. The episode number is in the title. | 20-30 s | Frame 1 shows a visual contradiction: a baby plus an object with adult stakes |
| `street-smalls` | An off-camera adult asks an adult question. The baby answers deadpan with an unexpected life lesson. | 12-20 s | Frame 1 shows the question as on-screen text, and the answer starts within 1.5 s |

Shared rules:
- We burn in our own captions and prompt the generator's own captions off.
- The last line loops back to the hook.
- The voice is a rich adult voice over a baby face (R2 and R3, citing Kapwing).
- No premise repeats within the last 30 reels.

Length conflict: R1 wants TikTok videos over 1 min, while R3 says 15-20 s, because early posts in each meme wave outperformed later ones. Resolution: 12-30 s for month 1. Test 61 s+ cuts only after TikTok reaches 10K followers.

## 4. Production stack

**Tier 2 hybrid (R4).** The pipeline runs in this order:
1. Character anchor stills, from FLUX on the free Cloudflare tier or from Gemini image.
2. ElevenLabs voice per character. The key is on the box; confirm the plan is Starter or higher, which carries the commercial license.
3. Two talking hero clips of about 6 s each, lip-synced from image plus audio.
4. Every other beat as an anchor still with Remotion motion.
5. Remotion assembly with burned captions and the on-box music bed.

**Cost:** $0.90 (Lite-class) to $1.80 (Omni) per reel. The hard ceiling is **$3.00/reel including retries**. The ceiling is 3 reels/day, because 2.4 GB of RAM is free and only one render can run at a time. The plan is 2.

**Vendor:** a day-1 acceptance test picks it. Budget is $10 or less, logged in `spend.log`. It makes 10 clips on each of two candidates:
- (a) `gemini-omni-1.1-flash` on the existing Gemini key
- (b) a lip-sync image-to-video model on fal (Kling or Hedra-class)

Pass means the model doesn't refuse a stylized toddler, the lip-sync is legible, and the character stays the same across 3 clips. Sora shut down on 2026-09-24 and Veo 3.1 Preview on 2026-10-22, so pin the tested model id and keep the runner-up as fallback.

**Free fallback:** stills-only reels (FLUX, Remotion and ElevenLabs) at $0 generation cost. R4 warns that slideshow reels raise inauthentic-content risk, so this is capped at 1 in 5 posts.

**The ask, plainly:** Kenneth has already authorized $150 for launch week. Two things are still needed from him:
- buy credits by 11-05 (Gemini billing, or $10-20 on fal)
- say yes or no to about $55-110/mo starting 11-12

The pipeline sums `spend.log` and refuses any paid call that would cross $150 before 2026-11-12.

## 5. Cadence

We make 2 new reels a day. Each one goes out as a clean master with no watermark to YT Shorts, TikTok, IG Reels and FB Reels. That is **2 posts/day per platform, at 09:00 and 18:00 ET.** That's R5's starting point, from the Buffer study of 52M posts (2026-03-25). In week 2 we test a Friday 16:00 ET Shorts slot, which that study ranked as the top Shorts slot. Each day mixes 1 `nap-time-pod` with 1 rotating `diaper-and-co` or `street-smalls`. The memory default of 3 reels/day is overridden to 2 on purpose, because of inauthentic-content risk.

**Long-form:** the lanes conflict. R2 wants a weekly 5-10 min episode now, and R3 says week 2 only. Resolution: long-form starts the week of 11-16 with one 6-8 min Diaper & Co. episode a week, built from new scenes and never a compilation. It runs only if the day-7 floor is met.

## 6. Compliance (hard rules; the gate blocks on any miss)

**Disclosure on every post:**
- YouTube: altered/synthetic = yes (`containsSyntheticMedia`).
- TikTok: AIGC toggle on.
- Instagram: AI info on. If the API has no field for it, the caption opens with "AI-generated" and the manifest flags a manual toggle.
- Facebook: `is_ai_generated=true`.
- Every caption: `#AIgenerated`.
- Never strip SynthID or C2PA metadata.

**Made for kids: NO** on every platform. Titles and topics aim at adults. Never use "kids", "nursery", "baby song" or toddler-audience tags.

**Child safety.** None of the following, in any reel:
- peril, injury, distressed crying, illness, abuse or punishment
- sexualization; bath, diaper-only or swimwear shots (the cast is always fully clothed)
- real children, or photos of real kids used as input
- any celebrity's likeness, voice or audio
- politics, religion, alcohol, drugs or weapons
- begging or emotional manipulation
- a photoreal look (stylized 3D only)

**Inauthentic-content defenses:**
- an original script for every reel, with a distinct `premise_key`
- the similarity gate in `contracts/queue.md`
- at least 3 series in rotation
- Kenneth reviews the first 20 reels (R5)
- no reuploads, no compilations, no more than 2 hero clips per short

**Strike rule:** any strike, restriction, demonetization or removal means writing `queue/PAUSE.<platform>` the same day.

## 7. Automation path

| Platform | Route | Gated on Kenneth |
|---|---|---|
| YouTube | Data API v3 `videos.insert` from the channel's own GCP project, with an OAuth refresh token (100 calls/day bucket) | Create the channel, then complete the OAuth consent |
| Instagram | Instagram API with Instagram Login, Standard Access, on the venture's own professional account. The Reels container needs a public HTTPS `video_url` from a venture-only bucket; delete the object once it's published. R5 found the daily limit stated as both 50 and 100, which doesn't matter at 2/day. | Create the account and complete the Meta app consent |
| Facebook Page | Page Reels API with `is_ai_generated` | Create the Page (same Meta app) |
| TikTok | The unaudited API is SELF_ONLY, so it's unusable. In week 1, Kenneth posts from his phone using the manifest caption (2 min or less a post). After an Ultron audit, move to Buffer Essentials ($5/channel/mo, API on every tier). Apply for the TikTok audit in parallel. | Create the account, and say yes or no to Buffer |

Scheduler conflict: R5 named Publer Business or Metricool Advanced ($53-67/mo). buffer.com/pricing shows Buffer is cheaper and includes the API, so we try Buffer first.

**Hard rules:**
- Never post through `mcp__instagram` or any personal token of Kenneth's.
- Secrets live in `%LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env`, outside the repo, because a repo restore wipes gitignored files.
- The uploader is deterministic Class C code; no LLM ever sees a token.
- Ultron audits the uploader and the scheduler before the first auto-post.
- The poster checks the PAUSE files before every call.

**Model routing at runtime:**
- scripts: Sonnet, medium effort
- titles, captions and hashtags: Haiku, low effort
- compliance judge: Sonnet, low effort, escalating to Opus, high effort, only when something is flagged
- similarity, posting and analytics: no LLM

## 8. 7-day launch plan (K = Kenneth's action)

- **Wed 11-04:** STRATEGY and contracts are done, and the WF2 builders start. **K: free at least 5 GB on C:.** At 42 MB free, every render fails.
- **Thu 11-05:**
  - Creative writes 14 scripts and the character anchors get locked.
  - The pipeline runs the acceptance test.
  - Channel-setup ships the account pack.
  - **K: create the YouTube, IG professional, FB Page and TikTok accounts from the pack, turn on 2FA, and buy credits if Gemini fails.**
- **Fri 11-06:**
  - The vendor gets pinned and the first 6 reels render.
  - The uploader, the Meta app and the bucket get wired.
  - **K: complete the Google and Meta OAuth consents and review the 6 reels.** It's an Auctus call day, so this is capped at 15 min.
- **Sat 11-07:**
  - Ultron audits the uploader.
  - First posts go out at 09:00 and 18:00 ET on YT and FB, plus IG if its consent is done.
  - **K: post to TikTok by hand.** The analytics pull runs at 23:00 ET.
- **Sun 11-08 to Tue 11-10:** 2 posts/day on every platform. Growth reads the +24 h metrics and reweights the series mix. **K: review batches (10 min/day or less) until 20 reels are approved.**
- **Wed 11-11:** the day-7 read. The integrator writes `LAUNCH.md`. **K: decide the monthly budget.**

## 9. KPIs

**Day 7 (2026-11-11):**
- at least 8 reels live on at least 3 platforms
- YT and FB post by cron with no hand-touch
- 0 strikes
- at least 10,000 cumulative views, with at least 1 reel at 2,000 or more
- spend of $150 or less, and $3 or less per reel

**Day-14 floor (2026-11-18):** at least 50,000 cumulative views, and at least 1 reel at 10,000 or more on any platform.

**Day 30 (2026-12-04):**
- at least 500,000 cumulative views
- at least 2,000 followers combined
- a lead-platform median of at least 1,500 views per reel
- generation cost of $0.50 or less per 1,000 views
- 0 strikes
- one series named as the winner, at 2x the median or more

**Kill condition:** any strike, restriction, demonetization or removal for AI, child-safety or inauthentic-content reasons pauses that platform the same day. Missing the day-14 floor (under 50,000 cumulative views, or no reel at 10,000 or more) parks the venture.
**Kill check:** 2026-11-18

## 10. Contracts

The contracts are `contracts/reel-spec.schema.json`, `contracts/queue.md` and `contracts/characters.md`. Each lane writes only its own paths:

| Lane | Writes |
|---|---|
| Creative | `scripts/` (status `scripted`) |
| Pipeline | statuses from `gated` through `rendered`, plus `characters/registry.json` and `spend.log` |
| Channel-setup | `channel/` (account pack, secrets template) |
| Distribution | `queue/` to `posted/` |
| Growth | `analytics/` only (it recommends and never edits specs) |
