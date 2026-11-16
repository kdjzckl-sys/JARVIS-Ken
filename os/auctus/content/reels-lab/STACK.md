# Reel stack: Fable 5.2 plus open-source models (2026-11-15)

**Kenneth, 2026-11-15:**
- "make it a rule for Fable 5.2 to be used to the reels in house generation"
- "use fable 5.2 for the script, reel generation, editing with a stack of open source models as well"

## Who does what

| Layer | Runs on | Status |
|---|---|---|
| Concept, script, VO lines, captions, spec | **Fable 5.2** (`claude-fable-5-2`; an Agent call with `model: "fable"`) | Live. Enforced by `reel.py validate` through `author_model`. |
| Editing after render | **Fable 5.2** | Live from batch f2. See "The edit pass" below. |
| Speech check (ASR) | **faster-whisper `base.en`**, open source, on this box | Live. Optional upgrade: `small.en`, which hears proper names better ("Anthropic" came back as "Thoropik"). |
| Frames, recording, compositing, loudness | **Playwright Chromium + ffmpeg**, open source | Live. |
| Voice (TTS) | Gemini free tier, through forge's ai-baby-reels vendor. Not open source. | Live but flaky: about 1 in 3 takes leaks the style prompt, and some short or colon-led lines return no audio. |
| Voice, open source | **Kokoro-82M** (Apache-2.0 weights) through `kokoro-onnx` (MIT). Runs on the CPU and uses the onnxruntime already installed. | **Routed to ANVIL** (the vendor is forge's, and ultron gates the install): `os/auctus/routed/2026-11-15-kokoro-tts.md`. |
| Stills and b-roll | FLUX.1-schnell (Apache-2.0 weights) through Cloudflare Workers AI (`jarvis-reels/still-cli.mjs`) | **Not used for Auctus yet.** It is hosted, so the prompt leaves the box. The prompt holds no PII, but an Auctus workload class needs Kenneth's call. Kenneth also prefers "someone using it" footage over generic stills. |
| Music bed | Static `jarvis-reels/public/audio/auctus-bed.mp3` | Kept. MusicGen weights are CC-BY-NC (non-commercial), so they can't go in Auctus marketing. |
| Generated video | None | LTX-Video needs a GPU, and this box has none. |
| Open LLMs (hook variants, judging) | None | **Blocked for Auctus.** The revolver's egress guard still passes company + owner names (P1-1). REVOLVER.md bars any Auctus-adjacent payload until that is fixed. |

## Planned Kokoro use, once installed

- **Fallback voice.** When Gemini fails a scene twice (a leak or no audio), re-voice the WHOLE reel in Kokoro, so one reel never mixes two voices.
- **Head-to-head test.** Run the same f-batch spec through both engines. Kenneth picks by ear, because the "real people talk" bar from 11-07 is his.
- **The speech check** (faster-whisper) and the 30 s cap apply to both engines.

## The edit pass (Fable 5.2, every batch)

After TORQUE renders a reel, a Fable 5.2 agent reviews it. Its inputs:
- `sheet.png`;
- four mid-video frame grabs;
- `check.json`;
- `report.json`, which carries duration, LUFS and the recorder's WARN lines.

It edits the spec where something is off: a line too long for the cap, a pointer that misses, a scroll that lands wrong, or copy that implies a client claim. It then re-runs `validate`. TORQUE re-renders and QAs.

TORQUE never rewrites script or copy itself. It retries TTS takes, fixes renderer bugs, and runs the checks.
