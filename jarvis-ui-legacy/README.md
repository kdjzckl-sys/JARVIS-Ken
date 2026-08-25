# jarvis-ui — the cockpit

Next.js + Tailwind + TypeScript. Reads the JARVIS markdown vault directly from disk. Two visual modes, toggleable: **operator** (default, calm, dense, legible) and **theater** (the Iron Man HUD fantasy).

No database. No auth in the app (Cloudflare Access handles it when deployed). Writes are append-only — never overwrites.

## Run

```bash
cd jarvis-ui
npm install         # legacy-peer-deps is preconfigured via .npmrc
cp .env.local.example .env.local
# edit VAULT_PATH if your vault isn't at the Windows default
npm run dev         # http://localhost:3001
```

Different port from `web/` on purpose (3001 vs 3000) so both can run side-by-side.

## Modes

| Mode | Default | How |
| --- | --- | --- |
| Operator | yes (on first load) | calm, near-black background, one accent color, no ambient animation |
| Theater | opt-in | translucent HUD panels, corner brackets, scan-line wash, rotating wireframe rings, reactor pulse, "JARVIS online" boot once per session |

Toggle:
- **Press backtick (`` ` ``) anywhere outside a text input** — instant flip
- Or click the **Operator / Theater** pill in the header

The toggle is a `data-mode` attribute on `<html>` plus two sets of CSS custom properties. Components read variables — they never branch on mode. To add a third theme, define one more `[data-mode="…"]` block in [src/app/globals.css](src/app/globals.css) and add a button to [ModeToggle](src/components/ModeToggle.tsx).

## The hard rule of theater mode

**Decoration goes around the data, never on top of it.** Rotating rings and corner brackets live outside the panel body. Scan-line wash is `mix-blend-mode: screen` at low opacity so text on top stays crisp. If a flourish ever makes text harder to read, it gets cut.

## Layout

Single-screen cockpit. Desktop-first. Five panels:

1. **Compass** — the bet (largest text on screen), refresh-due countdown, 90-day signals
2. **Today's contract** — ON areas with outcomes, OFF areas with return dates
3. **Blocks today** — derived from cadence + today's daily-note `### HH:MM` entries, with hit/missed/partial status
4. **Areas** — 11+ tiles, dot indicator for on/off/idle, click → area detail page
5. **Drift watch** — three signals over 7 days: days without compass work, intent/output divergence, non-negotiable violations

Always-visible footer: **Quick Capture** input. Hits `/api/capture`, appends to `inbox.md`. `Cmd/Ctrl+K` to focus. Toggle "Decision" to tag as `[DECISION]` for `/morning` to route.

## How the vault gets read

Pure server-side filesystem reads from `VAULT_PATH`. The data layer lives in [src/lib/vault/](src/lib/vault):

- [paths.ts](src/lib/vault/paths.ts) — every file path the app touches
- [md.ts](src/lib/vault/md.ts) — section-splitter, bullet parser, mtime helper
- [parse.ts](src/lib/vault/parse.ts) — one parser per file type (compass, today, cadence, area state, area parked, inbox)
- [today-blocks.ts](src/lib/vault/today-blocks.ts) — joins cadence blocks with today's `### HH:MM` entries to compute block status
- [drift.ts](src/lib/vault/drift.ts) — walks the last 7 daily notes, counts the three drift signals
- [snapshot.ts](src/lib/vault/snapshot.ts) — one parallel read for the whole dashboard
- [write.ts](src/lib/vault/write.ts) — append-only, mkdir-p, retry on EBUSY/EPERM (Syncthing race)
- [types.ts](src/lib/vault/types.ts) — the contract the UI consumes

Pages are server components. `AutoRefresh` polls `router.refresh()` every `NEXT_PUBLIC_POLL_SECONDS` (default 5s) so vault edits from Claude Code / voice / Syncthing surface without a manual reload.

## Writes

Only two paths:

| Route | Effect |
| --- | --- |
| `POST /api/capture` | Append `- [YYYY-MM-DD HH:MM] {[DECISION] }<text>` to `inbox.md` |
| `POST /api/checkoff` | Append a `### HH:MM — <block>` + `- Hit: y\|n\|partial` block to today's daily note |

Both go through [write.ts](src/lib/vault/write.ts) which:
- creates parent dirs as needed
- retries up to 5 times on EBUSY/EPERM/ENOENT (Syncthing lock contention)
- ensures a trailing newline before append (prevents silent line-joining)
- never opens a file with `w` — append-only on purpose

## Adding a new section / panel

1. Add a parser in [src/lib/vault/parse.ts](src/lib/vault/parse.ts) returning a typed shape from [types.ts](src/lib/vault/types.ts)
2. Add it to [snapshot.ts](src/lib/vault/snapshot.ts) via Promise.all
3. Create a Panel component in [src/components/panels/](src/components/panels/) — use `<Panel decorate={mode === "theater"}>` for the HUD frame
4. Drop it into the grid in [src/app/page.tsx](src/app/page.tsx)

## Deploying (later)

Spec calls for Mac Mini + PM2 + Cloudflare Tunnel. Quick reference:

```bash
# on the Mac Mini
npm run build
pm2 start "npm start" --name jarvis-ui --cwd /path/to/jarvis-ui
pm2 save
# expose via cloudflared tunnel route
cloudflared tunnel route dns <tunnel> jarvis.<your-domain>
```

Cloudflare Access in front means the app assumes the requester is you — no auth in the app itself.

## v2 visual upgrade — particle storms + agent streams

The theater-mode orb-first layout was extended with audio-reactive motion and inter-agent particle flows. The old `SPEAKING / IDLE` text label is gone — state is now encoded entirely through motion.

### What changed

- **Central orb is audio-reactive.** `CentralOrb` takes an `amplitude` prop (0–1). The vertex shader uses it to push particles outward (`uAmplitude`), and the speed/distort/scale uniforms accept it. A two-rate envelope (80ms attack / 250ms release) inside `useFrame` keeps the motion from juddering on 15Hz samples.
- **No SPEAKING/IDLE label.** Removed from `AgentStatusOverlay`. Identifying agent codenames (under each orbital sphere) stay.
- **Inter-agent streams.** New `AgentStreams` component: a single 2D canvas overlaying the viewport. While an agent's `state === "thinking"`, particles flow center→agent in the agent's brand color (~35 Hz spawn). On `thinking → !thinking` transition, an ~800ms reverse-flow burst of ~28 particles flows agent→center. Single rAF loop, paused on `document.hidden`, capped at 1200 particles total.
- **Agent error label.** When an agent enters `error` state with a `last_error` message, a brief readable label appears under the orb for 3 seconds (then the persistent red pip remains until the next dispatch). This is the one explicit exception to the no-state-labels rule — errors must be legible.
- **Agent registry extracted.** `src/config/agents.ts` is the single source of truth for codename, business, role, brand color, glow override, position (clock-face angle in degrees), and `voiceCapable`. `AgentStatusRing` and `AgentStreams` both consume it.

### How audio reactivity works (and why the browser doesn't touch the mic)

The Python `jarvis-voice` process owns the entire audio stack — `Recorder` for input, `Speaker` + `AudioOut` for output. Running an `AnalyserNode` in the browser at the same time would cause OS-level mic contention. Instead, amplitude is tapped where the audio already exists:

- `recorder.py` computes RMS in its sounddevice callback and forwards it via an `amp_callback` parameter.
- `audio_out.py` (the streaming barge-in path) computes RMS per chunk and forwards likewise.
- `main.py` wires both callbacks through a `_throttled_amp_callback("mic" | "tts")` factory that writes to `status_bus.set_amp()` at ≤15 Hz.
- `status_bus.py` exposes new fields `mic_amp`, `tts_amp` (both `0..1`) in `status.json`, dedupes writes at 3-decimal precision.
- The existing SSE channel at `/api/status/events` delivers fresh values to the UI in ~50 ms.

The SAPI fallback TTS path doesn't tap amplitude — it goes through `pyttsx3` which doesn't expose the audio buffer. Piper (the default) does, and that's the main voice path.

### How agent dispatch wires up

The honest answer to "can Kenneth wire a new agent without me?": **yes for any of the existing five — `subagent_client.SubagentClient.dispatch` already writes `state="thinking"` on start, `state="idle"` or `state="error"` + `last_error` on finish.** Both visuals (orbital glow + return-stream burst + error label) work out-of-box.

To add a brand-new agent codename:

1. `jarvis-voice/jarvis_voice/status_bus.py`: append to the `_AGENTS` tuple.
2. `jarvis-ui/src/config/agents.ts`: add an entry with codename, business, role, color, position, voiceCapable.
3. `jarvis-ui/src/components/theater/AgentStatusOverlay.tsx` FALLBACK: extend the agents object (the new codename needs a default snapshot or `mergeWithFallback` will skip it).
4. `jarvis-ui/src/components/theater/AgentStreams.tsx`: extend `emptyStates()` and `emptySpawnAcc()`.
5. Add a Hermes profile under `%LOCALAPPDATA%\hermes\profiles\<codename>\` with its own `.env`, `config.yaml`, `SOUL.md`.
6. Add an entry under `agents:` in `jarvis-voice/config.yaml`.

The tri-point requirement (status_bus + agents.ts + Hermes profile) is the friction. A future improvement is to generate the agents.ts registry from a shared YAML at build time, but it's not built today.

### The four visual states (central orb)

State is mapped from `status.json#main`:

| `main`     | Orb visual                                                        | Audio source |
| ---------- | ----------------------------------------------------------------- | ------------ |
| `idle`     | Slow drift, low pulse, baseline cyan.                             | None.        |
| `listening`| Faster motion, slightly brighter cyan, particles push outward with **mic amplitude**. | `mic_amp` |
| `thinking` | Purple shift, higher distort, faster speed.                       | None.        |
| `speaking` | Brighter cyan, particles push outward with **TTS amplitude**.     | `tts_amp` |
| `offline`  | Flat, desaturated, near-still.                                    | None.        |

State transitions are smooth because every shader uniform is mutated frame-by-frame against the current `MODES[mode]` config — there are no hard cuts.

## When you're done reading

Three things to know, per spec:

1. **Is operator mode genuinely good on its own?** Yes — that's where I put the design effort. Five panels, single screen, no scrolling on the main view. Typography hierarchy: compass bet is the largest text on the page, eyebrow labels are 10.5px monospace at 0.18em tracking, body data is 12.5–13px. One accent color used only for the active/on state, not as wallpaper.
2. **Closest call where theater mode almost hurt readability**: the scan-line wash inside panels. First pass was solid blue at 25% opacity — beautiful, but it dropped contrast on the muted body text. Fix: `mix-blend-mode: screen` at low opacity + a vertical gradient (transparent → faint → transparent) so the line only ever brushes through one band of the panel at a time. Decoration stays, text contrast stays.
3. **One thing from the movie UI deliberately NOT built**: the floating wireframe globe / 3D head profile / animated swirling data ribbons. There's no honest place for them in this layout that doesn't either (a) cover real text or (b) become a meaningless animated GIF in the corner. Per the spec's rule — decoration around the data, never on it — the trade wasn't worth it. The rotating rings around each panel keep the "Iron Man interface" reading while leaving every pixel of the data area clean.
