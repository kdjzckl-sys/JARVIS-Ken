/**
 * Per-agent four-tone palette, derived from the EXISTING colors in
 * `config/agents.ts`. We never invent new hues — every tone is computed by
 * lightening / darkening / desaturating each agent's on-screen color so the
 * 3D agent-orbs read as the same agent the CSS ring used to show.
 *
 * Tone roles (consumed by AgentOrb + ConnectionLine):
 *   core   — the agent's identity color; particle hue + line color when active
 *   soft   — lighter tint; label text + active-line glow
 *   white  — near-white, hue-preserved; traveling packets + the white-hot core
 *   deep   — darkened; idle-line color + error desaturation target
 *
 * Base color rule mirrors `OrbitalAgents.tsx` exactly (`glow ?? color`) so a
 * dark-bodied agent (Mercedes #0a0a0a, Pagani #1a1a1a) shows its glow tone
 * rather than a near-black sphere that wouldn't register against the HUD.
 *
 * This module allocates THREE.Color objects at import time only — never inside
 * a render or a useFrame loop.
 */
import * as THREE from "three";
import { AGENTS, type AgentCodename, type AgentDef } from "@/config/agents";

export interface AgentPalette {
  core: string;
  soft: string;
  white: string;
  deep: string;
}

function toHex(c: THREE.Color): string {
  return `#${c.getHexString()}`;
}

/**
 * Build the four-tone palette from an agent definition. `glow ?? color` is the
 * identity tone (same choice the satellite CSS makes); soft/white/deep are HSL
 * offsets off it so they always stay in the agent's own hue family.
 */
export function deriveAgentPalette(def: AgentDef): AgentPalette {
  const base = new THREE.Color(def.glow ?? def.color);
  const hsl = { h: 0, s: 0, l: 0 };
  base.getHSL(hsl);

  const core = new THREE.Color().setHSL(hsl.h, hsl.s, hsl.l);
  const soft = new THREE.Color().setHSL(
    hsl.h,
    Math.max(0, hsl.s * 0.85),
    Math.min(1, hsl.l + 0.2),
  );
  // White-hot: keep a whisper of the hue so the core doesn't read as a flat
  // white blob, but push lightness high and saturation low.
  const white = new THREE.Color().setHSL(
    hsl.h,
    Math.min(1, hsl.s * 0.3),
    0.93,
  );
  const deep = new THREE.Color().setHSL(
    hsl.h,
    hsl.s,
    Math.max(0.05, hsl.l * 0.4),
  );

  return {
    core: toHex(core),
    soft: toHex(soft),
    white: toHex(white),
    deep: toHex(deep),
  };
}

/**
 * Precomputed palette for every agent. Stable object identity per agent, so
 * components can pass it straight through without re-deriving each render.
 */
export const AGENT_PALETTES: Record<AgentCodename, AgentPalette> =
  Object.fromEntries(
    (Object.keys(AGENTS) as AgentCodename[]).map((code) => [
      code,
      deriveAgentPalette(AGENTS[code]),
    ]),
  ) as Record<AgentCodename, AgentPalette>;
