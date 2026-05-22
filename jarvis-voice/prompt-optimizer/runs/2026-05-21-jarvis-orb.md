# Orb UI — prompt-optimizer run

> Source: Kenneth's `/plan` request, 2026-05-21.
> Optimizer: `jarvis-voice/prompt-optimizer/prompt-optimizer.md`.
> Target: regenerate `jarvis-ui/apps/web/components/Orb.tsx` (canvas-based replacement of pure-CSS orb).

## Raw input

> Create a single HTML file with an 800x800 `<canvas>` that looks like an AI "thinking" screen: a rotating 3D orb made of orbiting dots, with pulses traveling across its surface. Underneath, small text cycles through tasks. Loop the animation smoothly. This orb should be in a shade of light blue. When the agents are in use; it should zoom in the orb to the agents orb (Aston: dark green, BMW: two tone- Blue and black, Bugatti: two tone- black and orange, Extro: two tone- Blue and white, Ferrari: Red, Ford: two tone- bronze and red, Kenny: two tone- green and red, Mercedes: Black, Midas: Golden, Nissian: two tone- silver and black, Ultron: two tone-silver and red).

## Optimized Prompt

Build a JARVIS thinking-orb component for `jarvis-ui/apps/web/components/Orb.tsx` (Next.js 15, React 19, TypeScript). Replace the existing pure-CSS orb; keep the export signature `Orb({ state, amplitude, onActivate })`, `OrbState` union, and `OrbStateCycler` so `OrbStage.tsx` does not change.

**Visual**
- 800×800 logical canvas, responsive via CSS `width: 32vmin; height: 32vmin; aspect-ratio: 1`.
- ~7000 particles distributed on a unit sphere via Fibonacci spiral.
- Render with `@react-three/fiber` + `three`, `THREE.Points` + `THREE.ShaderMaterial`, additive blending, transparent background.
- Vertex shader displaces each point along its radial normal by a value-noise field (`vnoise(position * 2.4 + uTime * uSpeed)`), modulated by uniforms `uDistort`, `uSpeed`, `uScale`, `uAmplitude`.
- Fragment shader renders soft circular points (smoothstep falloff, discard outside r=0.5).
- Add 2–3 great-circle "pulse" waves: an extra uniform `uPulses[3]` (vec4: axis.xyz + phase) advanced in `useFrame`; vertex shader brightens points where `dot(normal, axis) ≈ cos(phase)`.
- Idle palette: light blue `#7ec4ff` core, faint `#bfe1ff` highlights.

**State table** (idle, connecting, listening, thinking, talking, error) — port verbatim from `jarvis-ui-legacy/src/components/theater/CentralOrb.tsx:MODES`, swap idle/listening/speaking colors to the light-blue family:
- idle: distort 0.16, speed 0.30, color #7ec4ff, pulse 0.03, pulseHz 0.4
- connecting: distort 0.20, speed 0.60, color #9ad3ff, pulse 0.05, pulseHz 1.0
- listening: distort 0.30, speed 1.20, color #aee0ff, pulse 0.10, pulseHz 2.0
- thinking: distort 0.42, speed 1.60, color #b8aeff, pulse 0.06, pulseHz 1.4 (slight violet drift)
- talking: distort 0.38, speed 1.00, color #c4ecff, pulse 0.12, pulseHz 2.4
- error: distort 0.05, speed 0.10, color #ff7070, pulse 0.01, pulseHz 0.2

**Amplitude**: `amplitude` prop (0..1) smooths via exponential filter (attack 0.08s, release 0.25s), feeds `uAmplitude`. Uniform pushes radial displacement +30% at peak.

**Per-agent zoom override**: Subscribe to `useAgentEvents()`. When any agent is `dispatched`, switch the active palette to that agent's `orbPalette` (primary, optional secondary) and scale the orb +18% (transform on the Canvas wrapper, 600ms ease-in-out). Two-tone agents alternate dots between primary and secondary using `mod(gl_VertexID, 2)`. When all agents return to idle, palette returns to light blue.

**Cycling task text**: Below the canvas, a 12px text line cycles through 5 phrases every 2.4s with crossfade. Idle phrases: `"awaiting input"`, `"watching the wiki"`, `"compass holds"`, `"agents idle"`, `"system green"`. When an agent is dispatched, swap to that agent's task phrases (e.g., Mercedes dispatched → `"scanning industry verticals"`, `"surfacing AI gaps"`, …).

**Click-to-activate**: forward `onActivate` to the wrapping `<button>` so the existing `OrbStage` start/stop flow keeps working. ARIA labels per state, button focus ring.

**Acceptance**
1. `npm run dev` → orb renders at /, light blue, no console errors.
2. Dev cycler (existing `OrbStateCycler`) flips through all six states with visible distinct behavior.
3. `window.dispatchEvent(new MessageEvent('message', { data: JSON.stringify({ type: 'agent.dispatched', agent: 'ferrari', correlationId: 'test', task: 'decode cluely' }) }))` from console (or test WS message) — orb turns red within 600ms.
4. `prefers-reduced-motion: reduce` halts all `useFrame` animation and renders a static sphere.
5. `npm run typecheck` clean.

**Files touched**
- `jarvis-ui/apps/web/components/Orb.tsx` — rewrite (canvas replaces CSS).
- `jarvis-ui/apps/web/config/agents.ts` — add 7 agents (extro, ford, kenny, midas, nissan, ultron, pagani) + `orbPalette: { primary: string; secondary?: string }` field on all 12.
- `jarvis-ui/apps/web/hooks/useAgentEvents.ts` — expand `INITIAL` to all 12 codenames.
- `jarvis-ui/apps/web/package.json` — add `three`, `@react-three/fiber`, `@types/three`.
- `jarvis-ui/apps/web/app/globals.css` — remove `.orb-core / .orb-halo / .orb-ring / .orb-highlight` rules (lines 60–183) and `[data-orb-state="*"]` blocks; keep `.agent-sat-*` rules (still used by `OrbitalAgents.tsx`).

## Ultra-Compressed Prompt

Replace `jarvis-ui/apps/web/components/Orb.tsx` with an R3F canvas: 7000-point Fibonacci-spiral sphere, noise-displaced vertex shader, additive points, 800×800 logical / 32vmin CSS. Port `CentralOrb.tsx` MODES table from `jarvis-ui-legacy`, retune idle/listening/talking to light-blue family. Subscribe `useAgentEvents()`; on dispatched, switch palette to that agent's `orbPalette` (primary, secondary if two-tone — alternate dots via `mod(gl_VertexID, 2)`), scale wrapper +18% (600ms ease). Cycling task text below (5 phrases × 2.4s crossfade). Expand `config/agents.ts` to 12 codenames (add extro, ford, kenny, midas, nissan, ultron, pagani) with `orbPalette` per the spec table; expand `useAgentEvents` INITIAL. Install `three @react-three/fiber @types/three`. Keep `Orb` / `OrbState` / `OrbStateCycler` exports unchanged.

## What I Interpreted

- "Single HTML file with 800×800 canvas" → component in the existing Next.js cockpit, not a standalone HTML (decision already locked in `/plan`).
- "Rotating 3D orb of orbiting dots with pulses" → particle sphere with great-circle pulse waves (matches the legacy `CentralOrb` shader pattern; new addition is the pulse uniform array).
- "Zoom in the orb to the agents orb" → central orb adopts agent palette + scales up; not a literal camera-zoom to a satellite. Cheaper to ship, reads identically to a user.
- "Two-tone" → alternate-vertex coloring in shader rather than two separate spheres.
- Nissian → Nissan (typo).

## Missing Context

- Pagani's two-tone wasn't in Kenneth's list — assigning carbon `#1a1a1a` + gold `#b88c0c` per the plan default. Override on request.

## Token-Saving Strategy

- Removed "single HTML file" framing — committed in plan to integrate into existing cockpit. Saves rebuilding boilerplate.
- Compressed the 12-agent color table by referencing the agents config — implementation reads it once, no need to restate hex codes in component logic.
- Pointed at the legacy `CentralOrb.tsx` as the port source rather than respecifying the shader from scratch — saves ~600 tokens of GLSL prose.
- Folded acceptance criteria into 5 numbered tests rather than narrative paragraphs.
