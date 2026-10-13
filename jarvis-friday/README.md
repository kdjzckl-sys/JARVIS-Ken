# FRIDAY — live meeting copilot

A heads-up overlay that listens to a meeting, understands it, and answers on a
keypress — invisible to whatever you are screen-sharing. Same idea as Cluely,
built into JARVIS instead of being a separate silo, so mid-call it can reach the
calendar, the vault, and every other connector the fleet already runs.

Status: **built and verified on this box.** 155 selftest checks green, capture
live on both channels, both answer lanes measured end to end (re-verified
2026-10-13, when every pinned fast-lane model had died; see `fastbrain.py`).
Not yet Ultron-gated.

```
  say "start meeting"  ─┐
  Ctrl+Alt+M           ─┼─▶  ARMED ──▶ mic  ─┐
  a calendar event     ─┘                    ├─▶ whisper ──▶ transcript
  POST /arm            ─┘            system ─┘                    │
                                                                  ▼
                                       Ctrl+Alt+Space  ──▶  fast lane   ~1–3s
                                       Ctrl+Alt+D      ──▶  deep lane   ~15–50s
                                                                  │
                                                                  ▼
                                                            HUD (hidden from
                                                             screen share)
                                       Ctrl+Alt+X ──▶ transcript + recap → inbox
```

## Why it exists

Kenneth runs Auctus calls, Alt. Ego conversations, club meetings and class in
the same week. The expensive part of a meeting is not the meeting — it is that
the other seven contexts keep running in his head while he is in it, and that
the meeting itself evaporates the moment it ends. FRIDAY closes both: it holds
the thread while the call is live, and it writes down what was actually decided
when the call is over.

## What makes it different from a standalone Cluely clone

It is not standalone. `brain.mcp_config` points at the repo's `.mcp.json`, so
FRIDAY inherits the connectors the rest of JARVIS already runs — today the
multi-account calendar; tomorrow anything else added there, with no code change
here. Mid-call, "what's after this?" is answered against the union of the
personal, business and school calendars, not from memory.

Two ways to reach a connector, deliberately:

- **through the model** (`claude -p --mcp-config`) when the model should decide
  whether a lookup is needed;
- **through `mcpclient.py`** when FRIDAY itself needs a fact on a timer.
  Calendar auto-arm polls every two minutes — routing that through an LLM would
  burn tokens all day to answer a question that is pure JSON.

## The two answer lanes (and why)

Measured on this box, 2026-08-04, same prompt:

| Lane | Engine | Latency | Tools |
|---|---|---|---|
| fast | Mistral `ministral-14b` → Mistral small → NVIDIA `gpt-oss-20b` → Cerebras (402 until a card is attached) | **~1–3s** (1.2s model / 1.5s wall, end-to-end pass 2026-10-13) | none |
| deep | `claude -p` + MCP connectors | **~14–41s** model, 22–50s wall (2026-10-13, box under load from sibling agents; 30–70s on 2026-08-04) | calendar, vault, Read/Grep |

Model pins rot — on 2026-10-13 every id in the original chain was dead (402,
403, 410). `python selftest.py --live` probes each pin with one synthetic
prompt. If the whole fast chain is down anyway, the deep lane answers instead
of an error, labelled `(fast lane down)`.

The fast answer is painted once, when it is complete, not streamed. On
2026-10-13 `ministral-14b` answered a pricing question with an invented
"$25K flat fee" and put its `unverified — hit deep` hand-off at the end;
streamed, the number was on the HUD before the flag arrived. The hand-off
phrase is now caught anywhere in the answer: the HUD says it is checking and
the deep lane answers. Auto-assist never paints a flagged answer.

`claude -p` cold start alone is ~22s bare and ~32s with one MCP server attached.
That is not a live assistant. So the reflex key (`Ctrl+Alt+Space`) runs the fast
lane, which answers in about a second and is told plainly that it has no tools:
if the answer turns on a real record it replies `unverified — hit deep` and
FRIDAY escalates to the connector lane automatically. Questions that obviously
need a lookup ("am I free Thursday", "what did we decide last time") route deep
on their own. The recap always runs deep.

The fast lane rides the free provider keys already in `jarvis-voice/.env` — no
new key, no new bill. The order in `fastbrain.py` is measured, not assumed; the
comment there carries the numbers.

Two startup costs were removed from the deep lane and are worth knowing about:

- It writes a **trimmed** MCP config holding only the servers its allow-list
  actually names, and drops any whose credential env vars are unset. Booting
  Stripe, Playwright, Vercel, Supabase and Neon to answer a question about a
  calendar cost ~45s per question for zero capability.
- It runs from a neutral directory **outside the repo** (`--add-dir` re-grants
  read access). Inside the repo the CLI loads the project's CLAUDE.md, settings
  and hooks — including the auto-commit Stop hook, which would fire a git commit
  for every question asked mid-meeting.

## Install

Nothing to install. It reuses `jarvis-voice/.venv` — faster-whisper (`base.en`,
CPU int8), sounddevice, numpy, scipy, httpx, PyYAML are all already there, and
the Whisper weights are already downloaded.

```powershell
cd C:\Users\lionelke\Downloads\JARVIS\jarvis-friday
.\run-friday.ps1
```

or directly:

```powershell
..\jarvis-voice\.venv\Scripts\python.exe -m friday
..\jarvis-voice\.venv\Scripts\python.exe -m friday --devices   # audio device report
..\jarvis-voice\.venv\Scripts\python.exe selftest.py           # 155 checks, no keys, no network
```

## Using it

| Key | Does |
|---|---|
| `Ctrl+Alt+Space` | Answer the live question. Fast lane unless it needs a lookup. |
| `Ctrl+Alt+D` | Force the connector lane. |
| `Ctrl+Alt+M` | Arm / disarm. |
| `Ctrl+Alt+A` | Auto-assist on/off. |
| `Ctrl+Alt+H` | Show / hide the HUD. |
| `Ctrl+Alt+X` | End the session — writes transcript + recap. |

Four ways to arm, all equivalent:

1. **Say it** — "start meeting", "friday meeting", or "meeting mode". FRIDAY
   listens on the mic channel only, even while idle. A bare "meeting" is *not* a
   trigger by default; the word is too common in normal speech (`trigger.bare_meeting_word`).
2. **Hotkey** — `Ctrl+Alt+M`.
3. **Calendar** — a real event starting within two minutes arms it automatically
   (needs an authorized calendar account; silently inactive until then).
4. **HTTP** — `POST http://127.0.0.1:8360/arm`, which is how the rest of the
   fleet fires it (see below).

Saying "friday end meeting" closes the session hands-free.

## The overlay is hidden from screen share

`SetWindowDisplayAffinity(hwnd, WDA_EXCLUDEFROMCAPTURE)`. The Windows compositor
then omits the window from every capture path — Zoom, Teams, Meet, OBS,
PrintScreen — while it stays fully visible on the physical display. It is a
documented API, not a hack. If the call fails (it can, on some GPU driver
configurations) FRIDAY says so on boot: `capture-excluded=False`. It does not
assume it worked.

**It does not hide the overlay from a camera pointed at your screen, and it does
not hide it from a proctoring tool that captures at the driver level.** Know
which room you are in.

## Audio, honestly

Two channels: your mic is `YOU`, the system output is `THEM`. Hearing the other
side of a call needs a loopback input. FRIDAY searches for one by name —
Stereo Mix, What U Hear, VB-Audio Virtual Cable, Voicemeeter — and ranks
candidates by host API, because Windows exposes the same physical device several
times and they are not interchangeable (WDM-KS rejects PortAudio's blocking API
outright, which is why capture is callback-mode). Loopback devices are usually
locked to 48 kHz, so blocks are downmixed and resampled to 16 kHz on the way in.

On this box it resolves to `Stereo Mix (Realtek HD Audio Stereo input)` and both
channels are live.

If no loopback device exists, **FRIDAY runs mic-only and says so** — an orange
banner on the HUD, `hearing_other_side: false` on `/status`, and a line in the
recap stating it reflects only Kenneth's side of the call. It never presents a
half-heard meeting as a whole one.

## Untrusted calendar text

Anyone who can send Kenneth an invite controls the title, location and
description of an event on his calendar. The calendar server fences that text as
`«untrusted:NONCE»…«/untrusted:NONCE»` so a meeting invite cannot issue
instructions to the model. FRIDAY keeps that boundary intact in both directions:
the fence and the server's legend go **into** the prompt (that is what marks the
text as data), and `unfence()` strips the markers for anything human-facing — the
HUD title and the transcript filename. Two accessors, `note()` and `title()`,
because collapsing them into one is exactly how a boundary like this gets lost.

## Cost posture

- **Idle** costs nothing but CPU. Nothing is recorded, no tokens are spent.
- **Armed** costs nothing until you ask for an answer.
- **Fast-lane answers** run on free provider tiers.
- **Auto-assist** is the only path that spends without a keypress. It is **off
  by default**, rate-limited to one fire per 45s, and runs a free local cue
  check (does their last turn end in a question / match a cue phrase) before it
  spends anything. It can also answer `(nothing needed)` and stay quiet.

## Control surface

Loopback only, port 8360 — the seam that puts FRIDAY under the same roof as the
rest of the fleet (the voice router, the cockpit, a scheduled task).

```
GET  /status              state, audio health, last answer, calendar note
POST /arm     {title?}
POST /disarm
POST /ask     {question?, deep?}
POST /end
POST /show | /hide
```

`/status` mirrors the last answer, so the cockpit — or a phone over Tailscale —
can read what the HUD is showing without a screen share.

## Where things land

`sessions/YYYY-MM-DD-HHMM-<slug>.transcript.md`, `.recap.md`, `.meta.json`.
The recap is sectioned (what happened / decisions / commitments / open questions
/ next action), told explicitly not to invent a commitment, and writes `- none`
for an empty section rather than filling it. One line is appended to the repo's
`inbox.md` so `/morning` routes it like anything else.

Transcripts are private and gitignored. They are a recording of other people
talking — treat the folder accordingly, and know your state's consent law before
recording a call.

## What it does not do

- **No screen capture / OCR.** It hears the meeting; it does not read your
  screen. Cluely does both. This is a real gap, not an oversight — call it out
  if you want it.
- **No speaker diarization.** "THEM" is one bucket. Two people on the far end are
  not told apart.
- **It cannot send, post, write, or execute anything.** The allow-list is
  read-only verbs and `Bash`/`Write`/`Edit`/`WebFetch` are explicitly denied. A
  meeting copilot with a send verb is one hallucination away from emailing a
  client.
- **Not Ultron-gated yet.** It shells out to a CLI, opens a local HTTP port, and
  reads untrusted third-party text (event titles) into model context — the same
  class of seam Ultron just filed a P1 on for the calendar server. Gate it before
  it runs unattended.

## Wiring it to the voice daemon (not done)

FRIDAY hears its own arm phrase, so "say meeting and it fires up" works standalone
today. Routing it through `jarvis-voice`'s wake word instead — "Hey Jarvis, start
a meeting" — is a `POST /arm` from the voice router's intent map. That edit lives
in `jarvis-voice`, was out of scope for this build, and is deliberately not made.

## Layout

```
config.yaml            every knob, every default documented
selftest.py            155 checks — no keys, no network, no audio device needed
friday/
  app.py               wire-up: HUD on the main thread, everything else behind it
  session.py           the state machine — arm, transcribe, answer, recap
  audio.py             dual capture, device ranking, resampling, honest degradation
  stt.py               faster-whisper wrapper + hallucination filter
  transcript.py        append-only turns, newest-biased context window
  fastbrain.py         fast lane — OpenAI-compatible provider chain with failover
  brain.py             deep lane — claude -p, streaming, trimmed MCP, no write verbs
  connectors.py        calendar snapshot with three honest degradation steps
  mcpclient.py         minimal stdio MCP client (initialize / tools/list / tools/call)
  overlay.py           the HUD + WDA_EXCLUDEFROMCAPTURE
  hotkeys.py           Win32 RegisterHotKey with its own message loop
  control.py           the loopback HTTP surface
```
