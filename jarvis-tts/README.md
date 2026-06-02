# jarvis-tts

Local Piper TTS over HTTP for the jarvis-ui orb — the web-side equivalent of
jarvis-voice's local Piper backend. Lets the orb speak in a free, offline voice
instead of (and at no cost to) ElevenLabs.

## Run

Runs on the **jarvis-voice venv** (it already has `piper-tts` 1.4.2 + numpy +
onnxruntime; this dir only adds `fastapi` + `uvicorn`, already installed there):

```powershell
cd jarvis-tts
..\jarvis-voice\.venv\Scripts\python.exe -m uvicorn tts_server:app --host 127.0.0.1 --port 8001
```

Health check: `curl http://127.0.0.1:8001/health`

## Voices

Reads the models jarvis-voice already downloaded to
`~/.jarvis-voice/piper-models/` (currently `en_GB-alan-medium` — the default —
and `en_GB-northern_english_male-medium`). Override the location with
`JARVIS_TTS_VOICES_DIR` and the default voice with `JARVIS_TTS_DEFAULT_VOICE`.

## Endpoints

| Method | Path            | Purpose |
|--------|-----------------|---------|
| POST   | `/speak`        | WAV bytes, cached (two-tier: RAM LRU + disk). |
| POST   | `/speak/stream` | Raw int16 PCM, low-latency, uncached. |
| GET    | `/health`       | Health check. |
| GET    | `/voices`       | List available voices. |
| GET    | `/cache/stats`  | Cache hit/miss stats. |
| POST   | `/cache/clear`  | Wipe cache. |
| POST   | `/cache/warm`   | Pre-render phrases. |
| POST   | `/cache/evict`  | Disk eviction sweep. |

Canned phrases (in `WARMUP_PHRASES`) are pre-rendered on startup, so the orb's
common utterances ("Of course.", "One moment, Sir.") play with zero synthesis
latency. Cold synthesis of a fresh sentence is ~1–2s on CPU; cache hits are
instant.

## Piper 1.4.x note

Targets piper-tts 1.4.x: synthesis is chunk-based
(`synthesize(text, syn_config=SynthesisConfig(...))`), WAV via
`synthesize_wav(...)`. Params map to SynthesisConfig: `length_scale`,
`noise_scale`, `noise_w_scale` (renamed from the old `noise_w`), `volume`. The
old `synthesize_stream_raw` / `synthesize(text, wav_file, **kwargs)` APIs are
gone and are not used here.
