# JARVIS UI v3

Conversational, theater-only, agent-orchestra UI for JARVIS. One screen, voice-driven.

## Structure

```
jarvis-ui/
├── apps/
│   ├── web/        Next.js 15 app router — the UI
│   └── events/     WebSocket event bus on port 8300 (built at step 9)
└── package.json    npm workspaces root
```

## Running

```bash
# from jarvis-ui/
npm install
npm run dev        # runs apps/web on http://localhost:3001
```

## ElevenLabs Conversational AI setup

> Filled in at build step 6.

## Env vars

> Filled in as integrations land.

## Build status

Currently at step 2 of 12 — static layout shell. See `jarvis-ui-prompt.md` at repo root for the full spec.
