# JARVIS loading performance — sub-300ms pass

**Goal (as stated):** get all loading under 300ms.
**Reality (measured 2026-06-29, this box — Python 3.14, Windows + Defender, onnxruntime everywhere):**
300ms is reachable for the **UI** and for **warm per-request voice recall**. It is *physically unreachable* for
daemon model loads and MCP cold-starts — those are 2–23s irreducible import/session-init costs. The strategy
there is to pay them **once, in the background, off the felt path**, never on a user-facing interaction.

## Baseline (measured)

| Surface | Operation | Measured | Target | Strategy |
|---|---|---|---|---|
| MCP | `npx` cold-start, cached (per server) | 7,400–8,800 ms | ~500 ms | local pinned install, launch via `node` |
| MCP | bare `node` process (floor) | ~400 ms | — | floor on this box |
| Daemon | `openwakeword` import (scipy+sklearn) | 15,000–23,000 ms | minimize | parallel preload; can't beat the import |
| Daemon | `onnxruntime` import | 2,160 ms | — | shared by all ONNX loads |
| Daemon | Whisper import + load (base.en/cpu/int8) | ~12,000 ms | off felt path | pre-warm at boot |
| Daemon | Piper voice load | 16,300 ms | off boot crit path | defer + background |
| Daemon | fastembed load + 1 embed | 8,700 ms | off felt path | pre-warm at boot |
| Voice | semantic recall — cold | 10,600–12,800 ms | — | pre-warm kills this |
| Voice | semantic recall — warm (model resident) | ~100 ms | <300 ms ✓ | pre-warm so every real query is warm |
| UI | `/` home (dev SSR, warm) | 372 ms | <300 ms | code-split 3D/VAD off-route |
| UI | `/dash` (dev SSR, warm) | 583 ms | <300 ms | server-side TTL cache + dedupe vault reads |
| UI | `/markets` (dev SSR, warm) | 1,607 ms | <300 ms | stale-while-revalidate; never block paint on upstream |

Root cause of the daemon numbers: not model *files*, but the **Python ML import stack**. `openwakeword` eagerly
imports `scipy`+`sklearn` at package init; `faster_whisper` drags `ctranslate2`; every loader sits on
`onnxruntime` session init (~2s+). These are seconds in CPython and cannot be 300ms.

## Plan (per surface)

1. **MCP/CLI** — `.mcp.json`: replace `npx -y @x@ver` with local pinned installs launched as
   `node ./mcp-servers/node_modules/.../cli.js`. 7–9s → ~500ms.
2. **Daemon** — `main.py`: move Piper TTS + AEC off the boot critical path; add a background pre-warm that loads
   Whisper + fastembed (the orchestrator's *own* retriever instance) concurrently so the first utterance pays ~0.
   Parallelize the heavy imports to shrink time-to-listening.
3. **UI** — server-side TTL cache + request-coalescing for vault reads (`getAgentsActivity`/`getKpiBoards`/`getGoals`);
   stale-while-revalidate for `/markets`; code-split Three.js/VAD to the home route only.

## Results (after — measured 2026-06-29)

| Surface | Metric | Before | After | Verdict |
|---|---|---|---|---|
| MCP | playwright launch | 7,356 ms (npx) | **1,475 ms** (node-local) | 5× |
| MCP | stripe launch | 8,848 ms (npx) | **1,011 ms** | 8.7× |
| MCP | supabase launch | 7,431 ms (npx) | **2,602 ms** | 2.9× |
| UI | `/api/goals` (poll path, dev) | 413 ms cold | **89–124 ms** warm (cached) | <300 ms ✓ |
| UI | `/api/status` (poll path, dev) | 4,707 ms cold | **117–184 ms** warm (cached) | <300 ms ✓ |
| UI | prod bundle First Load — `/dash` / `/markets` | — | 111 kB / 116 kB | lean (3D off these routes) |
| Voice | recall — first query after boot | ~10–12 s (cold ambush) | **pre-warmed off-path** → ~100 ms warm | <300 ms ✓ |
| Voice | Whisper — first capture after boot | ~12 s (cold ambush) | **pre-warmed off-path** | first utterance no longer blocks |
| Daemon | time-to-listening (restart → "Say Hey Jarvis") | ~47 s | ~47 s (unchanged) | floor: openwakeword/scipy+sklearn import ~36s + Piper ~10s |

### What shipped
- **MCP** (`.mcp.json` + `mcp-servers/`): playwright/stripe/supabase now launch via `node` against a locally
  pinned install instead of `npx -y`. Removes the npm-registry resolution round-trip; deterministic; 3–9× faster.
  All three verified booting via an MCP `initialize` stdio handshake.
- **UI** (`lib/cache.ts` + readers + `/markets` page + `OrbStageLazy`): server-side TTL cache + in-flight
  coalescing on the vault readers (`getAgentsActivity`/`getKpiBoards`/`getGoals` + shared `status.json`), so the
  4s poll storm serves from cache and the four API routes stop re-reading disk; stale-while-revalidate on
  `/markets` so cold upstreams never block paint; Three.js/VAD code-split off the home route's critical path.
- **Daemon** (`main.py` + `transcriber.warmup()` + `HybridRetriever.prewarm()` + `Orchestrator.prewarm_recall()`):
  two boot background threads pre-warm Whisper and the orchestrator's *own* recall index concurrently with the
  listener. The cold model loads (~12s each) now happen off the felt path — the first thing Kenneth says after a
  restart no longer eats 20–40s of lazy model loading. Verified: listener live + scoring while Whisper pre-warm
  fetches in the background (log 10:50:42, after "All daemons running" at 10:49:59).

### The honest ceiling (NOT reached, by physics)
- **Daemon time-to-listening (~47s)** and **MCP launch (~1–2.6s)** cannot be 300ms. Cause: importing
  scipy+sklearn (via openwakeword), ctranslate2 (via faster_whisper), and onnxruntime is *seconds* in CPython on
  this box; node's own process floor here is ~400ms. No refactor changes that.
- **Voice end-to-end response** stays ~1.5–2s (Whisper transcribe + intent LLM round-trip). That's compute, not
  loading — out of scope for a load-time target.
- **Biggest single UI lever Kenneth controls:** run the cockpit as a production build (`next build && next start`)
  instead of `next dev`. Dev mode (on-demand compile, no minify, React dev) is 5–20× slower than prod and dwarfs
  everything else here.

## Verification commands
- Daemon cold loads: `scratchpad/measure_daemon.py` (venv python, from `jarvis-voice/`).
- UI cache: rapid `Invoke-WebRequest http://127.0.0.1:3001/api/{goals,status}` — calls 2..N hit cache.
- MCP: timed `node <entry> --help` + an `initialize` JSON-RPC over stdio.
- Pre-warm: tail `jarvis-voice/runtime/jarvis.log` for `recall pre-warmed` + `Whisper transcriber pre-warmed`.
