# Vendor probe results (2026-11-04, B2 generation pipeline)

Probed with `node pipeline/probe.mjs` plus one minimal call per paid path. No key was printed or put in a URL (headers only). **Spend so far: $0.00** (`spend.log` does not exist yet).

## Verdict

| Need | Vendor | Reachable? | Used today |
|---|---|---|---|
| Hero clip (lip-synced video) | Gemini Omni | **No: billing not enabled** | no |
| Hero clip | fal.ai Kling avatar class | **No: no `FAL_KEY` on the box** | no |
| Voices | ElevenLabs | **No: stored key is a key ID, not a secret key** | no |
| Voices | Gemini TTS (free tier) | Yes, ~10 requests/day per model | **yes** (5-model chain) |
| Voices | Kokoro-82M, local ONNX (added 2026-11-15, `vendors/kokoro/README.md`) | Offline, $0, no cap. Opt-in: `engine: "kokoro"` | install gated by ultron (`os/forge/audits/2026-11-15-kokoro-tts-gate.md`) |
| Stills | Cloudflare FLUX.1-schnell via `jarvis-reels/stills.mjs` | Yes | **yes** |
| Stills with reference-image conditioning | Gemini image models | **No: free tier limit 0** | no |
| Hero clip (any) | Higgsfield (Claude connector) | 1.64 credits, free plan: not viable, and not callable from `make.mjs` | no |

The acceptance test therefore ran on the free path and produced **no paid clip** (`renders/_acceptance/result.json`). Vendor ranking by evidence is not possible yet; it needs the purchase below.

## (a) Gemini key

- The key in `jarvis-voice/.env` is `GOOGLE_API_KEY_MERCEDES` (there is no `GEMINI_API_KEY` entry). `lib/common.mjs geminiKey()` falls back to it. `GOOGLE_API_KEY_FERRARI` was deliberately not touched (another agent's key).
- `GET /v1beta/models` with header `x-goog-api-key`: HTTP 200, 60 models.
- Video-capable: `gemini-omni-1.1-flash`, `gemini-omni-flash-preview` (both `generateContent`, 131k in / 65k out tokens). No Veo ids are listed (Veo 3.1 Preview ended 2026-10-22).
- **Billing check:** one minimal `generateContent` call on `gemini-omni-1.1-flash` returned `429 RESOURCE_EXHAUSTED ... generate_content_free_tier_requests, limit: 0`. The key is on the free tier and Omni has zero free quota, so the project has no billing. Stopped there, per the brief.
- Image models (`gemini-2.5-flash-image`, `gemini-3.1-flash-image`, `gemini-3.1-flash-lite-image`): same `limit: 0` 429.
- **TTS works on the free tier but is capped at 10 requests/day per model** (observed `limit: 10 ... per day` on `gemini-3.8-flash-tts`). `pipeline/vendors/tts.mjs` walks `gemini-3.8-flash-tts`, `gemini-3.8-flash-lite-tts`, `gemini-3.1-flash-tts-preview`, `gemini-2.5-flash-preview-tts`, `gemini-2.5-pro-preview-tts` and moves on when a model's daily bucket is empty. That is roughly 5-8 reels/day of dialogue, enough for the 2/day plan, but it is a free-tier courtesy, not a production dependency.

## (b) ElevenLabs

- `ELEVENLABS_API_KEY` in `jarvis-voice/.env` returns HTTP 400: *"API key ID used as API key - only valid API keys can be used. API keys start with 'sk_'."* So the stored value is a key **ID**. Subscription tier, remaining characters and commercial-use rights could not be read.
- Commercial use needs Starter or above (STRATEGY section 4). The free plan does not permit it.
- Voice Design code (`pipeline/voices.mjs`) is written from the briefs in `characters.md` but **unexercised**: it only runs when the key starts with `sk_`.
- TTS code (`/v1/text-to-speech/{id}/with-timestamps`, real word timings for captions) is also unexercised.

## (c) Free stills

- `~/.cf_account` and `~/.cf_token` exist; `stills.mjs` works (19 candidate stills + 5 fixture stills generated, $0).
- Pollinations is licence-rejected in this repo (2026-08-22); not used.
- FLUX.1-schnell via this path is **text-only, 1024x1024, no seed, no reference image**. Character consistency comes from the verbatim look prompts only, and `styled()` in `stills.mjs` appends `cinematic, dark, minimal, high contrast, premium` to every prompt.

## The exact purchase (pick one; A is the better test)

- **A. Enable billing on the Google AI Studio project behind `GOOGLE_API_KEY_MERCEDES`** (prepaid credits, $10-20 covers the <= $10 acceptance test plus the first reels). Unlocks Omni (native voiced clips) and Gemini image models (reference-image consistency), and removes the TTS daily cap. Then run `node pipeline/acceptance.mjs`.
- **B. fal.ai, $10-20 credits**, create an API key, add `FAL_KEY=...` to `C:\Users\lionelke\AppData\Local\jarvis\ai-baby-reels\secrets.env`. Enables the audio-driven avatar adapter (lip-syncs to our own TTS, so voices stay consistent across hero and still beats).
- **C. ElevenLabs Starter ($5/mo) or above**, create a secret key (starts `sk_`), add `ELEVENLABS_API_KEY=sk_...` to the same `secrets.env` (it overrides the jarvis-voice value), then `node pipeline/voices.mjs`. This is required for the venture whatever else is chosen: commercial-use rights and no daily cap.

Both video adapters' request/response shapes are written from vendor docs and are **unverified until the first paid call succeeds**. Their per-second prices in `vendors/video.mjs` (`$0.15/s` Omni, `$0.0562/s` fal) are estimates; replace them with the measured number after the first clip.
