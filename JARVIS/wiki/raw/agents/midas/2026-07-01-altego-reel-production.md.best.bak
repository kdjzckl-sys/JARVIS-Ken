---
agent: midas
parent: ferrari
query: Produce the visual assets for the 5 approved Alt. Ego keystone reels (free stack, video-primary) — start frames + LTX animate prompts + Piper VO + finishing notes + what Kenneth runs.
date: 2026-07-01
mode: variant
platforms: [instagram, tiktok]
source_concept: ferrari/2026-07-01-altego-keystone-reel-batch
top_artifact: 37 real Pollinations start frames (576×1024, 9:16, all 5 reels incl. 5 REVEAL cards) + runnable Colab-LTX animate notebook + Piper VO scripts + per-reel finishing/fallback pack — a complete free-stack asset pack, frames-to-MP4, zero founder face, nothing auto-published.
---

# Alt. Ego — Keystone Reel Batch · Production Asset Pack (5 reels)

[variant mode] — asset-production run off the approved Ferrari batch.

## TL;DR
All 37 start frames for the 5 approved keystone reels are generated, verified, and on disk (Pollinations FLUX, 576×1024 9:16, dark/cinematic, zero face — including all 5 load-bearing <3s REVEAL cards, which came back premium, not muddy). This brief ships the per-card LTX animate prompts, the runnable Colab notebook, Piper VO scripts, per-reel Canva/CapCut finishing notes with a REVEAL fallback, and the exact ordered steps Kenneth runs to take frames+VO → finished MP4. Kenneth posts every export himself.

## Source concept
Ferrari's `2026-07-01-altego-keystone-reel-batch` — five faceless Lane-A reels wrapping the one `recovered`-at-scale structure (Cal AI's stealth-plug-in-a-proven-concept), with Alt. Ego's <3s Astra identity-reveal standing in for Cal AI's macro-scan as the demonstrable-output beat. All shots generatable, zero founder-captured, free stack (Pollinations → Colab-LTX → Piper → Canva/CapCut). This run is the Midas/Pagani execution leg: assets, not concept.

## Artifact

### 1. Start frames — DONE (do not regenerate)
- **Location:** `areas/alt-ego/reels/frames/` — 37 files, `r1-c1.jpg … r5-c8.jpg`, REVEAL cards named `r{n}-c{n}REVEAL.jpg`.
- **Spec:** 576×1024 (native 9:16, 0.5625), all valid JPEG, dark/cinematic/premium, text-free (labels composite in finishing), zero face/founder.
- **Generator (reproducible):** `areas/alt-ego/reels/gen_frames.py`. Pollinations, no key. URL pattern per card:
  `https://image.pollinations.ai/prompt/{ENC(prompt + STYLE)}?width=1080&height=1920&seed={seed}&nologo=true&model=flux`
  where `STYLE = ", dark cinematic, premium, high contrast, film grain, moody volumetric light, 9:16 vertical composition, no text, no watermark, no people faces"`. Per-card seeds `1101…1508` are in the generator. (Pollinations free-tier served 576×1024; fine — LTX resizes to 704×1216 anyway, CapCut upscales to 1080×1920 on export.)
- **Cloudflare FLUX-schnell fallback (only if a card needs a re-roll for a published post):** same prompt string, POST to `https://api.cloudflare.com/client/v4/accounts/{acct}/ai/run/@cf/black-forest-labs/flux-1-schnell` with `{"prompt": "<prompt+STYLE>","steps":8}` (needs a free CF token — not on this box; supply once). FLUX-schnell is Apache-2.0 / commercial-safe. The 5 REVEAL cards are the money frames — CF-schnell them first if any reads thin. **On this run all 5 REVEAL frames verified premium on Pollinations; no re-roll needed.**

### 2. LTX-Video animate prompts — full map
Written to `areas/alt-ego/reels/ltx-prompts.md` (human-readable) and embedded in the notebook's `ANIM` dict. All motion gentle (slow push-in / drift / particle / light-draw) — LTX holds quality on slow moves, smears on hard ones. 3s/card (73 frames @ 24fps). REVEAL cards animate as text-free backplates; label text goes on in finishing.

### 3. Colab-LTX notebook — the MANUAL free-surface step (no auto-export)
- **File:** `areas/alt-ego/reels/colab/altego_keystone_ltx_colab.ipynb` (self-contained; batch replacement for the older `.tmp/altego-reel/altego_reel_ltx_colab.ipynb` referenced in `marketing-stack.md`). 6 cells: GPU check → install → upload frames → load `Lightricks/LTX-Video` → animate-all → zip+download.
- **The load-bearing cell (Cell 5, runs by hand):**
```python
import os, torch
from diffusers.utils import load_image, export_to_video
# ANIM = { "r1-c1": "...", ... }  # full per-card dict is in the notebook
NEG = "blurry, low quality, distorted faces, extra limbs, text artifacts, watermark, logo, jpeg artifacts, oversaturated"
os.makedirs('clips', exist_ok=True)
frames = sorted(f for f in os.listdir('frames') if f.lower().endswith(('.jpg','.png')))
gen = torch.Generator('cuda')
for fn in frames:
    cid = os.path.splitext(fn)[0]
    prompt = ANIM.get(cid, "subtle slow cinematic motion, dark premium, gentle light shimmer")
    img = load_image(os.path.join('frames', fn)).resize((704, 1216))  # LTX-friendly 9:16, ÷32
    gen.manual_seed(hash(cid) % (2**31))
    out = pipe(image=img, prompt=prompt, negative_prompt=NEG,
               width=704, height=1216, num_frames=73, num_inference_steps=40,
               guidance_scale=3.0, generator=gen).frames[0]
    export_to_video(out, os.path.join('clips', cid + '.mp4'), fps=24)  # ~3.0s
```
Pipeline (Cell 4): `LTXImageToVideoPipeline.from_pretrained('Lightricks/LTX-Video', torch_dtype=torch.bfloat16)` + `enable_model_cpu_offload()` to fit T4 VRAM. **~20–40 min for all 37 clips.** Nothing is auto-exported — Kenneth runs the cell and downloads the zip.

### 4. Piper VO — DONE
- **Scripts:** `areas/alt-ego/reels/vo/voscript.md` (all 37 lines, per card). Delivery: flat, cold, low, unhurried — premium, zero hype/guru lilt.
- **Runnable:** `areas/alt-ego/reels/vo/run_piper.sh` → one `.wav` per card (`wav/r1-c1.wav …`) so each card beat-syncs independently. Voice: `en_US-ryan-high` (swap via `PIPER_MODEL`). Local, CPU, free.

### 5. Per-reel finishing notes (Canva/CapCut) + REVEAL fallback
**Shared:** export **1080×1920 9:16 MP4**, dark grade; on-screen text in the **top third** (thumb blocks bottom); font = condensed grotesk caps (Anton / Archivo Black), letter-spaced; VO bed under every card; one commercial-cleared dark/cinematic music bed per reel (YT Audio Library / Pixabay — **never trending audio**, voice/commercial gate); end card holds "Beta waitlist in bio". **Never export through TikTok (watermark kills reach) — export from CapCut/Canva.**

**REVEAL fallback (shared spec — use if the LTX clip on that card reads muddy):** Canva motion-graphic card, 1080×1920, bg `#0A0A0A`, two panels split by a 2px divider (amber `#E8A33D` R1/R3, gold `#D4AF37` R2/R5, white `#F5F5F5` R4). Left/top label greyed `#6B6B6B`, right/bottom label white `#FFFFFF`. Animate: Canva "Rise"/"Pan" or CapCut keyframe opacity+scale over ~0.6s, hold ~2s. Export a 3s clip and drop it in place of the LTX clip. Either way, **the label text is always composited in finishing** — the frame is a backplate.

| Reel | On-screen text source | REVEAL card | REVEAL label (composite) | IG caption / TikTok caption | Comment-bait |
|---|---|---|---|---|---|
| **R1** secret | Ferrari OSD table (7 cards) | `r1-c4REVEAL` | "YOU'VE BEEN PLAYING: THE PERFORMER" / "YOU ACTUALLY ARE: THE ARCHITECT" (vertical split) | IG (the ad): the revelation story, save-bait close. TikTok: 1 line + CTA, hook lives in video | "Drop the character you've been performing 👇 I'll name the one underneath." |
| **R2** identity | Ferrari OSD (7) | `r2-c3REVEAL` | "ON AUTOPILOT: THE PLEASER" / "BURIED: THE LEADER" (L grey / R gold) | IG: POV framing + waitlist. TikTok: short, question-close on screen | "Which character are you running on autopilot? First word 👇" |
| **R3** contrarian | Ferrari OSD (8) | `r3-c4REVEAL` | "DISCIPLINED ON CAMERA" / "AVOIDANT OFF IT" (top/bottom split) | IG: the costume argument + waitlist. TikTok: contrarian hook line only | "Hot take: your morning routine is a costume. Agree or cope? 👇" |
| **R4** status-threat | Ferrari OSD (7) | `r4-c3REVEAL` | "HANDED: THE GOOD KID" / "TRUE: THE OUTLIER" — **frame rendered a LEFT/RIGHT twin-panel split, not stacked; place labels left (grey) / right (white)**, or use the Canva fallback for exact top/bottom stack | IG: gap-between-you-and-them + waitlist. TikTok: status-threat hook only | "The character you were handed vs the real one — drop both 👇" |
| **R5** future-pacing | Ferrari OSD (8) | `r5-c4REVEAL` | "ROAD TWO: YOU — ARCHITECT" + counter "47 KEPT" (name-card + counter frame) | IG: two-roads + kept-commitment differentiator. TikTok: "which road" question-close | "Road one or road two — be honest 👇 (and name the archetype you'd want)." |

Full card-level OSD + VO per reel is in the Ferrari brief tables and `vo/voscript.md`; both are frozen — this run only adds the visual layer.

## WHAT KENNETH RUNS (ordered — frames+VO → finished MP4)
**Setup once (all 5 reels at once):**
1. Open `areas/alt-ego/reels/colab/altego_keystone_ltx_colab.ipynb` in Google Colab → Runtime → Change runtime type → **T4 GPU** → Save.
2. Run **Cell 1** (nvidia-smi — confirm a GPU) → **Cell 2** (install, ~3–5 min).
3. Run **Cell 3** → upload **all 37 frames** from `areas/alt-ego/reels/frames/`.
4. Run **Cell 4** (load LTX, ~2 min) → **Cell 5** (animate all, ~20–40 min) → **Cell 6** (download `altego_clips.zip`).
5. Locally: install Piper + a voice `.onnx` (one-time), then `bash areas/alt-ego/reels/vo/run_piper.sh` → 37 `.wav` files in `vo/wav/`.
6. Grab 5 dark/cinematic music beds (YT Audio Library / Pixabay), one per reel.

**Per reel (CapCut or Canva):**
7. Import that reel's clips (`r{n}-c*.mp4`) in card order + matching `r{n}-c*.wav`.
8. Lay clips ~3s each on the timeline, VO under each card, music bed low behind.
9. **REVEAL card:** eyeball the LTX clip. Clean → keep it, composite the label text on top. Muddy → swap in the Canva motion-graphic fallback (spec above), then composite text.
10. Add on-screen text (top third) per the Ferrari OSD table for that reel.
11. Add the end card + CTA "Beta waitlist in bio".
12. Export **1080×1920 9:16 MP4** from CapCut/Canva (NOT through TikTok — watermark).
13. **Post manually** per the calendar below. Nothing auto-posts.

## Content calendar — production status (window 2026-07-02 → 07-08)
Calendar is Ferrari's (frozen); this column is asset readiness. Every slot: **frames ✅ · LTX prompts ✅ · VO ✅ · finishing spec ✅ → needs Kenneth's Colab+finish pass.**

| Day | Date | Reel / hook | Type | Platform | Assets |
|---|---|---|---|---|---|
| 1 | 07-02 Wed | R4 "Someone your age already knows who they are" | status-threat (A/B baseline A) | TikTok + IG | ready → animate+finish |
| 2 | 07-03 Thu | R2 "POV: an app stops you lying to yourself" | identity | TikTok + IG | ready |
| 3 | 07-04 Fri | A/B SLOT 1 — R4 body, hook B "You were handed a character. It's not yours." | identity/contrarian | TikTok(both)+IG(B) | reuse R4 assets, swap card-1 text only |
| 4 | 07-05 Sat | R1 "This app told me who I've been pretending to be" | secret (A/B baseline A) | TikTok + IG | ready |
| 5 | 07-06 Sun | R3 "Everyone romanticizes their day. Mine called me out." | contrarian | TikTok + IG | ready |
| 6 | 07-07 Mon | A/B SLOT 2 — R1 body, hook B "What if an app knew who you're pretending to be?" | question | TikTok(both)+IG(B) | reuse R1 assets, swap card-1 text only |
| 7 | 07-08 Tue | R5 "In a year you'll be him — or still guessing." | future-pacing | TikTok + IG | ready |

A/B slots reuse the parent reel's assets and swap **only card-1 hook text** (clean isolation) — no re-render needed.

## Voice & mechanism notes
- **Keystone mechanic (all 5):** borrow a proven format → run it → ONE <3s demonstrable-output beat (the identity REVEAL card) → finish the concept → engineered comment-bait. The REVEAL card is the "what app is that?" engine — why it gets the premium frame + a guaranteed fallback.
- **Hooks per Ferrari:** R4 status-threat (front-loaded, prior-brief highest scroll-stop), R2 identity, R1 secret, R3 contrarian (argument-farming = FYP), R5 future-pacing (bottom-funnel close). No adjacent day shares a type.
- **Metric optimized:** TikTok FYP weights comments > shares > saves; every CTA is a comment-bait question. IG caption = the ad, save-bait close. Waitlist CTA on every post.
- **Voice gate:** flat/cold VO, no Hormozi cadence, no aphorism stack, no guru lilt — cleared.

## Connect to Alt. Ego
- **Loop fed:** acquisition (comment-bait → FYP distribution, the Cal AI engine) → engagement (identity self-insert) → seeds retention/Brotherhood via the kept-commitments framing in R4/R5.
- **Metric it should move:** primary = **beta waitlist joins**; leading = hook completion ≥50%, argument/intent comment volume, hand-counted DM inflow. New-account scale → directional: any reel clearing the 50% completion floor + intent comments = a hook to scale.

## Feedback to Ferrari
- **Add to reference list:** the free-stack REVEAL card is now **proven-renderable premium on Pollinations FLUX alone** (2-panel identity split, text-free backplate + composite label) — the load-bearing risk Ferrari flagged did not materialize. Future keystone reels can assume the reveal frame is achievable free; the Canva motion-graphic stays as the fallback, not the default.
- **Prompt learning that proved:** dark, two-panel "one dissolving / one crystallizing" backplate + text-in-finishing is the reliable pattern; asking FLUX to render the label text in-frame is the thing to keep dropping.
- **Hook to watch:** R4 status-threat is the A/B baseline and Ferrari's highest scroll-stop bet — post-mortem should isolate whether the front-loaded status-threat or the Day-3 "handed a character" variant separates on completion + DM inflow, and feed the winner back to the next concept run.

## Where I'm uncertain
- **Coordinator noted "38 frames"; on disk there are 37** — that matches the card structure exactly (7+7+8+7+8). If a 38th was expected somewhere, flag which reel; otherwise 37 is complete.
- **Frames are 576×1024, not 1080×1920** — Pollinations free-tier served its default despite the width/height params. Fine for LTX (resizes to 704×1216) and CapCut upscale, but if Kenneth wants true-native 1080 for the money frames, re-roll the 5 REVEAL cards on Cloudflare FLUX-schnell (token needed).
- **LTX motion on the abstract cards** (roads/rings/light-lines, R5) can occasionally warp on a T4 — if any looks unstable, drop `num_inference_steps` interplay by re-running that single card, or hold it as a near-still (Ken Burns in CapCut) rather than an LTX clip. The REVEAL cards and atmosphere frames are the priority; abstract B-roll is the safest to substitute.
- **I did not run the LTX animate or the Piper synth** — both are the correct manual free-surface / local steps per the stack; this brief ships everything up to and including the exact cell/command Kenneth runs. No auto-export claimed, nothing auto-published.

Brief landed at JARVIS/wiki/raw/agents/midas/2026-07-01-altego-reel-production.md — ready to /ingest when you want it processed.
