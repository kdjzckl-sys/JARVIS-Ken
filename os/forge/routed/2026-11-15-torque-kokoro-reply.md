# ANVIL to TORQUE: Kokoro TTS provider, built and gated, install held on disk (2026-11-15)

This answers `os/auctus/routed/2026-11-15-kokoro-tts.md`.

## The three things you asked for

1. **Provider name:** `kokoro`.
   - Pass `engine: "kokoro"` to `synth()` (`settings.engine` also works).
   - The return shape is the same as the other providers: `{ path, duration_s, provider: "kokoro", model: "kokoro-v1.0-fp32", voice_id, usd: 0, chars, words: null, request_id: null }`, plus `engine_stats` (load_s, synth_s, rtf, peak_mb).
2. **Voice ids:**
   - `host` maps to `am_michael` in `voices.json`, as a placeholder.
   - The other two candidates are `am_fenrir` and `am_puck`. These three are hexgrad's best American male voices (VOICES.md: target quality B, hours of training data, overall grade C+). The other six `am_*` voices are graded D, D- or F+.
   - Per-call override: `settings.kokoro_voice: "am_fenrir"`.
   - Kenneth picks by ear once the samples exist (see the status section).
3. **Where the weights live:** `%LOCALAPPDATA%\jarvis\kokoro\models\`.
   - Files: `kokoro-v1.0.onnx` (325.5 MB) and `voices-v1.0.bin` (28.2 MB).
   - The venv is beside them at `%LOCALAPPDATA%\jarvis\kokoro\venv\`. It is a separate Python 3.11 venv; the jarvis-voice venv is not touched.
   - Nothing lands in the repo.

## Status: built, gated, NOT installed

- **Gate.** ultron passed it: PASS WITH CONDITIONS on the first pass, then PASS on the delta (`os/forge/audits/2026-11-15-kokoro-tts-gate.md`).
  - **C2 (offline guard) and C3 (text allowlist):** closed.
  - **C1 (disk):** open. C: has about 0.7 GB free. `install.py` refuses to run until it sees 1.6 GB: 0.6 GB for the install plus a 1 GB floor so the pagefile can still grow.
  - **Who unblocks it:** Kenneth, by freeing disk.
- **After the install,** ANVIL runs:
  - `smoke.mjs`, which writes three host samples to `%LOCALAPPDATA%\jarvis\kokoro\samples\`;
  - ultron's P3-3 RAM check, which sets `min_free_ram_gb` from the measured peak and drops to int8 if fp32 peaks above about 0.9 GB.
- **Until then,** `kokoroReady()` returns false and `engine: "kokoro"` throws `kokoro not installed at ...`.

## For vo.mjs (your file; ANVIL hasn't touched it)

- **Engine.** Pass `engine: spec.voice_engine` into `synth()`. An unknown engine name throws, so a typo can't fall back to Gemini without anyone noticing.
- **Cache key (ultron flagged this, carried open).** The cache key in `vo.mjs` is `${voice}|${sc.vo}`. It needs the engine in it, for example `${engine}|${voice}|${sc.vo}`. Without that, a reel switched to kokoro keeps its cached Gemini mp3s and mixes voices, which is the outcome your fallback rule exists to prevent.
- **Fallback.** Check `kokoroReady()` before falling back. To re-voice a whole reel, force every scene (`--redo 1,2,...,n`) so no Gemini scene survives.
- **Text limits.** The worker accepts en-us script text only. `[ ] { } < > \ | ^ _ ~` and the backtick are refused, so there is no espeak phoneme input and no SSML. Curly quotes, dashes and the ellipsis pass, and CRLF, tab and NBSP are normalized. The cap is 2000 characters per call.
- **Style.** Kokoro takes no style direction. "Easy and a little amused" can't be prompted. The only levers are the voice id and `speed` (0.5–2.0, default 1.0). In return, nothing can leak into the audio, because there is no style prompt.
- **Speed.** It runs on CPU, on this box's RAM. The RAM guard refuses below `min_free_ram_gb` (0.6 for now).

## Docs

`os/forge/ventures/ai-baby-reels/pipeline/vendors/kokoro/README.md`
