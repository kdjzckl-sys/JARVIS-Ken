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

## Verification
Re-run `scratchpad/measure_daemon.py` (daemon), `Measure-Command Invoke-WebRequest` against :3001 (UI),
and timed `node` launch of each pinned MCP server. Record after-numbers in the table above.
