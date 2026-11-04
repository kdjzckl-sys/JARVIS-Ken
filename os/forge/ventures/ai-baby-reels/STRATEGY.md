# AI Baby Reels: STRATEGY

**Written** 2026-11-04 by the Opus synthesis of the R1-R5 digests (full reports are in `research/`). **Authority:** `decisions/2026-11-04-ai-baby-reels-autonomous.md`, which allows paid generation, a $150 cap for launch week, and auto-posting on this venture's own accounts only. Builders read this file and `contracts/`, not the research.

## 1. Verdict: GO-NARROWED

The channel goes ahead only as a scripted comedy for adults with a named cast, at 2 reels/day. It does not go ahead as a high-volume template farm.

Reach is obtainable. BabyPodcast clips on TikTok reached 11M and 4.4M views (dexerto.com, 2025-05-12). Income is not, for months:
- Shorts RPM is $0.03-0.15 (vidiq 2026-05-28; shortsync 2026-08-12).
- YouTube Partner Program needs 1,000 subs plus 10M Shorts views in 90 days.
- TikTok Creator Rewards needs 10K followers.

**Planned month-1 revenue is $0.** The thesis is an audience that sponsors will pay for at around 50K followers. It costs up to $150 in launch week and about $55-110/mo after that.

Dissent, verbatim:
- R1: "Views are obtainable but ad money is thin and policy risk is high."
- R2: "No verified monetization anywhere. YouTube is purging this pattern."
- R4: "Omni's documented dialogue limit may block talking-baby lip-sync, which is the format's core appeal."
- R5: "The main risk is YouTube's channel-level inauthentic-content demonetization, not API access."

Every lane rated its own confidence low or medium, and the competitor numbers come from vendor or SEO blogs. Kenneth still owes a hand-pull from Social Blade (asked for by R1 and R2). It doesn't block anything.

What "narrowed" means in practice:
- No peril, no celebrity audio, no compilations.
- Stylized look, never photoreal.
- A similarity gate on every script.
- Kenneth reviews the first 20 reels.
- A platform pauses the same day it gets a strike.

## 2. Positioning

- **Channel:** **Nap Time Network**, a fictional TV network run by babies, made for adults. Target handle is `@naptimenetwork`; channel-setup checks it and supplies fallbacks.
- **Sub-formats:** a talking-baby podcast (the only format with sourced traction, per R3), babies in adult jobs, and baby street interviews.
- **Cast:** Barry, Margot, Gus and Lolo appear across all three (`contracts/characters.md`).

**Lead platform: YouTube Shorts.** The lanes conflict here. R1 says to lead with TikTok videos over 1 minute, for Creator Rewards. R5 shows that an unaudited TikTok API app can only post to its own private account (SELF_ONLY). YouTube, IG and FB can be automated today, and YouTube uploads from unverified API projects have been public since 2026-11-02.

Resolution: Shorts leads, because it can be automated from day 1 and it is the platform Kenneth named. TikTok is an equal discovery bet, posted by hand or through a scheduler. Its 1-minute rule doesn't matter before 10K followers.

**White space:**
- AI Baby Drama (~19.6K subs, 29.2M views), Sagama Ch, Top3VideosViral and Babystory1m are one-off viral Shorts with no recurring cast.
- The talking-baby podcast accounts (@trillcontent, @babypodcastt7, Talkin Baby Podcast, BabyTalks AI) run real celebrity podcast audio. That exposes them on likeness and copyright and trips the "unoriginal" trigger.
- R2 found no sourced competitor with a recurring cast, original scripts or long-form. We take all three.

## 3. Format pillars

| `series` | Formula | Length | Hook rule |
|---|---|---|---|
| `nap-time-pod` | Two babies at podcast mics. The host gives a deadpan adult hot take (rent, LinkedIn, dating apps, 401k), the guest escalates once, and the host lands the punchline | 20-30 s | Frame 1 shows the baby mid-sentence, with a claim of 8 words or fewer on screen |
| `diaper-and-co` | A baby works an adult job at Diaper & Co. One complication escalates twice. The episode number goes in the title | 20-30 s | Frame 1 shows a visual contradiction: a baby next to an object with adult stakes |
| `street-smalls` | An off-camera adult asks an adult question, and the baby gives a deadpan life lesson | 12-20 s | The question appears as text in frame 1, and the answer starts within 1.5 s |

Rules for all three:
- Captions are our own, burned in. Captions from the video generator are prompted off.
- The last line loops back to the hook.
- An adult voice comes out of the baby face (R2 and R3, citing Kapwing).
- No premise repeats within 30 reels.

Length conflict: R1 wants TikTok videos over 1 minute, while R3 says 15-20 s because early posts beat late ones. Resolution: 12-30 s through month 1. Test cuts of 61 s or longer only after TikTok reaches 10K followers.

## 4. Production stack

Tier 2 hybrid (R4). Each reel is built in five steps:
1. A FLUX character anchor still (free Cloudflare tier).
2. An ElevenLabs voice per character. The key is on the box; confirm the plan is Starter or higher, which is the commercial license.
3. Two lip-synced hero clips of about 6 s each.
4. Every other beat as an anchor still, animated by Remotion.
5. Remotion assembly with captions and the on-box music bed.

**Cost** is $0.90-1.80 per reel, with a **hard ceiling of $3.00 including retries**. Capacity tops out at 3 reels/day, because only 2.4 GB of RAM is free and renders run one at a time. The plan is 2/day.

**Vendor:** a day-1 acceptance test of $10 or less, logged in `spend.log`, picks it. Ten clips each on:
- (a) `gemini-omni-1.1-flash`, using the existing Gemini key
- (b) a lip-sync image-to-video model on fal (Kling or Hedra-class)

A vendor passes if it doesn't refuse a stylized toddler, the lip-sync is legible, and the character holds across 3 clips. Sora died 2026-09-24 and Veo 3.1 Preview died 2026-10-22, so pin the model id that passed and keep the runner-up as the fallback.

**Free fallback:** reels made only from stills, at $0. R4 warns this raises inauthentic-content risk, so stills-only reels are capped at 1 in 5 posts.

**The ask:**
- Kenneth buys credits by 11-05 (enable Gemini billing, or put $10-20 on fal).
- Kenneth says yes or no to about $55-110/mo from 11-12.

The pipeline refuses any paid call that would push `spend.log` past $150 before 2026-11-12.

## 5. Cadence

There are 2 new reels per day. Each goes out as a clean master, with no watermark, to YT Shorts, TikTok, IG Reels and FB Reels. That is **2 posts/day per platform, at 09:00 and 18:00 ET**, R5's starting point from Buffer's study of 52M posts (2026-03-25).
- **Daily mix:** 1 `nap-time-pod` plus 1 rotating `diaper-and-co` or `street-smalls`.
- **Week 2:** test a Friday 16:00 slot on Shorts.
- **Why 2 and not 3:** the 3/day memory default is overridden on purpose, because volume raises inauthentic-content risk.

**Long-form:** R2 wants a weekly 5-10 min episode now, and R3 says week 2 only. Resolution: starting the week of 11-16, one 6-8 min Diaper & Co. episode per week, built from new scenes and never a compilation. It only starts if the day-7 floor is met.

## 6. Compliance (hard rules: the gate blocks on any miss)

- **Disclosure on every post:**
  - YouTube: altered/synthetic = yes (`containsSyntheticMedia`).
  - TikTok: the AIGC toggle is on.
  - Instagram: AI info is on. If the API has no field for it, the caption opens with "AI-generated" and the manifest flags a manual toggle.
  - Facebook: `is_ai_generated=true`.
  - Every caption carries `#AIgenerated`, and SynthID/C2PA metadata is never stripped.
- **Made for kids: NO** on every platform. Metadata is aimed at adults, with no kids, nursery or baby-song terms.
- **Child safety:** nothing on this list, ever.
  - Peril, injury, distress, illness, abuse or punishment.
  - Sexualization, or bath, diaper-only or swimwear shots. The cast is always fully clothed.
  - Real children, or real-child photos as input.
  - Any celebrity's likeness, voice or audio.
  - Politics, religion, alcohol, drugs or weapons.
  - Begging or emotional manipulation.
  - Photorealism. The look is stylized 3D only.
- **Inauthentic-content defenses:**
  - A unique `premise_key` per reel, plus the similarity gate (`contracts/queue.md` §3).
  - At least 3 series in rotation.
  - Kenneth reviews the first 20 reels (R5).
  - No reuploads or compilations, and no more than 2 hero clips per short.
- **Strike:** write `queue/PAUSE.<platform>` the same day.

## 7. Automation path

| Platform | Route | Gate on Kenneth |
|---|---|---|
| YouTube | Data API v3 `videos.insert` from the channel's own GCP project, authorized with an OAuth refresh token | Create the channel and approve OAuth |
| Instagram | Instagram API with Instagram Login (Standard Access) on the venture's own pro account. The Reel uploads from a public HTTPS `video_url` in a venture-only bucket, and the file is deleted after it publishes. The 50 vs 100 daily limit conflict is moot at 2/day | Create the account and approve the Meta app |
| Facebook Page | Page Reels API, with `is_ai_generated` set | Create the Page (same Meta app) |
| TikTok | The unaudited API is SELF_ONLY, so it can't be used. In week 1, Kenneth posts from his phone using the manifest caption, about 2 min per post. Next comes Buffer Essentials ($5/channel/mo, API included), after an Ultron audit. The TikTok API audit application runs in parallel | Create the account, and say yes or no to Buffer |

Scheduler conflict: R5 named Publer Business or Metricool Advanced ($53-67/mo). Buffer's pricing page shows it is cheaper and includes the API, so try Buffer first.

Hard rules:
- **Never** post through `mcp__instagram` or any of Kenneth's personal tokens.
- Secrets live only in `%LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env`.
- The uploader is deterministic code, and no LLM ever sees a token.
- Ultron audits the uploader and the scheduler before the first auto-post.
- The poster checks the PAUSE files before every call.

Model routing:

| Job | Model |
|---|---|
| Scripts | Sonnet, medium effort |
| Titles, captions, hashtags | Haiku, low effort |
| Compliance judge | Sonnet, low effort; Opus, high effort, only on a flag |
| Similarity checks, posting, analytics | No LLM |

## 8. 7-day launch plan (**K** = Kenneth)

- **Wed 11-04:** Strategy and contracts are done, and the WF2 builders start. **K: free at least 5 GB on C: (42 MB free blocks every render).**
- **Thu 11-05:** 14 scripts written and anchors locked. Acceptance test runs. Channel-setup ships the account pack. **K: create the YouTube, IG pro, FB Page and TikTok accounts from the pack, turn on 2FA, and buy credits if Gemini fails.**
- **Fri 11-06:** Vendor pinned and 6 reels rendered. Uploader, Meta app and bucket wired. **K: approve OAuth for Google and Meta, and review the 6 reels (15 min or less, since it's an Auctus call day).**
- **Sat 11-07:** Ultron audits the uploader. First posts go out at 09:00 and 18:00 on YT and FB, plus IG if approved. Analytics run at 23:00. **K: post to TikTok by hand.**
- **Sun 11-08 to Tue 11-10:** 2/day on every platform, and growth reweights the series mix from +24 h metrics. **K: review 10 min/day or less until 20 reels are approved.**
- **Wed 11-11:** Day-7 read, and the integrator writes `LAUNCH.md`. **K: decide the monthly budget.**

## 9. KPIs

| Checkpoint | Targets |
|---|---|
| **Day 7 (2026-11-11)** | 8+ reels live on 3+ platforms. YT and FB post by cron with zero hand-touch. 0 strikes. 10,000+ cumulative views, with at least one reel at 2,000+. Spend at or under $150, and at or under $3/reel |
| **Day-14 floor (2026-11-18)** | 50,000+ cumulative views, and at least one reel at 10,000+ on any platform |
| **Day 30 (2026-12-04)** | 500,000+ cumulative views. 2,000+ followers combined. Lead-platform median of 1,500+ views/reel. Generation cost at or under $0.50 per 1,000 views. 0 strikes. One series named the winner, at 2x the median |

**Kill condition:** any strike, restriction, demonetization or removal for AI, child-safety or inauthentic-content reasons pauses that platform the same day. Missing the day-14 floor (under 50,000 cumulative views, or no reel at 10,000+) parks the venture.
**Kill check:** 2026-11-18

## 10. Contracts

The contracts are `contracts/reel-spec.schema.json`, `contracts/queue.md` and `contracts/characters.md`. Each lane writes only its own paths:

| Lane | Writes |
|---|---|
| Creative | `scripts/`, at status `scripted` |
| Pipeline | statuses from `gated` to `rendered`, plus `characters/registry.json` and `spend.log` |
| Channel-setup | `channel/` |
| Distribution | `queue/` and `posted/` |
| Growth | `analytics/` only |
