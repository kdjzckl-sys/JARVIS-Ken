"""
Jarvis TTS Server — Piper-based local neural text-to-speech.

The web-orb equivalent of jarvis-voice's local Piper backend: gives the
jarvis-ui orb a fast, free, offline voice over HTTP so it doesn't depend on
(or bill against) ElevenLabs.

Features:
- LRU in-memory cache for hot phrases (instant playback)
- Persistent on-disk cache (survives restarts)
- Per-voice + per-params cache keys
- Cache stats and management endpoints
- Streaming synthesis for long responses
- Markdown/symbol preprocessing for TTS-friendly output

Usage:
  uvicorn tts_server:app --host 127.0.0.1 --port 8001
  (run from this dir, on the jarvis-voice venv which already has piper 1.4.2)

Endpoints:
  POST /speak              -> returns audio/wav bytes (cached)
  POST /speak/stream       -> streaming raw PCM (uncached, low-latency)
  GET  /health             -> health check
  GET  /voices             -> list loaded voices
  GET  /cache/stats        -> cache hit/miss stats
  POST /cache/clear        -> wipe cache
  POST /cache/warm         -> pre-render common phrases
  POST /cache/evict        -> run disk eviction sweep

NOTE on the Piper API: this targets piper-tts 1.4.x, where synthesis is
chunk-based — `synthesize(text, syn_config=SynthesisConfig(...))` yields
AudioChunks, and `synthesize_wav(text, wav_file, syn_config=...)` writes a
WAV. The older `synthesize(text, wav_file, **kwargs)` / `synthesize_stream_raw`
signatures do NOT exist in 1.4.x. Params map to SynthesisConfig fields:
length_scale, noise_scale, noise_w_scale (note the rename from noise_w), volume.
There is no `sentence_silence` in SynthesisConfig — it's dropped here.
"""

import io
import os
import re
import json
import time
import wave
import hashlib
import logging
import logging.handlers
import asyncio
from pathlib import Path
from functools import lru_cache
from collections import OrderedDict
from typing import Optional

import numpy as np
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import StreamingResponse, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from piper import PiperVoice
from piper.config import SynthesisConfig

# Log to both console (manual runs) and a rotating file (so the windowless
# autostart task, which runs under pythonw with no console, still leaves a trail).
_LOG_DIR = Path(__file__).parent / "runtime"
_LOG_DIR.mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.handlers.RotatingFileHandler(
            _LOG_DIR / "tts.log", maxBytes=2_000_000, backupCount=2, encoding="utf-8"
        ),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger("jarvis-tts")

# ── Configuration ─────────────────────────────────────────────────────
BASE_DIR    = Path(__file__).parent
CACHE_DIR   = BASE_DIR / "cache"
CACHE_DIR.mkdir(exist_ok=True)

# Reuse the voice models jarvis-voice already downloads to
# ~/.jarvis-voice/piper-models/. Override with JARVIS_TTS_VOICES_DIR.
VOICES_DIR = Path(
    os.environ.get("JARVIS_TTS_VOICES_DIR")
    or (Path.home() / ".jarvis-voice" / "piper-models")
)

# en_GB-alan-medium is already on disk from jarvis-voice's catalog.
DEFAULT_VOICE = os.environ.get("JARVIS_TTS_DEFAULT_VOICE", "en_GB-alan-medium")

# Cache tuning
MEMORY_CACHE_SIZE   = 64                # number of WAV blobs kept in RAM
DISK_CACHE_MAX_MB   = 500               # auto-evict oldest when over this
DISK_CACHE_MAX_AGE  = 60 * 60 * 24 * 30 # 30 days

# Jarvis cadence defaults. Maps to SynthesisConfig: noise_w -> noise_w_scale.
JARVIS_PARAMS = {
    "length_scale": 1.0,
    "noise_scale": 0.5,
    "noise_w": 0.7,
    "volume": 1.0,
}

# Phrases pre-rendered on startup for zero-latency replies
WARMUP_PHRASES = [
    "Of course.",
    "One moment, Sir.",
    "Right away.",
    "Understood.",
    "Apologies, Sir. Something went wrong.",
    "Good morning, Sir. How may I be of assistance?",
    "I'm afraid I can't help with that.",
    "Confirmed.",
    "Yes, Sir.",
    "No, Sir.",
]


# ── Voice loading (cached so we don't reload per request) ─────────────
@lru_cache(maxsize=4)
def load_voice(voice_name: str) -> PiperVoice:
    model_path  = VOICES_DIR / f"{voice_name}.onnx"
    config_path = VOICES_DIR / f"{voice_name}.onnx.json"

    if not model_path.exists():
        raise FileNotFoundError(f"Voice model not found: {model_path}")
    if not config_path.exists():
        raise FileNotFoundError(f"Voice config not found: {config_path}")

    log.info(f"Loading voice: {voice_name}")
    return PiperVoice.load(str(model_path), config_path=str(config_path))


# ── Text preprocessing ────────────────────────────────────────────────
_MARKDOWN_PATTERNS = [
    (re.compile(r"\*\*(.+?)\*\*"),     r"\1"),
    (re.compile(r"\*(.+?)\*"),         r"\1"),
    (re.compile(r"`(.+?)`"),           r"\1"),
    (re.compile(r"\[(.+?)\]\(.+?\)"),  r"\1"),
    (re.compile(r"#+\s*"),             ""),
    (re.compile(r"^[-*]\s+", re.M),    ""),
]

_SYMBOL_MAP = {
    "&": " and ",
    "@": " at ",
    "%": " percent",
    "°F": " degrees Fahrenheit",
    "°C": " degrees Celsius",
    "°": " degrees",
    "$": " dollars ",
    "€": " euros ",
    "£": " pounds ",
    "#": " number ",
}

_ABBREVIATIONS = {
    re.compile(r"\bDr\.",   re.IGNORECASE): "Doctor",
    re.compile(r"\bMr\.",   re.IGNORECASE): "Mister",
    re.compile(r"\bMs\.",   re.IGNORECASE): "Miss",
    re.compile(r"\bMrs\.",  re.IGNORECASE): "Misses",
    re.compile(r"\bSt\.",   re.IGNORECASE): "Saint",
    re.compile(r"\bvs\.",   re.IGNORECASE): "versus",
    re.compile(r"\bi\.e\.", re.IGNORECASE): "that is",
    re.compile(r"\be\.g\.", re.IGNORECASE): "for example",
    re.compile(r"\betc\.",  re.IGNORECASE): "et cetera",
    re.compile(r"\bw/o",    re.IGNORECASE): "without",
    re.compile(r"\bw/",     re.IGNORECASE): "with",
}

_WS_RE = re.compile(r"\s+")


def preprocess_for_tts(text: str) -> str:
    """Normalize text so Piper pronounces it naturally."""
    for pattern, replacement in _MARKDOWN_PATTERNS:
        text = pattern.sub(replacement, text)
    for symbol, replacement in _SYMBOL_MAP.items():
        text = text.replace(symbol, replacement)
    for pattern, replacement in _ABBREVIATIONS.items():
        text = pattern.sub(replacement, text)
    return _WS_RE.sub(" ", text).strip()


# ── Two-tier cache: memory (LRU) + disk (persistent) ──────────────────
class TTSCache:
    """
    Two-tier cache keyed by SHA256(text + voice + params).
    Tier 1: in-memory OrderedDict (LRU, fast)
    Tier 2: disk WAV files in CACHE_DIR (persistent, larger)
    """

    def __init__(self, mem_size: int = MEMORY_CACHE_SIZE):
        self.mem: "OrderedDict[str, bytes]" = OrderedDict()
        self.mem_size = mem_size
        self.hits_mem  = 0
        self.hits_disk = 0
        self.misses    = 0

    @staticmethod
    def make_key(text: str, voice: str, params: dict) -> str:
        payload = json.dumps(
            {"text": text, "voice": voice, "params": params},
            sort_keys=True,
        ).encode("utf-8")
        return hashlib.sha256(payload).hexdigest()

    def get(self, key: str) -> Optional[bytes]:
        # Memory hit
        if key in self.mem:
            self.mem.move_to_end(key)
            self.hits_mem += 1
            return self.mem[key]

        # Disk hit — promote to memory
        path = CACHE_DIR / f"{key}.wav"
        if path.exists():
            data = path.read_bytes()
            self._mem_put(key, data)
            os.utime(path, None)  # touch so eviction sees it as recently used
            self.hits_disk += 1
            return data

        self.misses += 1
        return None

    def put(self, key: str, data: bytes) -> None:
        self._mem_put(key, data)
        (CACHE_DIR / f"{key}.wav").write_bytes(data)

    def _mem_put(self, key: str, data: bytes) -> None:
        self.mem[key] = data
        self.mem.move_to_end(key)
        while len(self.mem) > self.mem_size:
            self.mem.popitem(last=False)

    def evict_disk(self) -> int:
        """Trim disk cache to size + age limits. Returns bytes freed."""
        files = [
            (p, p.stat().st_mtime, p.stat().st_size)
            for p in CACHE_DIR.glob("*.wav")
        ]
        freed = 0
        now = time.time()

        # Age-based eviction
        for path, mtime, size in files:
            if now - mtime > DISK_CACHE_MAX_AGE:
                path.unlink(missing_ok=True)
                freed += size

        # Size-based eviction (drop oldest first)
        remaining = sorted(
            [(p, m, s) for p, m, s in files if p.exists()],
            key=lambda x: x[1],
        )
        total = sum(s for _, _, s in remaining)
        limit = DISK_CACHE_MAX_MB * 1024 * 1024
        for path, _, size in remaining:
            if total <= limit:
                break
            path.unlink(missing_ok=True)
            total -= size
            freed += size

        return freed

    def clear(self) -> None:
        self.mem.clear()
        for p in CACHE_DIR.glob("*.wav"):
            p.unlink(missing_ok=True)
        self.hits_mem = self.hits_disk = self.misses = 0

    def stats(self) -> dict:
        disk_files = list(CACHE_DIR.glob("*.wav"))
        disk_bytes = sum(p.stat().st_size for p in disk_files)
        total = self.hits_mem + self.hits_disk + self.misses
        return {
            "memory_entries": len(self.mem),
            "memory_capacity": self.mem_size,
            "disk_entries": len(disk_files),
            "disk_size_mb": round(disk_bytes / 1024 / 1024, 2),
            "disk_limit_mb": DISK_CACHE_MAX_MB,
            "hits_memory": self.hits_mem,
            "hits_disk": self.hits_disk,
            "misses": self.misses,
            "hit_rate": round((self.hits_mem + self.hits_disk) / total, 3) if total else 0.0,
        }


cache = TTSCache()


# ── Synthesis core (piper-tts 1.4.x) ──────────────────────────────────
def _syn_config(params: dict) -> SynthesisConfig:
    """Build a SynthesisConfig from a JSON-able params dict.

    Note the field rename: the request/cache param `noise_w` maps to
    SynthesisConfig's `noise_w_scale` in 1.4.x.
    """
    return SynthesisConfig(
        length_scale=params.get("length_scale", JARVIS_PARAMS["length_scale"]),
        noise_scale=params.get("noise_scale", JARVIS_PARAMS["noise_scale"]),
        noise_w_scale=params.get("noise_w", JARVIS_PARAMS["noise_w"]),
        volume=params.get("volume", JARVIS_PARAMS["volume"]),
    )


def synthesize(text: str, voice_name: str, params: dict) -> bytes:
    """Run Piper and return a complete WAV file as bytes."""
    voice = load_voice(voice_name)
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wav_file:
        # 1.4.x: synthesize_wav writes header + frames into the wave object.
        voice.synthesize_wav(text, wav_file, syn_config=_syn_config(params))
    return buf.getvalue()


def resolve_params(req_length, req_noise, req_noise_w) -> dict:
    return {
        "length_scale": req_length  if req_length  is not None else JARVIS_PARAMS["length_scale"],
        "noise_scale":  req_noise   if req_noise   is not None else JARVIS_PARAMS["noise_scale"],
        "noise_w":      req_noise_w if req_noise_w is not None else JARVIS_PARAMS["noise_w"],
        "volume":       JARVIS_PARAMS["volume"],
    }


# ── FastAPI app ───────────────────────────────────────────────────────
app = FastAPI(title="Jarvis TTS", version="1.1.0")

app.add_middleware(
    CORSMiddleware,
    # The web orb runs on :3001. Allow it (and localhost variants); tighten
    # further in production / behind a tunnel.
    allow_origins=[
        "http://localhost:3001", "http://127.0.0.1:3001",
        "http://localhost:3000", "http://127.0.0.1:3000",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Cache", "X-Synthesis-Ms", "X-Sample-Rate", "X-Channels", "X-Sample-Width"],
)

# The web orb's local backend: TTS lives in this file; STT + brain are mounted
# from sibling modules so the orb talks to ONE local service (this one) for
# transcribe → respond → speak. Both import jarvis_voice lazily, so mounting
# them here is cheap (no model load until first request).
from stt import router as stt_router        # noqa: E402
from brain import router as brain_router     # noqa: E402
app.include_router(stt_router)
app.include_router(brain_router)


class SpeakRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)
    voice: str = Field(default=DEFAULT_VOICE)
    length_scale: Optional[float] = Field(default=None, ge=0.5, le=2.0)
    noise_scale: Optional[float]  = Field(default=None, ge=0.0, le=1.0)
    noise_w: Optional[float]      = Field(default=None, ge=0.0, le=1.0)
    no_cache: bool = Field(default=False, description="Skip cache for one-off variation")


class WarmupRequest(BaseModel):
    phrases: Optional[list[str]] = None
    voice: str = Field(default=DEFAULT_VOICE)


@app.on_event("startup")
async def startup():
    try:
        load_voice(DEFAULT_VOICE)
        log.info(f"Default voice {DEFAULT_VOICE} loaded from {VOICES_DIR}.")
    except FileNotFoundError as e:
        log.error(f"Startup failed: {e}")
        log.error(f"Expected voice files in: {VOICES_DIR}")
        return

    # Warm cache for canned phrases (non-blocking)
    asyncio.create_task(_warmup_cache(WARMUP_PHRASES, DEFAULT_VOICE))

    # Disk eviction sweep
    freed = cache.evict_disk()
    if freed:
        log.info(f"Disk cache eviction freed {freed / 1024:.1f} KB on startup.")


async def _warmup_cache(phrases: list, voice_name: str):
    params = resolve_params(None, None, None)
    rendered = 0
    for phrase in phrases:
        processed = preprocess_for_tts(phrase)
        key = TTSCache.make_key(processed, voice_name, params)
        if cache.get(key) is None:
            try:
                data = await asyncio.to_thread(synthesize, processed, voice_name, params)
                cache.put(key, data)
                rendered += 1
            except Exception as e:
                log.warning(f"Warmup failed for {phrase!r}: {e}")
    if rendered:
        log.info(f"Warmed cache with {rendered} phrases.")


@app.get("/health")
def health():
    return {"status": "ok", "default_voice": DEFAULT_VOICE, "version": "1.1.0"}


@app.get("/voices")
def list_voices():
    if not VOICES_DIR.exists():
        return {"voices": [], "dir": str(VOICES_DIR)}
    voices = sorted({f.stem.replace(".onnx", "") for f in VOICES_DIR.glob("*.onnx")})
    return {"voices": voices, "default": DEFAULT_VOICE, "dir": str(VOICES_DIR)}


@app.post("/speak")
async def speak(req: SpeakRequest, background: BackgroundTasks):
    text = preprocess_for_tts(req.text)
    if not text:
        raise HTTPException(400, "Text is empty after preprocessing.")

    params = resolve_params(req.length_scale, req.noise_scale, req.noise_w)
    key = TTSCache.make_key(text, req.voice, params)

    # Cache lookup
    if not req.no_cache:
        cached = cache.get(key)
        if cached is not None:
            return Response(
                content=cached,
                media_type="audio/wav",
                headers={
                    "X-Cache": "HIT",
                    "Content-Disposition": 'inline; filename="jarvis.wav"',
                },
            )

    # Miss — synthesize
    try:
        t0 = time.time()
        data = await asyncio.to_thread(synthesize, text, req.voice, params)
        elapsed_ms = int((time.time() - t0) * 1000)
    except FileNotFoundError as e:
        raise HTTPException(404, str(e))
    except Exception as e:
        log.exception("Synthesis failed")
        raise HTTPException(500, f"Synthesis failed: {e}")

    if not req.no_cache:
        cache.put(key, data)
        if (cache.hits_mem + cache.hits_disk + cache.misses) % 50 == 0:
            background.add_task(cache.evict_disk)

    log.info(f"Synthesized {len(text)} chars in {elapsed_ms}ms (voice={req.voice})")

    return Response(
        content=data,
        media_type="audio/wav",
        headers={
            "X-Cache": "MISS",
            "X-Synthesis-Ms": str(elapsed_ms),
            "Content-Disposition": 'inline; filename="jarvis.wav"',
        },
    )


@app.post("/speak/stream")
async def speak_stream(req: SpeakRequest):
    """Streaming raw PCM — low-latency, bypasses cache. Use for long, unique responses."""
    text = preprocess_for_tts(req.text)
    if not text:
        raise HTTPException(400, "Text is empty.")

    try:
        voice = load_voice(req.voice)
    except FileNotFoundError as e:
        raise HTTPException(404, str(e))

    params = resolve_params(req.length_scale, req.noise_scale, req.noise_w)
    syn_config = _syn_config(params)

    def chunk_generator():
        # 1.4.x: synthesize() yields AudioChunks. Convert each float32 frame to
        # little-endian int16 PCM (what browsers/AudioContext expect for raw).
        for chunk in voice.synthesize(text, syn_config=syn_config):
            arr = np.asarray(chunk.audio_float_array, dtype=np.float32)
            if arr.size == 0:
                continue
            pcm = (np.clip(arr, -1.0, 1.0) * 32767.0).astype("<i2")
            yield pcm.tobytes()

    return StreamingResponse(
        chunk_generator(),
        media_type="audio/x-raw",
        headers={
            "X-Sample-Rate": str(voice.config.sample_rate),
            "X-Channels": "1",
            "X-Sample-Width": "2",
        },
    )


@app.get("/cache/stats")
def cache_stats():
    return cache.stats()


@app.post("/cache/clear")
def cache_clear():
    cache.clear()
    log.info("Cache cleared.")
    return {"status": "cleared"}


@app.post("/cache/warm")
async def cache_warm(req: WarmupRequest):
    phrases = req.phrases or WARMUP_PHRASES
    await _warmup_cache(phrases, req.voice)
    return {"warmed": len(phrases), "voice": req.voice}


@app.post("/cache/evict")
def cache_evict():
    freed = cache.evict_disk()
    return {"freed_bytes": freed, "freed_kb": round(freed / 1024, 1)}
