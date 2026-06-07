# Parked: jarvis-ui

The last time I stepped away from this, here's what was in my head. Messy is fine. Nobody reads this but me and JARVIS.

Last parked: 2026-06-06 20:41

> Filled by JARVIS from the session's observed state (dashboard revival + live dispatch test), not Kenneth's dictation. The "What's worrying me" section is JARVIS's read of the open risks — correct it on resume.

## What I was about to do
Nothing mid-build — the `/dash` cockpit is revived and verified live. The natural next moves, in rough priority:
- **Fix the `--handle` dispatch completion gap** (see threads) — make `/jarvis`-style text dispatch either wait synchronously or hand off to the long-lived daemon, so cards don't stick on "thinking".
- **Kill the duplicate daemon** — two `jarvis_voice.main --hidden` processes are running (PIDs were 2620 + 17284), plus two `run_server.py`. Looks like a double autostart; they contend for `status.json`.
- **Upgrade brief rendering** — `/brief` viewer is honest pre-wrap text (zero-dep v1). Add real markdown rendering when worth it.
- **Verify the orb's WebSocket channel** — separate from the cards (see threads).

## What's worrying me
(JARVIS's read.) The dashboard's *card* data is solid — it reads `runtime/status.json` + `state.md` by file-poll, and a real dispatch was proven to drive it idle→thinking→idle→brief end to end. The fragile part is *who runs the dispatch*: the production daemon does it correctly, but the one-shot `python -m jarvis_voice.main --handle` CLI writes "thinking" then exits before Hermes finishes and kills its own dispatch thread — leaving a card lying "working" forever. The running daemons don't adopt that orphaned dispatch (no IPC handoff). So text-channel dispatch via `--handle` is structurally incapable of completing a run today.

## What I almost forgot
The orb's satellite lights are a **different channel** from the dashboard cards. Cards = file-poll of `status.json` (verified working). The orb = `events_bridge` POSTing to a WebSocket bus on `ws://localhost:8300` (`useAgentEvents.ts`), consumed by the home `/` orb, NOT the cards. That WebSocket path is still **unverified** — I only proved the file-poll half. Also still true from the last park: `compass.md` is on its template (`bet = null`), so the ambient-context surface on the home page points at an unfilled file until `/compass refresh`.

## Threads I'm tracking
- **RESOLVED since last park:** "No agent runners exist" is no longer true. Hermes profiles (all 15) + `SubagentClient` ARE the bus-connected runners. Proven live 2026-06-06: a real Mercedes dispatch wrote thinking→idle→brief to the bus and the dashboard reflected every step. The runner→bus→UI bridge works.
- **`--handle` completion gap** (new) — described above. The real fix is sync-wait or daemon handoff.
- **Duplicate daemons** (new) — two `jarvis_voice.main` + two `run_server.py`. Decide which to keep, kill the rest, fix autostart.
- **The `web/` folder at repo root** (still open from last park) — separate Next.js + supabase app, role next to jarvis-ui v3 still undecided. Archive or define.
- **Original go-live bootstrap still pending** (from last park) — GCal OAuth, ElevenLabs agent creation, `.env.local` secrets. Needed for the home `/` orb, NOT for `/dash` (which runs standalone).

## Notes
What shipped this session (all typechecks clean, verified live on `localhost:3001`):
- **Phase 1 — run-history + briefs.** Rewrote the `state.md` parser in `lib/agentsActivity.ts` — the old regex only matched `date HH:MM | task | slug` and silently dropped the richer per-agent formats (date-only, multi-pipe). Mercedes went from a handful of visible runs to 14, Aston to 8. Cards now show last-run + a `latest brief ›` link. New `/api/brief` route + `/brief` viewer (sandboxed markdown reader in `lib/vault.ts: readVaultMarkdown`).
- **Phase 2 — KPIs.** New `lib/kpis.ts` parses Lambo's `board.md` (Auctus pipeline + internship D2D funnel) → `/api/kpis` → `KpiPanel.tsx` funnel bars + KPI grid on `/dash/auctus`. Honest `hasData:false` while `log.csv` is empty — no faked numbers.
- **Phase 3 — rollup.** `/dash` index rebuilt from "N working" counts to a real cross-business cockpit: `lib/rollup.ts` (pure) + `RollupClient.tsx` — per-business health, error banner, headline-KPI slot, recent-briefs feed across all four businesses.
- **Two pre-existing bugs fixed:** `lambo` missing from `useAgentEvents.ts` `INITIAL` map (broke typecheck); `BUSINESSES`/`BUSINESS_LABELS` lived in the server-only `agentsActivity.ts` and the new client rollup imported them → dragged `fs` into the client bundle → 500'd `/dash`. Moved both constants to client-safe `config/agents.ts`, re-exported from `agentsActivity.ts` for server importers.
- **Dev server** left running on `:3001` (`npm run dev`; `npm run kill` to stop). `.next` + `node_modules` are gitignored so auto-commit won't sweep build junk.
- Smoke-test Mercedes brief + its `state.md` line were created during the live-dispatch proof, then deleted; `status.json` mercedes reset to idle/null.
