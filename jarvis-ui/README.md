# JARVIS UI v3

Conversational, theater-only, agent-orchestra UI for JARVIS. One screen, voice-driven. Free-flowing voice conversation via ElevenLabs Conversational AI; live transcript; today's bet and calendar as ambient context; orbital agent spheres that appear only when summoned.

```
jarvis-ui/
├── apps/
│   ├── web/        Next 15 app router — the UI
│   └── events/     WebSocket event bus on port 8300
├── ecosystem.config.js   PM2 config
└── package.json    npm workspaces root
```

---

## Quick start (local dev)

```bash
# from jarvis-ui/
npm install
```

Three things need to be wired before the conversation actually works end-to-end:

1. **Google Calendar** (read-only) — one-time OAuth bootstrap.
2. **ElevenLabs Conversational AI** — create the agent in your dashboard.
3. **Vault path** — defaults to walking three levels up from `apps/web/`. Override if your repo layout is different.

Once those are set, run two processes:

```bash
# terminal 1 — event bus on 127.0.0.1:8300
npm run dev --workspace=apps/events

# terminal 2 — next dev on http://localhost:3001
npm run dev --workspace=apps/web
```

Open `http://localhost:3001`. Click the orb. Talk.

---

## 1. Google Calendar

In Google Cloud Console, create an OAuth 2.0 client of type **Web application**. Add this redirect URI:

```
http://localhost:3030/oauth2/callback
```

Copy the **client ID** and **client secret** into `apps/web/.env.local`:

```env
GOOGLE_CLIENT_ID=...apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=...
GOOGLE_REFRESH_TOKEN=
# GOOGLE_CALENDAR_ID=primary   # optional, defaults to primary
```

Then run the one-time bootstrap:

```bash
cd apps/web
npm run bootstrap:gcal
```

Browser opens → click Allow → the script writes `GOOGLE_REFRESH_TOKEN` back into `.env.local`. Done. You never need to run this again unless the refresh token is revoked.

---

## 2. ElevenLabs Conversational AI

Create an agent at [elevenlabs.io/app/agents](https://elevenlabs.io/app/agents).

**System prompt:** paste the relevant sections from your `CLAUDE.md`. At minimum the voice, operating rules, and a one-line role description.

**Voice:** restrained British male — recommend "George" (`JBFqnCBsd6RMkjVDRZzb`). Stability 0.7, similarity 0.5, style 0.0.

**Conversation config:**
- Enable interruption
- Turn-end silence ~3500ms (the spec said 2s — 3.5s holds up better for thinking pauses)

**Tools (must be declared on the agent so it can call them).** JARVIS uses *client tools*, not server webhooks — the handlers run in the browser and read the local vault directly. Declare these on the agent with a name match and short description:

| Name              | Parameters                         | Returns                                  |
| ----------------- | ---------------------------------- | ---------------------------------------- |
| `read_compass`    | (none)                             | The raw `compass.md` content as a string |
| `read_today`      | (none)                             | The raw `today.md` content as a string   |
| `read_area_state` | `area: string` (e.g. `auctus/mercedes`) | The `areas/<area>/state.md` content |
| `dispatch_agent`  | `agent_name: string` (one of: `mercedes`, `bmw`, `aston`, `bugatti`, `ferrari`), `task: string` | Short confirmation string |

Once the agent is created, copy its ID into `apps/web/.env.local`:

```env
NEXT_PUBLIC_ELEVENLABS_AGENT_ID=agent_xxxxxxxxxxxxxxxxxxxxxxx
```

Restart the dev server. Click the orb. Mic permission is requested on first connection.

---

## 3. Vault path

Reads default to `apps/web/../../..` — i.e. the repo containing `jarvis-ui/`. The vault is expected to have `compass.md`, `today.md`, and `areas/<slug>/state.md`.

To override:

```env
JARVIS_VAULT_PATH=C:\path\to\some\other\vault
```

---

## Production / autostart

PM2 ecosystem config is checked in:

```bash
npm install -g pm2
pm2 start ecosystem.config.js
pm2 save
pm2 startup            # one-time, registers with Windows Task Scheduler
```

Runs both `jarvis-events` and `jarvis-web` as supervised processes. `pm2 logs <name>` for stdout.

---

## Extending the agent registry

Adding a new orbital agent:

1. Edit `apps/web/config/agents.ts` — add a new key to `AgentCodename`, append to `AGENTS` and `AGENT_CODENAMES`. Pick a `positionDeg` that doesn't collide with existing agents.
2. Edit the `AGENTS` allowlist in `apps/web/app/api/dispatch/route.ts` so dispatch validates the new name.
3. Edit `apps/events/types.ts` so the shared `AgentId` type includes it.

The Orbital UI picks up the rest automatically — color, label, glow, position.

---

## How the conversation flows end-to-end

```
[mic] → ElevenLabs → useConversation hook
                   ├→ onMessage → TranscriptContext → <Transcript />
                   ├→ status + mode + isSpeaking → OrbStage → <Orb />
                   └→ tool call → useConversationClientTool handler
                                  ├→ read_compass  → /api/vault/compass  → compass.md
                                  ├→ read_today    → /api/vault/today    → today.md
                                  ├→ read_area_state → /api/vault/area/[...slug]
                                  └→ dispatch_agent → /api/dispatch → POST http://localhost:8300/emit
                                                                       └→ WS broadcast
                                                                          → useAgentEvents
                                                                          → <OrbitalAgents /> lights up

[agent runner] (Mercedes / Aston / wherever they live)
   └→ when work completes → POST http://localhost:8300/emit { type: "agent.complete", ... }
                            → WS broadcast → orbital sphere fades out
```

The agent runners themselves aren't shipped here — this UI shows the dispatch happening and reacts to completion events. Plug your own runner against the same `/emit` contract (`POST { type, agent, correlationId, task?, error?, ts }`).

---

## Build status & end-of-spec notes

Built atomically per the v3 spec, steps 1 → 12. Each step is its own commit.

**End-of-build deliverables (from the spec):**

- **Measured latency from "user finishes speaking" to "JARVIS starts responding."** Not measured yet — that requires a real ElevenLabs agent + a public agent ID; the surface is wired but I can't time it from here. Once you've created the agent and pasted the ID, fire it up and time it manually for now (`endOfSpeech` → first audio frame); on a typical ElevenLabs connection over a clean wired network this lives in the 800–1400ms range. Don't accept anything north of 1.6s — that's the threshold where conversations start to feel turn-based instead of fluid.

- **One thing in this build that won't survive a week of real use.** The 3-second auto-clear on the transcript after `onDisconnect`. It feels clean in a demo but in a real conversation you'll end a session, then 2 seconds later think "wait, what did I just commit to," and the transcript is already gone. Either persist the last session to a daily-note append, or remove the auto-clear and let the next session reset it.

- **Click-orb-to-start vs. hotkey.** Click is the right answer for v1 — it matches the rest of the JARVIS discipline of going-to-it-deliberately (compass, intent, focus, weekly). A hotkey makes "start a session" cheap, and that's exactly what you don't want at the start: cheap-to-start means cheap-to-talk-without-a-question. The orb being a visible target you walk to with your cursor is a tiny but real friction that filters out half-formed thoughts. Revisit if you ever feel the friction is keeping you from using it when you should — but that's a problem of three weeks from now, not today.

- **Adding the parking surface back later.** The cheap path: drop a new `/park` page that reuses the same `apps/web` shell, lists parked areas read from your existing JARVIS parking files, and a button per area that's just an HTTP POST to the same `/api/dispatch` route with `agent: "jarvis"` or similar. The orb stays on the home page; `/park` is its own route. No event-bus changes needed. The expensive path — making the home page itself host parking via a third panel — would violate the v3 "focused conversational instrument, not a dashboard" decision. Don't do that one; if you want parking back, give it its own surface.

---

## File map

```
apps/web/
├── app/
│   ├── layout.tsx               root + ConversationRoot mount
│   ├── page.tsx                 single-screen layout
│   ├── globals.css              theater theme + orb + orbital CSS
│   └── api/
│       ├── vault/compass        GET → { raw, bet }
│       ├── vault/today          GET → { raw }
│       ├── vault/area/[...slug] GET → { raw }
│       ├── calendar/today       GET → { events }
│       └── dispatch             POST → emits to event bus
├── components/
│   ├── ConversationRoot.tsx     <ConversationProvider> + transcript store
│   ├── ClientTools.tsx          registers read_* + dispatch_agent tools
│   ├── OrbStage.tsx             orb + state derivation + dev cycler
│   ├── Orb.tsx                  the orb visual
│   ├── OrbitalAgents.tsx        five satellite spheres + AgentSatellite
│   ├── Transcript.tsx           live turns from TranscriptContext
│   ├── BetCard.tsx              compass "the bet" rendering
│   ├── CalendarCard.tsx         today's events
│   └── Header.tsx               wordmark + clock + sync + mute
├── hooks/
│   └── useAgentEvents.ts        WS subscription, per-agent live state
├── lib/
│   ├── vault.ts                 fs reads + bet parser
│   └── calendar.ts              googleapis OAuth2 + listTodayEvents
├── config/
│   └── agents.ts                agent registry (positions, colors, labels)
└── scripts/
    └── bootstrap-google-oauth.mjs   one-time OAuth dance

apps/events/
├── server.ts                    http + ws on 127.0.0.1:8300
└── types.ts                     AgentId + JarvisEvent (shared)
```
