# jarvis-voice

Two parallel paths into the JARVIS vault, running from one tray daemon:

1. **Say "Hey Jarvis"** → JARVIS wakes, opens the cockpit UI in Chrome, and reads a brief overview of your day in a British voice. Returns to idle.
2. **Hold a hotkey** → records while held, transcribes locally with Whisper, routes the text to the right vault file. Releases → written.

Everything local. Wake-word detection via openWakeWord (offline ML), STT via local Whisper, TTS via local Piper. No cloud anywhere.

## Install (Windows)

```powershell
cd jarvis-voice
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy config.example.yaml config.yaml
notepad config.yaml
```

The faster-whisper / CUDA situation:

- **CPU (default)**: nothing extra. `base.en` + `int8` runs near real-time. Keep `device: "cpu"`.
- **GPU (NVIDIA)**: install CUDA 12.x + cuDNN 9.x, then set `device: "cuda"` and `compute_type: "float16"`. `medium.en` becomes practical.

## TTS backend

Two backends, picked in `config.yaml` → `tts.backend`:

### `piper` (default) — neural, offline, British male

Recommended. Microsoft removed George Desktop from Windows 11, so SAPI gives you Hazel (female) only. Piper has multiple British male voices that sound like real humans, fully offline.

On first run the chosen voice's model is auto-downloaded (~60 MB) to:

```text
%USERPROFILE%\.jarvis-voice\piper-models\
```

Available voices (see `tts_piper.py:PIPER_VOICES` to add more):

| `piper_voice` | What it sounds like |
| --- | --- |
| `alan` | British male, calm, London-ish — closest fit to movie JARVIS in spirit |
| `northern` | British male, Northern English accent |
| `southern-female` | British female, Southern English accent |

### `sapi` — Windows SAPI5 via pyttsx3

Free, instant, no download. On Windows 11 you get **Microsoft Hazel Desktop (en-GB)** after installing the English (UK) language pack via PowerShell:

```powershell
# in an Administrator PowerShell
Install-Language en-GB
```

If `Install-Language` errors with code `0x80070774` ("partially installed"), it usually still got Hazel through — verify with:

```powershell
Add-Type -AssemblyName System.Speech
(New-Object System.Speech.Synthesis.SpeechSynthesizer).GetInstalledVoices() | ForEach-Object { $_.VoiceInfo } | Format-Table Name, Culture
```

You want `Microsoft Hazel Desktop` listed. Then set in config:

```yaml
tts:
  backend: "sapi"
```

### Verify

```powershell
python -m jarvis_voice.main --once
```

The log shows which backend booted and which voice was selected. The briefing plays once and exits.

## Run

```powershell
python -m jarvis_voice.main
```

A tray icon appears. Both paths are now active.

### Wake-word path

Say **"Hey Jarvis"**. JARVIS:

1. Pauses listening (so its own audio doesn't re-trigger)
2. Opens the cockpit (`http://localhost:3001`) in Chrome
3. Reads compass + today + inbox count
4. Speaks the briefing through Northern (Piper)
5. Resumes listening after a 6-second cooldown

The wake-word model is `hey_jarvis` from openWakeWord — a small (~5 MB) pretrained neural classifier. First run downloads the model automatically.

Tray menu → **Test briefing** fires a briefing without saying the wake word. Use it while tuning the script.

### Hotkey path

Two hotkeys, two routing modes:

| Hotkey (hold) | Routing |
| --- | --- |
| **Ctrl+Alt+J** (quick) | Everything → `inbox.md` with timestamp |
| **Ctrl+Alt+K** (directed) | First word(s) decide: see table below |

Directed routing:

| You say… | Lands in… |
| --- | --- |
| `park <area> <anything>` | `areas/<area>/parked.md` under `## Voice notes` |
| `<area>: <thing>` | `areas/<area>/state.md` under `## Recent context` |
| `<area> note <thing>` | `areas/<area>/state.md` under `## Recent context` |
| `decide <thing>` / `decision <thing>` | `inbox.md` tagged `[DECISION]` |
| `<area> <thing>` (bare) | best-effort match: `state.md` |
| anything else | `inbox.md` tagged `[UNROUTED]` |

Area names are read from `<vault>/areas/` at runtime — not hardcoded. The matcher is tolerant (handles "alt ego" / "alt-ego" / "altego").

If you don't want the capture path at all, set `hotkeys.enabled: false` in `config.yaml`. The daemon will skip loading Whisper (saves ~250 MB of memory + 2s of startup).

## What this trades off vs the original v1 spec

Your day-1 spec for this layer said: no always-listening mic, no talk-back, no briefings. This combined build reverses all three on your explicit request. Both paths now coexist:

| Day-1 rule | This build |
| --- | --- |
| Mic only hot while hotkey held | Mic always on for wake-word detection |
| Vault is write-only target | Both paths — briefing reads vault, capture writes |
| No personality, no wake word | "Hey Jarvis" → talks back |
| Scope: capture only | Scope: capture + briefing + browser open |

If you ever want to revert any of these (disable the wake-word path at night, etc.), the daemons are independent — `hotkeys.enabled: false` kills capture; deleting the `BriefingDaemon.start()` call in `main.py` kills the listener.

## Tuning the wake word

```yaml
wake_word:
  model: "hey_jarvis"      # try "alexa" if "Hey Jarvis" doesn't match your accent
  threshold: 0.50          # 0.40 = sensitive (more false fires); 0.60 = strict
  cooldown_s: 6.0          # post-wake silence so own audio doesn't re-trigger
```

The terminal log prints `[wake] 5s top score for 'hey_jarvis'=X.XXX threshold=0.50` every 5 seconds. Watch the score climb when you say "Hey Jarvis" — if your peak hits e.g. 0.42, drop threshold to 0.35 or speak louder/closer.

## Tuning the voice

```yaml
tts:
  preferred_voices: ["George", "Hazel", "Susan", "en-GB"]
  rate: 175    # 165 = unhurried JARVIS pace; 190 = brisker
  volume: 0.95
```

## Architecture (one paragraph)

`main.py` boots a tray icon, a `BriefingDaemon` (which owns the continuous-listening `ClapListener` and the `TTS`), and — if `hotkeys.enabled` — a `CaptureDaemon` (which owns a separate one-shot `Recorder` and the lazy-loaded `Transcriber`) plus a `pynput.keyboard.Listener` for hotkey events. The two daemons share the `Pill` indicator and the `vault.append(...)` writer. Clap events → `BriefingDaemon._on_wake()` → pause listener → build briefing → TTS → resume. Hotkey press → spawn worker → start recorder. Hotkey release → spawn worker → stop recorder → transcribe → route → append. Both audio paths use independent `sounddevice` streams; sounddevice handles multiplexing the same device.

## Run on startup

Task Scheduler → Create Basic Task → At log on → `pythonw.exe -m jarvis_voice.main --config <full-path>` with "Start in" the project folder.

## Three things to know

1. **Default model + voice + latency.** `base.en` on CPU with `int8` for STT; SAPI `George` (or `Hazel` if you didn't install George) for TTS. STT post-release latency: ~1–2s for 10s of audio on a modern CPU desktop. Briefing TTS: depends on length, usually 4–12 seconds of speech for the standard sections. Tell me your GPU and I'll sharpen the STT number.
2. **Most likely failure modes.**
   - **Wake-word path**: false-wake on speech that sounds like "Hey Jarvis" — TV dialogue, podcasts, people on calls. Mitigation: raise `wake_word.threshold` to 0.60 or 0.65.
   - **Hotkey path**: a Syncthing `.sync-conflict-…` file when a vault append collides with a remote write applying at the same instant. The retry-on-lock handles transient locks; this is the rare race where both wrote different bytes. Mitigation: a `/morning` step that greps for sync-conflict files.
3. **One thing deliberately NOT in this build.** Voice-triggered slash commands ("Hey Jarvis, run /morning"). The wake word currently fires a fixed sequence — open Chrome + speak briefing. Letting "Hey Jarvis" be followed by an arbitrary command would require: a post-wake STT step, intent parsing, conversation state, slot-filling for ambiguity, and a dispatcher into the vault's slash commands. That's a third app. The current behavior is sharp on purpose: "Hey Jarvis" = morning briefing, hotkey = capture, type `/foo` in Claude Code = everything else.
