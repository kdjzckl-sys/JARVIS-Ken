# jarvis-voice

Multi-channel JARVIS assistant for the vault. Voice is primary (wake word + spoken intent), Telegram is the mobile/off-desk text channel, and a CLI `--handle` flag lets Claude Code (or any shell) route through the same orchestrator. All three doorways share one orchestrator and one set of subagents.

Say **"Hey Jarvis"** → JARVIS opens the cockpit, listens for an intent, and acts. Some intents speak back (morning brief, resume, decide, coach). Most stay silent — capture is a microphone, not a chatterbox.

Everything except per-agent LLM calls runs locally: wake-word via openWakeWord, STT via faster-whisper, TTS via Piper (offline neural). No cloud audio dependencies.

---

## What you can say

Wake word first ("Hey Jarvis"), then any of:

| You say | What happens |
| --- | --- |
| *(silence after wake)* | JARVIS speaks the morning brief (compass + top 3 + inbox + drift). |
| `morning brief` / `brief me` / `what's today` | Same. Spoken focus contract. |
| `resume <area>` / `back to <area>` | Sub-20s spoken context for that area (parked.md + state.md). |
| `decide <topic>` / `let's decide …` | Enters decide mode. JARVIS asks questions, you answer, mic stays open until you say "done". Transcript saved to `decisions/`. |
| `coach me` / `push me on <topic>` | Socratic mode. Hard questions. Saved to today's daily journal. |
| `stop` / `quiet` / `shut up` | Cuts current speech instantly. |
| `<area>: <thought>` | Logs to `areas/<area>/state.md`. |
| `park <area> <thought>` | Logs to `areas/<area>/parked.md`. |
| `mercedes/aston/bugatti/ferrari <task>` | Dispatches the subagent. |
| `open <url>` / `start <app>` | Voice-gated shell (allowlist + hard deny-list). |
| *(anything else)* | Falls through to LLM intent classifier or `inbox.md`. |

**Voice barge-in is on.** Speak over JARVIS mid-sentence and he stops. If he interrupts himself (his own audio leaks into the mic), raise `converse.barge_in_threshold` in `config.yaml`.

---

## Install (Windows)

```powershell
cd jarvis-voice
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy config.example.yaml config.yaml
notepad config.yaml      # edit vault_path if it isn't C:\Users\<you>\Downloads\JARVIS
```

API keys go in `jarvis-voice/.env` (voice is fully offline; keys only power LLM features):

```env
GROQ_API_KEY=...              # intent classifier + converse composer
GOOGLE_API_KEY_MERCEDES=...   # subagents (optional)
MISTRAL_API_KEY=...
CEREBRAS_API_KEY=...
GOOGLE_API_KEY_FERRARI=...
```

Without `GROQ_API_KEY`, the intent classifier is bypassed (ambiguous utterances land in `inbox.md`) and converse mode short-circuits with "Composer offline."

---

## Verify

```powershell
python -m jarvis_voice.main --once
```

Boots, reads the vault, speaks one briefing, exits. The log prints which TTS backend booted and any fallback events.

## Run

```powershell
python -m jarvis_voice.main
```

A tray icon appears. Say "Hey Jarvis". For background auto-start at logon:

```powershell
powershell -ExecutionPolicy Bypass -File .\install\jarvis-autostart.ps1
```

---

## TTS — offline Piper, one facade

`Speaker` (in `speaker.py`) wraps a primary backend (Piper) and an optional fallback (SAPI). All voice-out flows route through it so `interrupt()` and barge-in work uniformly.

| Backend | Why | Notes |
| --- | --- | --- |
| `piper` (primary) | Offline neural, British voices, free, no key | Auto-downloads ~60 MB on first use. Streams PCM into AudioOut for mid-utterance barge-in. |
| `sapi` (fallback) | Windows-only, no install | Hazel female on most Win11 builds. Set `tts.fallback_backend: "sapi"` to wire it in. |

### Voice options

Set `tts.piper_voice` in `config.yaml`:

| Key | Sounds like |
| --- | --- |
| `alan` | British male, calm, London-ish |
| `northern` (default) | British male, Northern English |
| `southern-female` | British female, Southern English |

Speed via `tts.piper_length_scale` (1.00 = default, 0.88 = brisker, 0.95 = measured).

---

## Converse mode (decide / coach)

`decide` and `coach` enter a dialogue loop:

1. You say "Hey Jarvis, decide hiring an AE."
2. JARVIS asks the first question via Groq Llama 3.3 (composer).
3. You answer. Mic stays open — no wake word needed inside the session.
4. JARVIS asks the next question. Loop.
5. When the composer detects the decision is reached (or you say "done"), JARVIS speaks a one-word close and writes the transcript:
   - `decide` → `decisions/YYYY-MM-DD-slug.md`
   - `coach`  → appended to today's daily journal under `## Coach`

Cap: `converse.max_turns` (default 12). Silence ends the session cleanly.

The composer prompt enforces the script discipline — no filler, no greetings, one question per turn, push back on weak answers. See `briefs.py` for the exact rules.

---

## Hotkeys

Off by default. Set `hotkeys.enabled: true` in `config.yaml` to bring back:

| Hotkey (hold) | Routing |
| --- | --- |
| **Ctrl+Alt+J** | quick capture → `inbox.md` |
| **Ctrl+Alt+K** | directed capture → routed by first word |

If voice-out + wake-word capture is doing its job, you won't need these.

---

## Channels

One orchestrator, several doorways. Each call to `Orchestrator.handle()` carries a `channel` (`"voice"` or `"text"`) that controls whether the local speaker fires and which side-effects run.

| Channel | How it enters | When to use |
| --- | --- | --- |
| Voice (default) | "Hey Jarvis" → VAD-driven capture → orchestrator | At desk, hands free |
| **Slack** (primary text) | Socket Mode WebSocket → orchestrator (channel=`text`) | Phone, off-desk, async |
| SMS (Twilio) | Webhook → orchestrator (channel=`text`) | A phone that can't run a chat app; needs a tunnel |
| Email (IMAP/SMTP) | Poll → orchestrator (channel=`text`) | Zero-cost, no tunnel; ~20s latency |
| Telegram (legacy) | Bot poll → orchestrator (channel=`text`) | Superseded by Slack; still works |
| CLI | `python -m jarvis_voice.main --handle "<utterance>"` | Shell, Claude Code skill, scripts |

The voice path drives the speaker directly. Text channels get all output through `result.spoken` / `result.detail.script` and ship it themselves; subagent dispatch completions ride a per-channel `text_responder` so the readback lands on the right destination after the call returns. Each channel allow-lists its senders; converse mode (decide/coach) is voice-only for now.

### Slack (primary)

Socket Mode — the app dials OUT to Slack over a WebSocket, so there's no public webhook or tunnel (the same no-inbound-exposure property Telegram had). One dependency: `pip install slack_sdk` (the other text channels are stdlib-only; Slack's stateful protocol warrants the SDK).

1. Create a Slack app (api.slack.com/apps → from scratch)
2. Socket Mode → enable; make an App-Level Token with `connections:write` → `xapp-…`
3. OAuth & Permissions → bot scopes `chat:write`, `im:history`, `im:read`, `im:write` → install → `xoxb-…`
4. Event Subscriptions → bot event `message.im`
5. `.env`: `SLACK_BOT_TOKEN=xoxb-…`, `SLACK_APP_TOKEN=xapp-…`
6. Add your Slack user ID to `slack.allowed_user_ids`, set `slack.enabled: true`

Authorization is the user-ID allowlist; authenticity is the Socket Mode connection itself (no signature needed — unlike the SMS webhook).

### Telegram (legacy)

Off by default; superseded by Slack but still wired. Create a bot via @BotFather, get your chat ID from @userinfobot, drop `TELEGRAM_BOT_TOKEN` in `.env`, set `telegram.enabled: true`, add your chat ID to `allowed_chat_ids`. Long-poll over stdlib HTTPS — no `python-telegram-bot` dep.

### CLI handle

```powershell
python -m jarvis_voice.main --handle "mercedes research office REIT vacancies"
# → stdout: JSON {"action": "dispatch", "spoken": "...", "detail": {...}}
# → stderr: agent completion readback when the dispatch returns
```

Dispatched agents complete async — the CLI process exits before they finish. For the full reply, keep the long-running daemon up (so completions can route through Telegram or the speaker) instead of one-shotting via CLI.

## Outbound notifications

Off by default. When enabled (`notifier.enabled: true`), one cron job fires daily (default 09:00) and runs a set of vault checks — missing focus contract past a cutoff hour, compass refresh overdue, stale parked areas (>14 days), inbox piling up. If any check trips, the consolidated nudge ships out through `notifier.channels` (Telegram by default; `voice` for at-desk speech).

If nothing trips, nothing is sent. No heartbeats.

## Architecture (one paragraph)

`main.py` boots a tray icon, a `Speaker` (Piper primary), a `BriefingDaemon`, and optionally a `TelegramChannel` and a `Notifier`. The briefing daemon owns a `WakeWordListener` (continuous mic for "Hey Jarvis") and two `VadCapture` streams — one for post-wake intent capture and one for converse turns. Both end on trailing silence rather than a fixed timeout. On wake, audio is captured, transcribed by `faster-whisper`, and handed to `Orchestrator.handle(channel="voice")`. The Telegram poller runs in a background thread; inbound messages are allowlist-checked, then handed to the same orchestrator with `channel="text"`. The CLI `--handle` mode skips the audio stack entirely and instantiates only the orchestrator + subagent client. The orchestrator runs three classifiers in order: (1) voice-out matcher in `voice_commands.py` for morning-brief/resume/decide/coach/stop; (2) keyword fast-path for agent codenames and vault verbs; (3) Groq Llama 3.3 intent classifier for ambiguous utterances. Voice-out flows speak via `Speaker.say_with_barge_in()` — `PiperTTS._stream_pcm()` yields int16 chunks into `audio_out.AudioOut.play_stream()` while `BargeInDetector` watches mic RMS and stops playback if the user speaks over JARVIS. Decide/coach enter converse mode (`_ConverseSession`); `BriefingDaemon._run_converse_loop()` keeps capturing turns until the session ends. Scripts come from `briefs.py` (resume) and `briefing.py` (morning brief); decide/coach questions are composed turn-by-turn by the configured LLM.

## Run on startup

```powershell
powershell -ExecutionPolicy Bypass -File .\install\jarvis-autostart.ps1
```

Registers the `JarvisVoice` scheduled task (runs at logon, no console window, restarts on failure).

## Acoustic echo cancellation

Off by default. When enabled, real echo cancellation runs every mic frame through `libspeexdsp` before the barge-in detector measures energy — JARVIS's own audio is subtracted out, so the gate becomes dramatically more selective and self-interrupt effectively disappears.

`aec.py` loads `libspeexdsp` via ctypes — works around the missing `speexdsp-python` Python 3.13+ wheels by going straight to the C library.

**Setup (Windows):** drop `libspeexdsp-1.dll` into `jarvis-voice/vendor/`. The fastest path is `vcpkg install speexdsp:x64-windows` and copy the DLL out of `%VCPKG_ROOT%\installed\x64-windows\bin\`. See `vendor/README.md` for details.

**Setup (Linux/macOS):** install the system package (`apt install libspeexdsp1`, `brew install speex`); ctypes finds it automatically.

Then in `config.yaml`:

```yaml
aec:
  enabled: true
  frame_ms: 20           # match barge-in detector's 20 ms frames
  filter_ms: 200         # tail length — 100–300 typical for desktop rooms
```

If the DLL isn't found, AEC stays disabled and the existing RMS-threshold barge-in path runs as before. Look for `AEC online — frame=...` in the log to confirm it loaded.

## Known limits

- **Without AEC enabled**, voice barge-in is RMS-threshold-only and JARVIS's own audio still bleeds into the mic. If self-interrupt happens, raise `converse.barge_in_threshold` (default 0.08) and/or `barge_in_sustain_ms` (default 350) — or enable AEC.

## Turn-taking

Both the post-wake intent capture and each converse turn run through `VadCapture` (energy-based VAD with a per-call noise-floor estimate). Capture ends as soon as the user stops talking for `end_silence_ms` (post-wake: 800 ms, converse: 1200 ms) — short answers no longer wait out the hard cap. `turn_capture_seconds` and `capture_seconds` now act as safety caps, not the primary timeout.

If the gate is too eager (cutting you off mid-thought), raise `converse.silence_ms` or `on_wake.end_silence_ms`. If it's too patient (waiting forever after you're done), lower them.

## Composer fallback

If `GROQ_API_KEY` is missing or the composer call fails, decide/coach drop into a scripted question track (canonical decision/coach prompts in order) instead of short-circuiting with "Composer offline." The session still produces a usable transcript and writes to `decisions/` or the daily note as normal — just without LLM-driven follow-ups.
