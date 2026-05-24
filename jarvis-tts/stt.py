"""STT endpoint — local Whisper transcription for the web orb.

Accepts a WAV upload (the orb builds one from the browser VAD's captured
speech segment) and returns the transcript using the same faster-whisper
backend + settings the desktop daemon uses. No cloud STT.
"""
from __future__ import annotations

import io
import logging
import sys
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np
from fastapi import APIRouter, HTTPException, Request

log = logging.getLogger("jarvis-tts.stt")

_JV_DIR = Path(__file__).resolve().parent.parent / "jarvis-voice"
if str(_JV_DIR) not in sys.path:
    sys.path.insert(0, str(_JV_DIR))

router = APIRouter()

_TARGET_SR = 16000  # faster-whisper expects 16 kHz float32


@lru_cache(maxsize=1)
def _transcriber():
    from jarvis_voice.config import load_config
    from jarvis_voice.transcriber import make_transcriber

    cfg = load_config(_JV_DIR / "config.yaml")
    log.info("Loading Whisper backend: %s / %s", cfg.whisper.backend, cfg.whisper.model)
    return make_transcriber(cfg.whisper)


def _wav_to_mono_f32(raw: bytes) -> tuple[np.ndarray, int]:
    """Decode WAV bytes → (float32 mono in [-1,1], sample_rate)."""
    try:
        with wave.open(io.BytesIO(raw), "rb") as w:
            sr = w.getframerate()
            n = w.getnframes()
            channels = w.getnchannels()
            width = w.getsampwidth()
            frames = w.readframes(n)
    except wave.Error as e:
        raise HTTPException(400, f"bad WAV: {e}")

    if width == 2:
        audio = np.frombuffer(frames, dtype="<i2").astype(np.float32) / 32768.0
    elif width == 4:
        audio = np.frombuffer(frames, dtype="<i4").astype(np.float32) / 2147483648.0
    elif width == 1:
        audio = (np.frombuffer(frames, dtype=np.uint8).astype(np.float32) - 128.0) / 128.0
    else:
        raise HTTPException(400, f"unsupported sample width: {width}")

    if channels == 2:
        audio = audio.reshape(-1, 2).mean(axis=1)
    return audio, sr


def _resample_to_16k(audio: np.ndarray, sr: int) -> np.ndarray:
    """Linear resample to 16 kHz. The orb sends 16 kHz (Silero VAD), so this is
    usually a no-op; it just makes the endpoint robust to other rates."""
    if sr == _TARGET_SR or audio.size == 0:
        return audio
    duration = audio.shape[0] / float(sr)
    tgt_n = int(round(duration * _TARGET_SR))
    if tgt_n <= 0:
        return np.zeros(0, dtype=np.float32)
    src_t = np.linspace(0.0, duration, num=audio.shape[0], endpoint=False)
    tgt_t = np.linspace(0.0, duration, num=tgt_n, endpoint=False)
    return np.interp(tgt_t, src_t, audio).astype(np.float32)


@router.post("/transcribe")
async def transcribe(request: Request):
    """Raw WAV body in → {"text": "..."} out."""
    raw = await request.body()
    if not raw:
        raise HTTPException(400, "empty body")

    audio, sr = _wav_to_mono_f32(raw)
    audio = _resample_to_16k(audio, sr)
    if audio.size == 0:
        return {"text": ""}

    try:
        text = _transcriber().transcribe(audio, _TARGET_SR)
    except Exception as e:
        log.exception("Transcription failed")
        raise HTTPException(500, f"stt error: {e}")
    return {"text": text}
