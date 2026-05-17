# JARVIS Voice Layer — Windows capture client

You are a senior full-stack engineer. We're building the voice input layer for my JARVIS Life OS. This is a NEW repo, separate from the JARVIS vault. Call it `jarvis-voice`.

## The one job this does

Voice-to-text capture, fast and frictionless. I hold a hotkey, talk, release, and what I said lands in the right file in my JARVIS vault. That's it. This is NOT a conversational assistant — it does not talk back, it does not read me briefings, it does not hold a dialogue. It is a microphone wired to my vault. The reason it exists: the highest-friction moments in my system are `/capture` and `/park` — the moments I have a thought and the friction of opening a terminal and typing kills the ritual. Voice removes that friction. Keep the scope exactly this tight.

## Context

- This runs on my **Windows** machine. My JARVIS vault and main infra live on a Mac Mini, but the vault is **synced to this Windows machine via Syncthing** — so from this app's perspective, the vault is just a local folder path. Writing to it locally is enough; Syncthing propagates it to the Mac Mini.
- Speech-to-text is **local Whisper** — `whisper.cpp` or `faster-whisper`, running on the Windows machine. Nothing leaves the device. I handle sensitive Glitched/financial/personal material and verbal thoughts about it should never hit a third-party API.
- Trigger is a **global hotkey** — hold to record, release to stop and transcribe. Not a wake word. I talk to JARVIS when I decide to, not whenever a daemon thinks it heard its name. This matches the "deliberate access" discipline in the rest of my system.
- I'm comfortable with Python. A Python app is fine here — this doesn't need to be fancy.

## Architecture

```
jarvis-voice/
├── jarvis_voice/
│   ├── __init__.py
│   ├── main.py            # entry point, hotkey listener, orchestration
│   ├── recorder.py        # mic capture while hotkey held
│   ├── transcriber.py     # local Whisper wrapper
│   ├── router.py          # decides which vault file the text goes to
│   ├── vault.py           # reads/writes the synced vault folder
│   └── config.py          # config loading
├── config.example.yaml
├── requirements.txt
└── README.md
```

## How it works, step by step

1. **Idle:** app runs in the background (system tray icon is fine, but no notifications, no always-listening mic). Registers a global hotkey.
2. **Hotkey pressed and held:** start capturing audio from the default mic. Show a minimal visual indicator that it's recording — a small tray state change or a tiny always-on-top pill that says "● recording". Nothing more.
3. **Hotkey released:** stop capture. Run the audio through local Whisper. Show "transcribing…" briefly.
4. **Route the text:** this is the important part — see routing logic below.
5. **Write to vault:** append the transcribed text to the chosen vault file with a timestamp. Show a 2-second confirmation: "→ inbox.md" or "→ areas/glitched/parked.md" so I know where it went.
6. **Back to idle.**

## Routing logic

The transcribed text needs to go somewhere in the vault. Two modes, switchable by which hotkey I press:

**Hotkey 1 — quick capture (default).** Everything goes to `inbox.md` in the vault root, appended with a timestamp:
```markdown
- [2026-05-14 14:32] <transcribed text>
```
This is the zero-thought path. Talk, it lands in inbox, `/morning` routes it later. This should be the hotkey I reach for 90% of the time.

**Hotkey 2 — directed capture.** The transcription starts with an area name or keyword, and the router sends it to that area's `parked.md` or `state.md`. Logic:
- If the text starts with "park <area>" → append the rest to `areas/<area>/parked.md` under a `## Voice notes` section with timestamp.
- If the text starts with "<area> note" or just "<area>:" → append the rest to `areas/<area>/state.md` under `## Recent context` with timestamp.
- If it starts with "decide" or "decision" → append to `inbox.md` but tagged `[DECISION]` so `/morning` knows to route it to a `/decide` flow.
- If the router can't confidently match an area → fall back to `inbox.md` and note in the confirmation that it wasn't routed.

The area list to match against (read these as folder names from the vault's `areas/` directory, don't hardcode — but for reference the areas are): glitched, grizzle, school, training, nutrition, finances, network, clubs, internships, family, learning.

Keep the matching simple — fuzzy match the first word or two against folder names. Don't build an NLP classifier. If it's ambiguous, inbox is always the safe fallback.

## Config (config.example.yaml)

```yaml
vault_path: "C:/Users/aaron/jarvis"   # the Syncthing-synced vault folder
whisper:
  backend: "faster-whisper"            # or "whisper.cpp"
  model: "base.en"                     # base.en is fast and fine for capture; medium.en if accuracy matters more
  device: "cuda"                       # "cpu" if no GPU
hotkeys:
  quick_capture: "ctrl+alt+j"
  directed_capture: "ctrl+alt+k"
indicator:
  style: "pill"                        # "pill" = tiny always-on-top widget, "tray" = tray icon only
```

## What I want you to build, in order

1. Scaffold the repo.
2. `recorder.py` — mic capture using `sounddevice` or `pyaudio`. Records to an in-memory buffer while the hotkey is held. Test it captures clean audio.
3. `transcriber.py` — wrap `faster-whisper` (default) with a clean interface: audio buffer in, text out. Make the backend swappable. Test transcription on a real recording.
4. `vault.py` — safe append-to-file helpers. Must handle: file doesn't exist yet (create it), file is mid-sync (retry on lock), never overwrite, always append. This writes to a Syncthing folder so be defensive about file locks.
5. `router.py` — the routing logic above. Pure function, easy to test: text in, (filepath, formatted_entry) out.
6. `main.py` — global hotkey listener (`pynput` or `keyboard`), tray icon (`pystray`), the recording indicator, orchestration of the whole flow.
7. `README.md` — how to install Whisper deps on Windows (this is the fiddly part — be specific about CUDA vs CPU, the faster-whisper install, model download), how to set the config, how to run it on startup if I want (Task Scheduler entry).

## Constraints

- **Local only.** No audio, no transcription, no text ever goes to a network API. If you're tempted to add a cloud Whisper fallback "for accuracy" — don't.
- **Append only, never overwrite.** This writes into a synced folder. A bug that overwrites is a bug that destroys vault data on every synced device. Append, retry on lock, fail loud if you can't write — never silently.
- **No always-listening mic.** The mic is only hot while the hotkey is physically held. No wake word, no voice activity detection running in the background.
- **Tiny footprint.** This sits in the background all day. Low idle CPU, low memory. No web server, no Electron, no heavy framework.
- **Scope discipline.** This captures voice to text to vault. It does not talk back, summarize, converse, or read files to me. If the build starts growing a personality, stop.

When you're done, tell me:
- The Whisper model you defaulted to and the actual transcription latency you measured on my hardware (ask me my GPU if you need it).
- The most likely failure mode given that it writes into a Syncthing folder.
- One thing you'd add in v2 — but explicitly did NOT add now because it would have broken the "just a microphone" scope.
