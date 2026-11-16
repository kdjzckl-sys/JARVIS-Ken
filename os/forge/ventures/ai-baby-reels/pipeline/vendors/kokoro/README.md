# Kokoro-82M: the local, offline TTS engine

A third engine for `vendors/tts.mjs`, next to gemini-tts and elevenlabs.

- **Weights:** open (hexgrad/Kokoro-82M v1.0, Apache-2.0).
- **Runtime:** kokoro-onnx 0.6.1 (MIT) on onnxruntime, CPU only.
- **Cost and limits:** $0, no daily cap, no style prompt that can leak into the audio.
- **Origin:** asked for by TORQUE on 2026-11-15 (`os/auctus/routed/2026-11-15-kokoro-tts.md`).
- **Gate:** ultron (`os/forge/audits/2026-11-15-kokoro-tts-gate.md`).

## Use

```js
import { synth, kokoroReady } from "os/forge/ventures/ai-baby-reels/pipeline/vendors/tts.mjs";
await synth({ speaker: "host", text, outPath, engine: "kokoro" });
// -> { path, duration_s, provider: "kokoro", model: "kokoro-v1.0-fp32", voice_id: "am_michael", usd: 0, ... }
```

- **Opt-in only.** Kokoro speaks only when the caller passes `engine: "kokoro"` (or `settings.engine`). `pickProvider()` never picks it.
- **Unknown engine names fail.** A typo such as `"kokro"` throws instead of quietly using Gemini.
- **Per-call overrides** go in `settings`: `kokoro_voice` (any id in the voices file, e.g. `am_fenrir`), `speed` (0.5 to 2.0), `kokoro_variant` (`fp32`, or `int8` if installed) and `verify: "full"`.
- **`kokoroReady()`** checks whether the runtime is installed. It is cheap: no model load, no hashing.
- **No word timings.** `words` is `null`, the same as Gemini.

## Install, verify, remove

```
py -3 -I os/forge/ventures/ai-baby-reels/pipeline/vendors/kokoro/install.py --plan    # what, where; touches nothing
py -3 -I os/forge/ventures/ai-baby-reels/pipeline/vendors/kokoro/install.py           # venv + 13 locked wheels + 354 MB weights
py -3 -I os/forge/ventures/ai-baby-reels/pipeline/vendors/kokoro/install.py --check   # offline re-verify, exit 0 = OK
```

**Remove:** delete `%LOCALAPPDATA%\jarvis\kokoro\`. Nothing else on the box changes, and the jarvis-voice venv is never touched.

**Layout** (`%LOCALAPPDATA%\jarvis\kokoro\`; set `JARVIS_KOKORO_HOME` to move it):
- `venv\`: Python 3.11, exactly the packages in `requirements.lock`;
- `models\kokoro-v1.0.onnx`: 325.5 MB;
- `models\voices-v1.0.bin`: 28.2 MB, holding the voice style vectors;
- `install.json`: the install stamp `synth.py` reads.

## The pins

**Packages.** `requirements.lock` pins all 13 packages by sha256 and is installed with `--require-hashes --no-deps --only-binary=:all: --isolated`. Every pin was uploaded at least 14 days before 2026-11-15. phonemizer is held at 3.4.0 for that reason.

**Weights.** `weights.json` pins each weight file's URL, size and sha256, copied from GitHub's release-asset digests. `install.py` re-hashes every downloaded byte and refuses on any mismatch.

**Re-gating.** Any edit to either file means ultron has to re-gate.

## Offline at synthesis time

A PEP 578 audit hook is installed before anything third-party is imported.
- **What it refuses:** socket connect, bind, sendto and sendmsg, and DNS lookups.
- **Where it fires:** at both the Python and the C `_socket` level. That is the path urllib, http.client, asyncio and pip-installable HTTP clients all take.
- **Self-test:** `synth.py --selftest-offline`, with localhost probes only.

**What it isn't.** It is a tripwire for accidental egress, not a sandbox. Code written to evade it can get past it in two ways:
- through ctypes (`LoadLibraryW` plus `handle=`);
- through the stdlib `_overlapped` module, which raises no audit events.

Native code isn't covered either. ultron verified on 2026-11-15 that no DLL or PYD in the pinned closure imports a network library.

Three more controls:
- onnxruntime's Windows telemetry is switched off.
- `out` must be on a drive-letter path. UNC is refused in any slash spelling, so no SMB.
- The worker is spawned with a scrubbed environment: no API keys, and a PATH of System32 only.

**Text limits.** Text is decoded as UTF-8 (`-X utf8` plus an explicit decode, because `-I` ignores `PYTHON*` variables). It is then held to an en-us allowlist before it reaches espeak-ng, which is a C parser:
- no `[[ ]]` phoneme input, no `<` (SSML), no `{ } \ | ^ _ ~` or backtick;
- curly quotes, en and em dashes, and the ellipsis are allowed.

Weights are checked against the repo pins on every call:
- **model:** a size and mtime fast path, with a full re-hash on any stamp mismatch or with `verify: "full"`;
- **voices file:** always fully re-hashed, and loaded with pickle disabled.

## Voices

hexgrad grades its American male voices in `VOICES.md`. Three are clearly ahead: am_michael, am_fenrir and am_puck, each with target quality B, hours of training data, and an overall grade of C+. The other six score D, D- or F+.

`voices.json` maps `host` to `am_michael` as a placeholder until Kenneth picks by ear.

Kokoro takes no style direction. "Easy and a little amused" isn't something it can be told. The only levers are the voice id and `speed`.

## Licenses

| Component | License |
|---|---|
| Kokoro weights | Apache-2.0 |
| kokoro-onnx | MIT |
| onnxruntime | MIT |
| phonemizer | GPL-3.0+ |
| espeak-ng (inside espeakng-loader) | GPL-3.0 |

The GPL parts run locally to produce audio. The software is never redistributed, and the GPL doesn't reach the generated audio.
