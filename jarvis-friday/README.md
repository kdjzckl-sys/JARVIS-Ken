# FRIDAY — live meeting copilot

A heads-up overlay that listens to a meeting, understands it, and answers on a
keypress — invisible to whatever you are screen-sharing. Same idea as Cluely,
built into JARVIS instead of being a separate silo, so mid-call it can reach the
calendar, the vault, and every other connector the fleet already runs.

Status: **built and verified on this box.** 239 offline selftest checks green,
capture live on both channels. Warm lane added 2026-10-15 and smoke-tested live
(boot 4.7–6.1s on an unloaded box, 26.7s once under memory pressure; answers
0.9–2.5s). Ultron gated the third-party fast lane on 2026-10-14 (P0-1/P1-1)
and passed the warm lane with conditions on 2026-10-15; its P1-1 (tool
allowlist + init assertion), P2-1 (no session files) and P3-3 are landed and
await his recheck.

```
  say "start meeting"  ─┐
  Ctrl+Alt+M           ─┼─▶  ARMED ──▶ mic  ─┐
  a calendar event     ─┘                    ├─▶ whisper ──▶ transcript
  POST /arm            ─┘            system ─┘                    │
                                                                  ▼
                                       Ctrl+Alt+Space  ──▶  warm lane   ~1.5s
                                       Ctrl+Alt+D      ──▶  deep lane   ~22–67s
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

## The answer lanes (and why)

| Lane | Engine | Latency | Tools | Receives |
|---|---|---|---|---|
| **warm** (answer key, auto-assist) | ONE persistent `claude -p --input-format stream-json`, pinned `claude-haiku-5-5`, subscription auth | boot **6.1s** once, on arm, in the background; then first token **1.1–1.2s**, full answer **1.3–1.6s** | none: empty `--tools ""` allowlist + empty strict MCP set, **verified at boot from the CLI init event** (any tool or server = refuse) | transcript + calendar note: Anthropic, Class A-clean |
| deep (`Ctrl+Alt+D`, lookups, escalations, recap) | `claude -p` per question + MCP connectors | **22–67s** (cold start ~22s bare, ~32s with one MCP server) | calendar, vault, Read/Grep | transcript + calendar note |
| fast (third-party; only when `fast.warm: false`) | Mistral → NVIDIA → Cerebras, filtered by the Class A egress gate | ~1–3s when a provider is allowed | none | transcript, **never** the calendar title |

Warm-lane numbers: live smoke 2026-10-15 through `selftest.py --live-warm`
(synthetic questions, no meeting data): boot 6.08s, then 1.10s / 1.62s and
1.24s / 1.30s first token / total, both on one PID. The probe that motivated it
measured boot 5.8s, first token 1.0–1.1s, total 1.3–1.7s.

**Why the warm lane exists.** Ultron's 2026-10-14 audit gated the third-party
fast lane to an **empty chain**: no hosted free provider may receive Class A
meeting content (CLAUDE.md §8). Correct, and it sent every question to the deep
lane's cold start. The warm lane keeps the deep lane's provider and auth and
deletes the cold start: the CLI is booted when the meeting is armed (arming never
waits on it) and fed one JSON line per question. It is spawned in a fresh temp
dir **outside the repo** (no project hooks, no auto-commit), refuses to start
inside it, and refuses a bare model alias.

**Tool-free is verified, not assumed** (Ultron P1-1, 2026-10-15). A name
denylist left ~16 harness tools reachable (Workflow, SendMessage, RemoteTrigger,
PushNotification, CronCreate, …), and the set changed between CLI updates. The
warm process now gets an empty allowlist (`--tools ""`), and boot refuses to go
ready unless the CLI's own stream-json `init` event reports `tools: []` and
`mcp_servers: []`. Any later `init` showing a tool discards that answer and
fails the lane. A missing field counts as a failure. Failing means WARM LANE
DOWN, and the deep lane answers. Live 2026-10-15: `init` showed `tools=[]
mcp_servers=[]`.

**Nothing left on disk** (Ultron P2-1). Warm and deep both pass
`--no-session-persistence`, so `claude -p` no longer writes each meeting to
`~/.claude/projects/<cwd-slug>/*.jsonl`. The CLI still creates an empty
`<slug>/memory/` per spawn. Warm teardown removes it while it holds no files,
and leaves it as evidence if a file ever appears. The warm process also runs
with `--settings {"disableAllHooks":true}`, so a future user-scope hook can't
receive its transcript path (Ultron P3-1). Subscription auth still works with
it (live smoke).

The deep lane keeps its tools on purpose: calendar/vault MCP plus
Read/Grep/Glob. It has NOT been moved to an allowlist + `init` assertion yet.
That is the open deep-lane P2-1 (denylist half) from the 2026-10-14 audit.

How it behaves:
- One question at a time. A superseded question is drained (~1.5s) so the
  process is reused; one that overruns 3s is killed and replaced.
- `fast.warm_timeout_seconds` (20s, boot wait included) → the deep lane answers,
  labelled `(warm lane down)`, and the warm process is replaced.
- A process that dies is respawned; three deaths in a row and the lane gives up.
- Every `fast.warm_recycle_after` questions (12) the process is replaced in the
  background: it keeps conversation history, so every question re-sends the
  earlier ones, and recycling bounds that.
- Disarm, end and exit kill the whole process tree (job object; `taskkill /T`
  fallback) and remove the temp dir.
- The HUD meta line always says which lane fast questions will hit:
  `warm (boot 6.1s)`, `warm booting`, or `warm DOWN → deep`. A warm lane that
  cannot start also puts `WARM LANE DOWN — <reason>` on the banner, and fast
  questions go straight to the deep lane. Never silently. `/status` carries a
  `warm` block (state, pid, boot seconds, questions, spawns, error).

**The third-party gate re-reads its record on every call** (Ultron P3-1).
`bin/revolver/chambers.json` must be ratified the way the revolver itself
requires it (`ratified_by_kenneth: true` and a `ratified_digest` matching
`securityDigest()` in `bin/revolver/lib/revolver.mjs`, ported to Python and
checked byte for byte against the node implementation). Unratified, digest
mismatch, unreadable or malformed means an empty chain. The file is stat'd per
call and re-parsed only when it changed, so a chamber blocked mid-meeting drops
out without a restart. As of 2026-10-15 the record is unratified, so the chain
is empty regardless of provider terms.

Model pins rot — on 2026-10-13 every id in the original chain was dead (402,
403, 410). `python selftest.py --live` probes each third-party pin with one
synthetic prompt; `--live-warm` boots the real warm lane once and asks it two
synthetic questions (skipped below 800 MB free RAM).

Warm and fast answers are painted once, when complete, not streamed. On
2026-10-13 `ministral-14b` answered a pricing question with an invented
"$25K flat fee" and put its `unverified — hit deep` hand-off at the end;
streamed, the number was on the HUD before the flag arrived. The hand-off
phrase is now caught anywhere in the answer: the HUD says it is checking and
the deep lane answers. Auto-assist never paints a flagged answer.

`claude -p` cold start alone is ~22s bare and ~32s with one MCP server attached.
That is not a live assistant. So the reflex key (`Ctrl+Alt+Space`) runs the warm
lane, which answers in about a second and a half and is told plainly that it has no tools:
if the answer turns on a real record it replies `unverified — hit deep` and
FRIDAY escalates to the connector lane automatically. Questions that obviously
need a lookup ("am I free Thursday", "what did we decide last time") route deep
on their own. The recap always runs deep.

The third-party fast lane rides the free provider keys already in
`jarvis-voice/.env` — no new key, no new bill — but is reached only with the
warm lane disabled, and is gated empty today. The order in `fastbrain.py` is
measured, not assumed; the comment there carries the numbers.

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
..\jarvis-voice\.venv\Scripts\python.exe selftest.py           # 239 checks, no keys, no network
..\jarvis-voice\.venv\Scripts\python.exe selftest.py --live-warm   # + boots the real warm lane once (synthetic)
```

## Using it

| Key | Does |
|---|---|
| `Ctrl+Alt+Space` | Answer the live question. Warm lane unless it needs a lookup. |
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
- **Arming** boots the warm lane: one Haiku priming turn ("Reply with just:
  ready."), on the subscription, plus one more per recycle (every 12 questions).
- **Warm-lane answers** are Haiku turns on the subscription. Each carries the
  conversation so far (bounded by the recycle), so a long meeting costs more
  per question than a short one.
- **Third-party fast-lane answers** (warm lane disabled only) run on free
  provider tiers.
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
selftest.py            239 checks — no keys, no network, no audio device needed
friday/
  app.py               wire-up: HUD on the main thread, everything else behind it
  session.py           the state machine — arm, transcribe, answer, recap
  audio.py             dual capture, device ranking, resampling, honest degradation
  stt.py               faster-whisper wrapper + hallucination filter
  transcript.py        append-only turns, newest-biased context window
  warmbrain.py         warm lane — one persistent claude -p (stream-json), no tools
  fastbrain.py         third-party lane + Class A egress gate (ratified record, re-read per call)
  brain.py             deep lane — claude -p, streaming, trimmed MCP, no write verbs
  connectors.py        calendar snapshot with three honest degradation steps
  mcpclient.py         minimal stdio MCP client (initialize / tools/list / tools/call)
  overlay.py           the HUD + WDA_EXCLUDEFROMCAPTURE
  hotkeys.py           Win32 RegisterHotKey with its own message loop
  control.py           the loopback HTTP surface
```
