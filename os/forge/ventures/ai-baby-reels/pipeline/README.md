# Generation pipeline (B2)

One ReelSpec JSON in, one 1080x1920 H.264/AAC master out. Node ESM, zero new dependencies (built-in `fetch`, system `ffmpeg`, the existing `jarvis-reels` Remotion install).

```
node pipeline/make.mjs scripts/abr-20261107-01.json --dry-run   # plan + estimated cost, no calls, nothing written
node pipeline/make.mjs scripts/abr-20261107-01.json             # real run
```

Flags: `--free` (never call a paid video vendor), `--no-render` (build assets only), `--no-spec-update` (leave the spec file alone; automatic for files outside `scripts/`).
Exit codes: `0` ok, `2` invalid spec / gate fail, `4` spend guard refused, `5` RAM gate (assets built and cached, render deferred), `1` failed.

## What a run does

1. **Validate** against `contracts/reel-spec.schema.json` (own draft-07 subset validator, `lib/schema.mjs`) and run the deterministic gate: hook <= 8 words, <= 2 `hero_clip` beats, beat sum within 15% of target, every speaker has a voice entry, banned-term scan (queue.md section 6, plus any `build/*/banned.txt`), description opens with AI-generated. The LLM compliance judge, `premise_key` uniqueness and the similarity score belong to the gate lane and are **not** run here. Only `gated` (or retry: `rendering`, `failed`) specs render.
2. **Plan + spend precheck** (`lib/spend.mjs`): refuses when this run would push the reel past **$3.00** or `spend.log` past **$150** before 2026-11-12.
3. **Voices** (`vendors/tts.mjs`, ids in `voices.json`, mirrored to `characters/registry.json`). ElevenLabs when a valid `sk_` key and voice ids exist, else Gemini TTS (free, prebuilt voices). Audio is cached per beat by text + voice settings.
4. **Visuals.** `still_motion` = FLUX still (`stills.mjs` -> `jarvis-reels/stills.mjs`, Cloudflare, $0) animated by Remotion Ken-Burns. `hero_clip` = first configured video vendor in `vendors/video.mjs` (adapter interface in the file header); **no vendor, or a vendor failure, downgrades the beat to Ken-Burns** and records it in `render.json.fallbacks`. Stills and clips are cached by prompt hash, so a re-run never re-bills.
5. **Timeline + captions.** Beat length = max(spec duration, speech + 0.25 s). Word timings come from ElevenLabs alignment, else are spread by character weight across the silence-trimmed clip. Writes `captions.srt` and `props.json`.
6. **RAM gate:** if free RAM < 1.5 GB the run stops after step 5 with exit 5; run the same command again later.
7. **Remotion** composition `NapReel` (added to `jarvis-reels/src/NapReel.tsx`, `NapRoot.tsx`, `napIndex.ts`; no existing composition or `Root.tsx` touched) with burned-in word-highlight captions and an always-on "AI-generated" tag. Assets are served with `--public-dir renders/<id>/`, so no media enters the repo.
8. **Master** via ffmpeg (H.264 High, yuv420p, 30 fps, AAC 48 kHz stereo, faststart), `thumb.jpg`, sha256, `render.json`; the spec advances `gated -> rendering -> rendered` with `render`, `cost`, `beats[].generator/asset_path` filled.

Outputs per reel in `renders/<id>/` (gitignored): `master.mp4 thumb.jpg render.json captions.srt props.json clips/ audio/`.

## Files

| Path | Purpose |
|---|---|
| `make.mjs` | entry |
| `voices.mjs` | lock one voice per character; `--sample` renders a line each into `renders/_acceptance/voices/` |
| `characters.mjs` | 5 candidate stills per baby, contact sheet, `--pick barry=5` freezes the anchor + sha256 in the registry |
| `acceptance.mjs` | <= $10 vendor test (`abr-test-NN`); writes `renders/_acceptance/result.json` and `vendor-state.json` |
| `probe.mjs` | read-only vendor probe (`node pipeline/probe.mjs [gemini\|eleven\|stills]`) |
| `vendors/tts.mjs`, `vendors/video.mjs` | adapters (swap a vendor = edit `DEFAULT_ORDER` or set `VIDEO_VENDORS=fal,omni`) |
| `lib/` | `common` (paths, secrets, prompts), `spend`, `schema`, `media` (ffmpeg), `registry` |
| `fixtures/abr-20261104-90.json` | schema-valid `gated` test spec (never posted) |
| `VENDORS.md` | probe results and the exact purchase |

## Env and secrets

Loaded in code, never printed or put in a URL (headers only). Order: process env > `%LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env` > `jarvis-voice\.env`.

| Name | Use | State 2026-11-04 |
|---|---|---|
| `ELEVENLABS_API_KEY` | TTS + Voice Design | present but a key **ID**: rejected; needs an `sk_` key |
| `GOOGLE_API_KEY_MERCEDES` (or `GEMINI_API_KEY`) | Gemini TTS, Omni | works, free tier only |
| `FAL_KEY` | fal avatar adapter | not set |
| `~/.cf_account`, `~/.cf_token` | FLUX stills | works |
| `VIDEO_VENDORS`, `VIDEO_FORCE=1` | order vendors / ignore a cached "blocked" | optional |

A vendor proven dead (no billing) is cached in `vendor-state.json` for 6 h so a plan never retries it per beat. After fixing billing run `node pipeline/acceptance.mjs`.

## Consistency (read this before judging a render)

FLUX.1-schnell on the free path is **text-only: no reference image, no seed**. The anchors in `characters/<id>/anchor.png` are frozen with sha256, but they cannot condition new stills; every shot is a fresh generation from the verbatim look prompt, so faces drift between beats. This is the main quality gap versus a paid reference-image path (Gemini image models or a video vendor that takes the anchor). The fixture shows the look is recognisably on-model for outfit and props, less so for faces. Ordering the cast "two_shot / close_up" over a single character helps; the real fix is purchase A or B in `VENDORS.md`.

## Measured and estimated cost per reel

- **Measured (free path, fixture `abr-20261104-90`, 5 beats):** $0.00. Wall time ~11 min on this box (stills + 5 TTS calls ~1.5 min, **Remotion 461 s** at concurrency 1, 22 s of video, 5.9 MB master). Free RAM at start 2.77 GB. Plan for ~8 min of render per 20-25 s reel: 2/day is fine, 3/day is the ceiling.
- **Estimated paid path (unverified):** Omni ~$0.15/s x two ~5 s hero clips = ~$1.50, or fal avatar ~$0.056/s = ~$0.56, plus ElevenLabs ~$0.0003/char x ~250 chars = ~$0.08. Both inside the $3.00 ceiling; real numbers replace these after the first paid clip.

## Known limits

- Neither paid video adapter has produced a clip; shapes are unverified (see `VENDORS.md`).
- Gemini TTS has no word timings (captions are spread by character weight) and ignores `voice.speed`; spoken pace measured at ~1.8 words/s (37 words = 20.7 s of speech in the fixture), so the fixture's 16 s target came out 22 s. Creative's `duration_s` budgets assume faster speech; the pipeline stretches beats to fit the audio rather than clipping it, which can push a reel past its +15% gate window. ElevenLabs pace is unmeasured.
- Stills reach the frame as a 1:1 image over a blurred backdrop (FLUX returns 1024x1024); the extra top and bottom bands carry the hook, tag and captions.
- Characters never appear fully lip-synced on the free path: Ken-Burns stills with voiceover.
