"""Transcribe reel VO clips on-box with faster-whisper (word timestamps). No network, no model call.

Runs under the jarvis-voice venv (it has faster-whisper and the cached base.en model):
  jarvis-voice/.venv/Scripts/python.exe -I bin/auctus/reels/asr.py base.en <clip.mp3> ...
Writes asr.json next to the first clip: {"s1": [{"w": "word", "s": 0.12, "e": 0.40}, ...], ...}
"""
import json
import os
import sys

from faster_whisper import WhisperModel

model_name = sys.argv[1]
clips = sys.argv[2:]
m = WhisperModel(model_name, device="cpu", compute_type="int8", cpu_threads=2)
out = {}
for clip in clips:
    segs, info = m.transcribe(clip, language="en", word_timestamps=True, vad_filter=False, beam_size=5)
    words = []
    for s in segs:
        for w in s.words or []:
            words.append({"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)})
    key = os.path.splitext(os.path.basename(clip))[0]
    out[key] = words
    print(f"{key} [{info.duration:.2f}s] " + " ".join(x["w"] for x in words))
with open(os.path.join(os.path.dirname(clips[0]), "asr.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
