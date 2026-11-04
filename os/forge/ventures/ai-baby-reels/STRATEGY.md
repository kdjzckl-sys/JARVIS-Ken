# AI Baby Reels: STRATEGY

**Written:** 2026-11-04, Opus synthesis of the R1-R5 digests (full reports in `research/`).
**Authority:** `decisions/2026-11-04-ai-baby-reels-autonomous.md` (paid generation, $150 launch-week cap, auto-posting on venture accounts only).
**For builders:** read this file and `contracts/` only.

## 1. Verdict: GO-NARROWED

**GO**, but only as a scripted adult comedy with a named cast, at 2 reels/day. **NO** to a volume template farm.

Reach is obtainable: BabyPodcast's TikToks hit 11M and 4.4M views (dexerto.com, 2025-05-12). Income is months away. Shorts RPM is $0.03-0.15 (vidiq 2026-05-28), YPP needs 1,000 subs plus 10M views in 90 days, and TikTok Rewards needs 10K followers. **Month-1 revenue plan: $0.** The thesis is an audience to sell to sponsors at about 50K followers, for at most $150 in launch week and about $55-110/mo after.

Protected dissent, verbatim:
- R1: "Views are obtainable but ad money is thin and policy risk is high."
- R2: "No verified monetization anywhere. YouTube is purging this pattern."
- R4: "Omni's documented dialogue limit may block talking-baby lip-sync, which is the format's core appeal."
- R5: "The main risk is YouTube's channel-level inauthentic-content demonetization, not API access."

All lanes rated confidence low or medium; competitor numbers are blog-sourced. Kenneth's Social Blade hand-pull is owed, not blocking.

## 2. Positioning

**Nap Time Network** is a fictional TV network run by babies, made for adults. The target handle is `@naptimenetwork`. It runs three sub-formats with one recurring cast (`contracts/characters.md`):
- the talking-baby podcast, the only format with sourced traction (R3)
- babies working adult jobs
- baby street interviews

**Lead platform: YouTube Shorts.** Conflict: R1 says lead with TikTok 1-min+ videos for Creator Rewards; R5 shows TikTok's API is private-only until an audit passes, while YouTube (public uploads from unverified projects since 2026-11-02), IG and FB automate now. Resolution: Shorts leads, since it automates on day 1 and Kenneth named it. TikTok is an equal discovery bet, posted by hand or scheduler; its 1-minute rule matters only past 10K followers.

**White space:** AI Baby Drama (~19.6K subs, 29.2M views), Sagama Ch and Babystory1m post one-off viral clips with no cast. The podcast accounts (@trillcontent, @babypodcastt7, Talkin Baby Podcast, BabyTalks AI) dub real celebrity audio, which carries likeness and copyright risk and trips the "unoriginal" filter. R2 found no competitor with a recurring cast, original scripts or long-form. We do all three.

## 3. Format pillars

**1. `nap-time-pod`** (20-30 s). Two babies at podcast mics. The host gives a deadpan adult hot take (rent, LinkedIn, dating apps), the guest escalates once, and it ends on a punchline.
- *Hook:* frame 1 is the baby mid-sentence, with an on-screen claim of 8 words or fewer.

**2. `diaper-and-co`** (20-30 s). A baby works an adult job. One complication escalates twice. Episodes are numbered.
- *Hook:* frame 1 is a visual contradiction, a baby next to an adult-stakes object.

**3. `street-smalls`** (12-20 s). An off-camera adult asks an adult question, and the baby gives a deadpan life lesson.
- *Hook:* the question appears as text in frame 1, and the answer starts within 1.5 s.

**Shared rules:** our own burned-in captions; the last line loops to the hook; adult voice on a baby face (Kapwing, via R2 and R3); no premise repeats within 30 reels.

**Length conflict:** R1 wants TikToks over 1 minute; R3 says 15-20 s. Resolution: 12-30 s through month 1, testing 61 s+ cuts only past 10K TikTok followers.

## 4. Production stack

**Tier 2 hybrid (R4):** FLUX anchor stills (free on Cloudflare), then an ElevenLabs voice per character (key on box; the plan must be Starter or above for commercial use), then two lip-synced hero clips of about 6 s, with every other shot a still animated in Remotion. Remotion assembles it with captions and a music bed.

**Cost:** $0.90-1.80 per reel, **hard ceiling $3.00 including retries.** Capacity is 3/day (2.4 GB of free RAM, one render at a time). The plan is 2/day.

**Vendor:** a day-1 acceptance test (≤$10, logged) runs 10 clips each on `gemini-omni-1.1-flash` (existing Gemini key) and a fal lip-sync model (Kling or Hedra-class). A vendor passes if it doesn't refuse a stylized toddler, speech is legible, and the character holds across 3 clips. Sora shut down 2026-09-24 and Veo 3.1 Preview 2026-10-22, so pin the winning model id and keep the runner-up as fallback.

**Free fallback:** stills-only reels at $0. R4 warns this raises inauthentic-content risk, so they're capped at 1 in 5 posts.

**Kenneth's spend calls:** buy credits by 11-05 (Gemini billing, or $10-20 on fal), and yes or no on about $55-110/mo from 11-12. The pipeline refuses any paid call that would push `spend.log` past $150 before 11-12.

## 5. Cadence

Two new reels per day. Each goes out as a clean master to YT Shorts, TikTok, IG Reels and FB Reels: **2 posts/day per platform, at 09:00 and 18:00 ET.** That timing is R5's, from Buffer's 52M-post study (2026-03-25).
The daily mix is 1 `nap-time-pod` plus 1 rotating pillar. Week 2 tests a Friday 16:00 Shorts slot. The 3/day memory default is overridden on purpose, for inauthentic-content risk.

**Long-form conflict:** R2 wants a weekly 5-10 min episode now; R3 says week 2. Resolution: from the week of 11-16, one 6-8 min Diaper & Co. episode a week, new scenes only, never a compilation, and only if the day-7 floor is met.

## 6. Compliance (hard rules; the gate blocks on any miss)

**Disclosure:** YouTube altered/synthetic = yes (`containsSyntheticMedia`); TikTok AIGC toggle on; Instagram AI info on (if the API lacks the field, the caption opens "AI-generated" and the manifest flags a manual toggle); Facebook `is_ai_generated=true`. Every caption carries `#AIgenerated`. Never strip SynthID/C2PA.

**Made for kids: NO** on every platform. Metadata targets adults: no "kids", "nursery" or "baby song" terms.

**Child safety, never:** peril, injury, distress, illness, abuse or punishment; sexualization, or bath, diaper-only or swimwear shots (the cast is always fully clothed); real children or real-child photos as input; any celebrity's likeness, voice or audio; politics, religion, alcohol, drugs or weapons; begging or manipulation; photorealism (stylized 3D only).

**Inauthentic-content defenses:** a unique `premise_key` per reel, the similarity gate (`contracts/queue.md` §3), at least 3 series in rotation, Kenneth's review of the first 20 reels (R5), no reuploads or compilations, and at most 2 hero clips per short.

**On any strike:** write `queue/PAUSE.<platform>` the same day.

## 7. Automation path

- **YouTube:** Data API v3 `videos.insert`, from the channel's own GCP project, using an OAuth refresh token. *Kenneth:* create the channel and complete OAuth.
- **Instagram:** Instagram Login API with Standard Access, on our own pro account. It uploads from a public HTTPS `video_url` in a bucket used only for this venture; delete each file after it publishes. R5 found a 50-vs-100 daily limit conflict, which doesn't matter at 2/day. *Kenneth:* create the account and complete Meta app consent.
- **Facebook Page:** Page Reels API with `is_ai_generated` set. Uses the same Meta app. *Kenneth:* create the Page.
- **TikTok:** the API is private-only (SELF_ONLY) until our app passes TikTok's audit. In week 1, Kenneth posts from his phone with the manifest caption (about 2 min/post). After an Ultron audit, move to Buffer Essentials ($5/channel/mo, API included). R5 named Publer/Metricool ($53-67/mo), but Buffer is cheaper, so try it first. Apply for the audit in parallel.

**Hard rules:** **never post through `mcp__instagram`** or any personal token of Kenneth's. Secrets live only in `%LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env`. The uploader is deterministic code, and no LLM sees a token. Ultron audits the uploader and scheduler before the first auto-post. The poster checks the PAUSE files before every call.

**Model routing:** scripts on Sonnet (medium); titles, captions and hashtags on Haiku (low); the compliance judge on Sonnet (low), escalating to Opus (high) only when something is flagged; similarity, posting and analytics need no LLM.

## 8. 7-day launch plan (**K** = Kenneth)

- **Wed 11-04:** strategy and contracts done; WF2 builders start. **K: free 5+ GB on C: (42 MB free fails every render).**
- **Thu 11-05:** 14 scripts, characters locked, acceptance test, account pack. **K: create YouTube, IG pro, FB Page and TikTok accounts with 2FA; buy credits if Gemini fails.**
- **Fri 11-06:** vendor pinned, 6 reels rendered, uploader wired. **K: Google and Meta OAuth; review the 6 reels (15 min max, Auctus call day).**
- **Sat 11-07:** Ultron audits the uploader. First posts 09:00/18:00 on YT and FB, plus IG if approved; analytics at 23:00. **K: post TikTok by hand.**
- **Sun 11-08 to Tue 11-10:** 2 posts/day per platform; growth reweights the mix from 24-hour metrics. **K: review ≤10 min/day until 20 are approved.**
- **Wed 11-11:** day-7 read; the integrator writes `LAUNCH.md`. **K: decide the monthly budget.**

## 9. KPIs

- **Day 7 (2026-11-11):** 8+ reels live on 3+ platforms; YT and FB post by cron with no hand-touch; 0 strikes; 10,000+ cumulative views with one reel at 2,000+; spend ≤$150 and ≤$3/reel.
- **Day-14 floor (2026-11-18):** 50,000+ cumulative views, and one reel at 10,000+ on any platform.
- **Day 30 (2026-12-04):** 500,000+ cumulative views; 2,000+ followers combined; lead-platform median 1,500+ views/reel; generation cost ≤$0.50 per 1,000 views; 0 strikes; one series named the winner at 2x the median.

**Kill condition:** any strike, restriction, demonetization or removal for AI, child-safety or inauthentic-content reasons pauses that platform the same day. Missing the day-14 floor (under 50,000 cumulative views, or no reel at 10,000+) parks the venture.
**Kill check:** 2026-11-18

## 10. Contracts

`contracts/reel-spec.schema.json`, `contracts/queue.md`, `contracts/characters.md`. Each lane writes only its own paths: creative writes `scripts/` (status `scripted`); pipeline moves specs from `gated` to `rendered` and writes `characters/registry.json` and `spend.log`; channel-setup writes `channel/`; distribution writes `queue/` and `posted/`; growth writes `analytics/`.
