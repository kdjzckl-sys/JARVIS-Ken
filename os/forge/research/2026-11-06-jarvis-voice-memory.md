# jarvis_voice.main memory: a startup commit, not a leak (ANVIL, 2026-11-06)

Routed by JARVIS on Kenneth's instruction ("make sure everything runs with zero lag or latency on the local host"):
`inbox/routed/2026-11-06-jarvis-voice-memory-leak.md`. `jarvis-voice/` is code no OS claims (forge owns `areas/jarvis-voice`, the
state folder), so ANVIL measured and wrote the patch, and **JARVIS applies it** (same split as the NVIDIA fix).

## Verdict
**There is no 1.5–2 GB/hour leak.** The daemon commits about 2.1 GB within 3 minutes of starting and then holds it flat. Only about
0.3 GB of that is ever resident. The other ~1.8 GB is reserved by two native libraries for thread pools and allocators and is
never touched, but it counts against the box's commit limit, and that is what has been squeezing everything else.

The hourly rate came from dividing the private bytes by uptime: 2,147 MB at 71 min looks like 1.8 GB/h, but it was already 2,146.6 MB
at 2.9 min (pid 17140, started 16:52:03, four samples 15 s apart, all flat). The 2,146/2,147 figures recur across instances because
it's the same fixed reservation every time. The ~2,450 instances add about 300 MB after real use (allocator caches growing with
decodes: the probe showed +120 MB after three decodes).

## Measured (the daemon's own imports and models, no mic, no hotkey; venv python 3.11; 14 logical CPUs)
| step | default env | capped env |
|---|---|---|
| `import jarvis_voice.main` | 478 MB | 60 MB |
| + scipy (second OpenBLAS copy) | 946 MB | 110 MB |
| + `WhisperModel("base.en", cpu, int8)` | 1,980 MB | 237 MB |
| + openwakeword `hey_jarvis` + one predict | 2,053–2,170 MB | **296–355 MB** |
| resident (working set) at the end | ~380 MB | ~340 MB |

Two causes:
1. **OpenBLAS (numpy's and scipy's copies)** commits ~32 MB per worker thread, per copy. Measured 15 → 112 MB (numpy, 1 → 4
   threads) and 433 MB at the default 14. That's about 0.85 GB for both copies, for a voice daemon that multiplies small arrays.
2. **ctranslate2's Intel MKL backend** commits about 0.9 GB loading Whisper base.en int8 (a roughly 75 MB model). `cpu_threads`
   doesn't change it, and `MKL_DISABLE_FAST_MM=1` doesn't either. `CT2_USE_MKL=0` (ctranslate2's non-MKL backend) does:
   1,144 → 237 MB.

**Accuracy and speed with the fix applied in-process** (exactly as the patch does it). A dictated test clip (Windows TTS, about 10 s:
"Hey Jarvis, draft an email to the Acme team saying the pilot starts Monday at nine thirty, and remind me to call Dana about the
intake form before Friday.") transcribed **word for word the same** under both settings. Private bytes went 2,110 → 296 MB; decode
time was 2.32 s vs 2.50 s, best of 3, within noise on a loaded box. On a 5 s noise clip: 1.64 s default, 1.32–1.41 s capped.

## The patch (JARVIS applies; `jarvis-voice/jarvis_voice/main.py`, right after `from __future__ import annotations`, line 9)
```python
import os as _os

# Commit, not a leak (ANVIL 2026-11-06, os/forge/research/2026-11-06-jarvis-voice-memory.md): at the defaults
# this process commits ~2.1 GB within 3 minutes of start and holds it flat; only ~0.3 GB is ever resident.
#   - numpy's and scipy's OpenBLAS each commit ~32 MB per worker thread (14 logical CPUs -> ~0.85 GB)
#   - ctranslate2's Intel MKL backend commits ~0.9 GB loading Whisper base.en int8
# Capped: 2,110 MB -> 296 MB private, same transcript on a dictated test clip, decode time within noise.
# setdefault, so an explicit env value still wins. Must run before anything imports numpy.
for _k, _v in (("OPENBLAS_NUM_THREADS", "1"), ("CT2_USE_MKL", "0"), ("OMP_NUM_THREADS", "4")):
    _os.environ.setdefault(_k, _v)
```
It must stay above line 20 (`import pystray`; PIL and the jarvis_voice modules import numpy). `jarvis_voice/__init__.py` imports
nothing heavy, so `-m jarvis_voice.main` sets these before numpy loads. Verified: the probe set them the same in-process way.

Optional, same file family: `semantic_index.py:249` builds `TextEmbedding(..., threads=os.cpu_count())`, which would be another
14-thread onnxruntime session. It fails today at the Hugging Face download on every start (7 times on 11-06), so it costs nothing
now, but if the download ever works, `threads=2` is plenty for an index.

## Result (JARVIS applied the patch at 17:11)
558 MB private at +3.6 min, **561 MB at +78 min: flat**, down from 2,146 MB. Box commit went 89.8 → 82.4 %. The live daemon sits
above the probe's ~0.3-0.45 GB because it also loads the channels, orchestrator and TTS. Still owed: one "Hey Jarvis" transcript
(Kenneth). The stopgap question is moot: there is nothing growing to restart.

## Verify after applying
Restart the daemon (`Stop-ScheduledTask` / `Start-ScheduledTask JarvisVoice`), then read `PrivateMemorySize64` of the
`cpython-3.11` pythonw (the real interpreter, not the 1 MB venv launcher) at +3 min (expect ~0.3–0.45 GB, not 2.1) and at +60 min
(expect flat). Say "Hey Jarvis" once and check one transcript.

## The stopgap question (Kenneth's)
With the fix there is nothing to restart for: the commit is fixed at start and doesn't grow with time. ANVIL recommends **no
scheduled restart**. If the +60 min reading after the fix grows by more than ~200 MB, the fallback is a memory-ceiling self-restart
in the daemon (restart above, say, 1 GB private), which costs nothing when it isn't needed. An hourly restart would drop the wake word
for ~40 s every hour, for no memory benefit.

## The 11:25 restart: UNKNOWN, evidence recorded
The previous instance (started 10:40) logged its wake-word heartbeat every 5 s up to `11:25:29`, then nothing: no shutdown line, no
traceback. The next one started `11:26:11` (pid 20868). There's no Application Error, Windows Error Reporting or Resource-Exhaustion
event between 11:24:30 and 11:27, and no voice/kill/restart line in `runtime/` or keeper logs. The Task Scheduler operational log is
**disabled** on this box, so the task's own stop/start can't be read back. Pattern: an external termination (TerminateProcess, e.g.
a Stop-Process or an End-Task), not a Python exception and not a logged native crash. To catch the next one: enable the Task
Scheduler operational log (admin, Kenneth: `wevtutil sl Microsoft-Windows-TaskScheduler/Operational /e:true`), and have whoever
restarts the daemon log a line.
