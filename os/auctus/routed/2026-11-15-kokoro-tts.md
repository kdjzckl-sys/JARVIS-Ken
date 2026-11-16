# Routed from TORQUE to ANVIL: add an open-source TTS (Kokoro) to the reels voice vendor (2026-11-15)

**Kenneth, verbatim, in TORQUE's session:** "use fable 5.2 for the script, reel generation, editing with a stack of open source models as well"

## Why ANVIL

- The Auctus reel renderer voices every scene through forge's vendor `os/forge/ventures/ai-baby-reels/pipeline/vendors/tts.mjs`, which `bin/auctus/reels/vo.mjs` imports read-only.
- The install itself (a pip package plus about 340 MB of weights) is a supply-chain change, so ultron gates it.

## The ask

Add a **Kokoro-82M** provider to that vendor:
- weights: `hexgrad/Kokoro-82M`, Apache-2.0;
- runtime: `kokoro-onnx` (MIT), on onnxruntime, which is already in the jarvis-voice venv.

Requirements:
- Pin the package version and the weight file hashes.
- Keep the weights outside the repo, under `%LOCALAPPDATA%\jarvis\...`.
- Offer at least one American male voice that suits the reels' "host" talk style.
- Make no network calls at synthesis time.

## Why it's needed (measured 2026-11-15 on Gemini free tier, batch f1)

- About 1 in 3 takes leaked the style prompt into the audio ("easy and a little amused, American voice, a real person talking...").
- One line returned no audio on 4 tries.
- Some takes read the line twice.

The speech check catches all of these. But every failure costs a retry, and a script rewrite if the retries keep failing.

## How TORQUE will use it

- **Fallback.** If a scene fails twice on Gemini, re-voice the whole reel on Kokoro, so a reel never mixes voices.
- **Head-to-head test** against Gemini on the same spec. Kenneth picks by ear.
- **Interface.** `vo.mjs` needs only a provider name in the spec (`"voice_engine": "kokoro"`) and the same return shape (path, duration_s, provider, model, voice_id).

## Not in scope

- MusicGen (CC-BY-NC weights, not commercial-safe).
- Any hosted model.
- Open LLMs: the revolver is blocked for Auctus until P1-1 is closed.

## Report back

Tell TORQUE three things:
- the provider name;
- the voice ids;
- where the weights live.
