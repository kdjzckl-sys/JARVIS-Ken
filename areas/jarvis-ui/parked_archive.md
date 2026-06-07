# Parked archive: jarvis-ui

---

## Archived 2026-06-06 20:41 (superseded by new park)

# Parked: jarvis-ui

The last time I stepped away from this, here's what was in my head. Messy is fine. Nobody reads this but me and JARVIS.

Last parked: 2026-05-20 10:51

## What I was about to do
The things JARVIS said to do at the end of step 12 to take the build live:
- Paste `GOOGLE_CLIENT_SECRET` into `jarvis-ui/apps/web/.env.local`
- `cd apps/web && npm run bootstrap:gcal` (one-time OAuth dance for the GCal refresh token)
- Create the ElevenLabs Conversational AI agent in the dashboard with the four declared tools (`read_compass`, `read_today`, `read_area_state`, `dispatch_agent`)
- Paste `NEXT_PUBLIC_ELEVENLABS_AGENT_ID` into the same `.env.local`
- Start both servers (`apps/events` on 8300, `apps/web` on 3001), click the orb, time the first real turn

## What's worrying me
How the UI/UX actually functions in real use — prior jarvis-ui iterations didn't operate the way I wanted them to, and I'm not yet sure this one will either. The shape is right (theater-only, summon-on-demand orbital agents, voice-first) but the proof is in actually using it.

## What I almost forgot
The voice. I want this to feel conversational, not like talking to a robot. ElevenLabs voice settings (stability/similarity/style), the turn-end silence (3.5s set in the README — may need to drop), and the system prompt content all matter here. None of this is wired-and-tested yet; it depends on how the agent is configured in the dashboard.

## Threads I'm tracking
- **Compass is still the template** — `bet = null` parses out of `compass.md`. The whole ambient-context surface on the UI keeps pointing at an unfilled file until I `/compass refresh`.
- **No agent runners exist** — the bus accepts dispatch + complete events, the UI lights up on dispatch, but nothing on the other end is actually running Mercedes/BMW/Aston/Bugatti/Ferrari as long-lived processes that POST `agent.complete` back. The `.claude/agents/*.md` files are Claude Code subagents, not bus-connected runners. Bridging the two is real work that isn't anywhere yet.
- **The `web/` folder at the repo root** — separate Next.js app with its own supabase, untouched this build. Is it live or abandoned? If abandoned, archive like jarvis-ui-legacy. If live, what's its role next to jarvis-ui v3?

## Notes
Two narrow build risks JARVIS flagged that I haven't fixed:

1. **Calendar goes stale on long-open tabs.** Page reads events at server render only — leaving the tab open all day shows this morning's events forever. Fix: client poll every 5 min, or soft re-render when the next event window passes.

2. **Mic-denied has no visible error path.** Click Deny on the browser permission and the orb silently falls back to idle. Should flash to `error` and show "mic permission denied" briefly. ~30 lines.

Also from JARVIS's end-of-build deliverables (recorded in `jarvis-ui/README.md`):
- Expected latency: 800–1400 ms; hard cap 1.6s before turn-based feel. Not measured yet — that's part of the live-run after the bootstrap.
- Fragility prediction he'd revisit first: the 3s auto-clear on the transcript after `onDisconnect`.
- Click-orb-to-start stays (matches the JARVIS go-to-it-deliberately discipline). Hotkey is the wrong call.
- If parking surface is ever wanted back: separate `/park` route reusing the apps/web shell, NOT a third panel on the home page.

Build is structurally complete through step 12. 17 commits on `main`, none pushed.
