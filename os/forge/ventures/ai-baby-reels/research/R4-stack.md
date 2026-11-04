# R4: Production stack and unit cost (2026-11-04)

## Answer first
1. **Two hard blockers on the box, before any tier.** C: has **42 MB free** (PowerShell Get-PSDrive, 2026-11-04). Remotion cannot render and ffmpeg cannot write on that. RAM is 2.4 GB free of 15.4 GB, so render one at a time.
2. **The tool landscape moved in the last six weeks.** Sora 2 and the Videos API were **shut down 2026-09-24**, with "no one-to-one replacement API" (developers.openai.com/api/docs/models/sora-2). The Veo 3.1 *Preview* models in the Gemini API were **shut down 2026-10-22**; Google points to `gemini-omni-1.1-flash` or GA Veo on the Gemini Enterprise Agent Platform (aistudio.google.com/docs/video). Most Veo and Sora price articles are stale.
3. **Recommended for launch week: Tier 2, a hybrid.** Generate 10-14 s of hero motion per reel with one paid API, and fill the rest with FLUX stills and Remotion. Cost is about $0.90-1.80 per reel, roughly $55-110/mo at 2-3 reels/day. Run a $5-10 acceptance test first, because nobody has verified that these APIs will render babies talking.
4. **The free tier cannot pass as a talking-baby channel.** It can produce still-image and Ken-Burns reels with TTS. It is a pipeline rehearsal and B-roll source, not the product.

## Tools (price per second of video; read dates in parentheses)
| Tool | Price | Baby + lip-sync | Headless API | Notes |
|---|---|---|---|---|
| Gemini Omni 1.1 Flash | ~$0.10/s at 720p, from $17.50/1M video-output tokens; no free tier (eesel.ai, apidog.com, secondary, Nov 2026) | Native audio. Docs say speech is supported "when extending previously generated videos via multi-turn", which looks like a dialogue limit. 9:16 supported. Subject and first/last-frame refs. | Yes, via the Interactions API (`ai.interactions.create`). Not a drop-in for the old `generateVideos` calls. | Every video carries SynthID (aistudio.google.com/docs/omni). Minor-image uploads blocked in EEA/CH/UK only. Rate limits not published on the page. |
| Veo 3.1 Lite / Fast / Standard | $0.05 / $0.10 / $0.40 per s at 720p; Fast $0.12 at 1080p; Lite $0.08 at 1080p (benchlm.ai, read 2026-10-13, **pre-shutdown**) | Native audio, strong lip-sync reputation (unverified for babies) | GA path moved to the Enterprise Agent Platform. GA price **unverified**. | Treat as unavailable until a test call succeeds. |
| Sora 2 | $0.10/s (shut down 2026-09-24) | n/a | **Dead** | Do not plan on it. |
| Runway Gen-4 Turbo | $0.05/s ($0.01 per credit, 5 credits/s; activepieces.com, third-party) | Silent clips, no lip-sync | Yes | Only Turbo is in the API. Cheap motion, but needs a separate voice. |
| Kling 2.5 Turbo | $0.07-0.12/s depending on source (convly.ai, coinis.com, aimlapi.com) | Silent, image-to-video | Yes (fal.ai and others) | Kling 3.0 on fal: $0.084-0.168/s, with audio about +50% (sources conflict by 2x). Official Kling packs are prepaid, 90-day validity (secondary sources). |
| Hailuo 2.3 | $0.28 per 6 s clip, about $0.047/s (Runware, via search) | Silent | Yes | Cheapest motion found. |
| Seedance 2.0 / 2.5 | $0.112/s (2.0) and $0.134/s (2.5) on Atlas Cloud; $0.16/s on Runware | Unverified | Yes (aggregators) | Aggregator prices only. |
| HeyGen Avatar IV (photo to talking) | $0.05/s Photo, per HeyGen's own blog; the help center says $2.31/min | Lip-syncs a still photo, so a FLUX baby still can talk. Quality on non-human babies unverified. | Yes | Candidate for the cheap talking-baby path. |
| Hedra Character-3 | about 6 credits/s at 720p; $ per credit **not found** | Built for talking portraits | Yes, shared credit wallet | Price unverified. |
| ElevenLabs | Free $0 (10k credits, no commercial license listed); Starter $6/mo (30k); Creator $22/mo (121k); Pro $99/mo (600k, adds PCM API output) (elevenlabs.io/pricing) | Voices only | Yes | Commercial license starts at Starter. Whether it allows a baby-like voice is unverified. |
| Higgsfield (priced as an option only) | Plans disagree by source: $15-19 Starter (200-270 credits), $49-59 Plus (1,000-1,200), $129 Ultra (3,000). Veo 3 Fast is about 22 credits per clip; Veo 3 with audio about 58 credits per 8 s (creatify.ai, higgsfield.ai blog, segmind.com) | Aggregates Veo, Kling and Seedance | A Claude.ai connector exists in this session. Whether it works from a scheduled `claude -p` run is unverified. | Kenneth pulled it on 2026-06-20, so it needs his yes. |

**Free path on the box**
- **Cloudflare FLUX.1 schnell:** 10,000 neurons/day free, $0.011 per 1,000 beyond that. The cost is $0.0000528 per 512x512 tile (4.8 neurons) plus $0.0001056 per step (developers.cloudflare.com). At roughly 8 tiles for a 1080x1920 still, that is likely about 50-100 stills/day. That is my estimate, not a published figure.
- **Pollinations is not usable.** jarvis-reels/README.md records it as rejected on licence grounds on 2026-08-22, so it is not a fallback.
- **HF Space Lightricks/ltx-video-distilled** is live on ZeroGPU. Free accounts get 5 min/day of GPU quota, unauthenticated users 2 min (huggingface.co/docs/hub/spaces-zerogpu). With ~3 s silent clips at ~3/day per account, one account yields about 9 s of motion per day. It cannot feed 2-3 reels/day. The Space page does not state a licence, so commercial terms are unverified. Multiple accounts to get around quotas would break HF terms and invite bans, so don't.
- **Remotion** (jarvis-reels, 1080x1920 H.264 from a JSON spec) takes stills plus Ken-Burns and a music bed. It has no clip or lip-sync template today, and `public/clips` holds only test-motion.mp4. Adding a `clip` card type is build work for the WF2 builders.
- **Piper TTS** is free, but its voices are adult. A baby voice means a pitch-shift hack or an ElevenLabs voice.

## Three tiers (assumes a 30 s reel and a 1.5x retry factor; AI seconds priced at Omni $0.10/s, Lite $0.05/s)
| | Free | Tier 2: $50-100/mo | Tier 3: $300+/mo |
|---|---|---|---|
| Build | FLUX stills + Remotion Ken-Burns + Piper TTS; LTX clips as occasional B-roll | 12 s of Omni or Lite hero clips (2 x 6 s) + FLUX stills + Remotion; native audio or ElevenLabs Starter ($6) | All-AI 30-45 s reels on Omni (or Veo GA) with native audio; ElevenLabs Creator/Pro |
| Cost per reel | $0 | Lite about $0.90; Omni about $1.80 | 30 s about $4.50; 45 s about $6.75 (Omni); 45 s Veo Standard at $0.40/s would be about $27 (unverified GA price) |
| Reels/day ceiling | 5-15 stills reels, limited by RAM and render time, not cost | 2-3/day: $54-81/mo (Lite) or $108-162/mo (Omni); Omni at 3/day exceeds the band | 3/day: about $405-610/mo |
| Automation | Full, fail-soft | Full once the API key and script exist | Full |
| Quality verdict | Slideshow with a robot voice. Not a talking-baby channel. | Believable 6 s baby moments; real lip-sync is uncertain | Closest to viral talking-baby podcasts, still unproven for babies |

## What the free tier can and cannot pass for
- **Can pass:** illustrated or "AI baby" still-image storytime and listicle reels (e.g. "baby facts"), with captions and music.
- **Cannot pass:** talking babies, babies doing adult jobs, or any motion-led skit.
- **Policy risk:** YouTube renamed "repetitious content" to "inauthentic content" on 2025-07-15, targeting mass-produced, low-effort uploads. That policy puts a still-slideshow channel at monetization risk (iphoneincanada.ca, alternativeto.net, secondary coverage). In April 2026 more than 200 groups asked YouTube to limit AI baby and kids content (clickondetroit.com), so this niche is under active scrutiny.
- **Disclosure:** YouTube and TikTok require an AI label on realistic synthetic content (secondary sources: opus.pro, echotik.live). Plan to set it on every post.

## Recommendation for the 2-3 reels/day launch
1. **Day 0 prerequisites:** free C: space (at least 5 GB); run one Remotion render at a time.
2. **Day 1 acceptance test, about $5-10:** make 10 baby-character clips each on Omni, Lite or GA Veo, and Kling or Hailuo via fal. Check whether the API refuses babies, whether speech works, and whether the character stays consistent across clips. This decides the vendor.
3. **Character consistency:** generate one fixed FLUX baby still per character, then use image-to-video or subject references with the same seed and style tokens every time.
4. **Launch on Tier 2.** Keep the free path as the fallback when API credits run out. Do not use Higgsfield unless Kenneth approves it.

## Unverified
- GA Veo 3.1 price and availability after 2026-10-22.
- Omni rate limits and the exact per-second price (secondary sources only).
- Whether any of these generators accept or produce baby characters with speech.
- Hedra's dollar price per credit.
- Commercial-use terms for Omni, Kling, Hailuo, Seedance and the LTX Space.
- Higgsfield's current plan prices (sources conflict).
