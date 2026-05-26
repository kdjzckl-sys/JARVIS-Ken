"use client";

import { useEffect, useMemo, useReducer, useRef, useState } from "react";
import {
  AGENTS,
  AGENT_CODENAMES,
  type AgentCodename,
} from "@/config/agents";
import { AGENT_PALETTES, type AgentPalette } from "@/lib/agentPalette";
import { useAgentEvents, type AgentLiveState } from "@/hooks/useAgentEvents";

/**
 * Bridges the existing event-bus hook (`useAgentEvents`, ws://localhost:8300)
 * into the data shape the 3D scene needs — WITHOUT touching useAgentEvents or
 * introducing a Zustand store.
 *
 * All twelve agents are ALWAYS rendered, distributed on a Fibonacci sphere, so
 * the scene reads as a persistent neural-network ring (matching the prior CSS
 * satellite ring). The bus only drives each orb's *energy*, not its presence:
 *
 *   on mount        ⇒  spawning (flies out from centre, 800ms) → idle (dim)
 *   bus dispatched  ⇒  working  (the fire-up)
 *   bus error       ⇒  error
 *   bus complete    ⇒  idle (dim) — the orb stays in the ring, it just cools
 *
 * Dev injector: in non-production, `window.jarvisAgents` exposes
 * launchAgent / setAgentState / shutdownAgent so the scene can be driven from
 * the browser console without a live bus (the prompt's verification steps).
 */

/** Radius of the ring the agent-orbs sit on (scene units). */
export const SCENE_RADIUS = 84;

/**
 * Horizontal stretch on the scatter. The viewport is landscape, so the ring has
 * far more room left/right than top/bottom — stretching X fills that unused
 * width AND pushes the side orbs clear of JARVIS's central footprint. The
 * top/bottom of the ring is the binding constraint (least screen room), so the
 * extra spread goes sideways. 1.0 = circular.
 */
const HORIZONTAL_STRETCH = 1.25;

/**
 * Per-agent radial nudge (× base radius), applied after placement so it can only
 * push an orb further OUT from JARVIS. Use it to pull a specific orb off the
 * centre when its scatter slot crowds the middle. Y is clamped to the frame-safe
 * limit (see buildScatter), so a nudge near the top/bottom spends itself
 * sideways rather than clipping off-screen. Default 1.0.
 */
const RADIUS_NUDGE: Partial<Record<AgentCodename, number>> = {
  ford: 1.12,
  nissan: 1.12,
};

const SPAWN_MS = 800;

export type AgentPhase =
  | "spawning"
  | "idle"
  | "connecting"
  | "working"
  | "error"
  | "shutting_down";

export interface RenderAgent {
  codename: AgentCodename;
  label: string;
  palette: AgentPalette;
  phase: AgentPhase;
  /** Target position on the distribution sphere (orb lerps toward this). */
  targetPosition: [number, number, number];
  /** Stable 0..1 seed for per-orb drift phase offset. */
  seed: number;
}

type EffectiveKind = "idle" | "dispatched" | "error";

interface RegistryEntry {
  phase: AgentPhase;
  enteredAt: number;
}

/** Tiny deterministic RNG so scattered positions are stable across renders. */
function mulberry32(seed: number): () => number {
  let s = seed;
  return () => {
    s |= 0;
    s = (s + 0x6d2b79f5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** Minimum centre-to-centre spacing between orbs (scene units, ~3× orb radius). */
const MIN_SEPARATION = 33;

/**
 * Scattered-but-non-overlapping positions for all agents, generated once.
 * Dart-throwing: for each agent try random points in an annulus and keep the
 * first that clears MIN_SEPARATION from every placed orb (or, failing that
 * after many tries, the most-separated candidate). Deterministic seed → stable
 * layout across renders. Kept near the XY plane (tiny z) so screen spacing
 * matches world spacing and nothing hides behind anything else.
 */
function buildScatter(): Record<AgentCodename, [number, number, number]> {
  const rng = mulberry32(0xa11ce5);
  // rMin is the CLEARANCE FLOOR: every orb sits at least this far from centre,
  // which keeps the whole ring outside the central JARVIS orb and its filament/
  // spark animation (they fill the screen centre). rMax keeps the top/bottom
  // orbs inside the frame. The band is intentionally thin so the orbs form a
  // clean shell around JARVIS rather than crowding into him.
  //   Orbs still overlap JARVIS?   → raise the 0.9 rMin factor.
  //   Top/bottom orbs clipping?    → lower the 1.05 rMax factor.
  const rMin = SCENE_RADIUS * 0.9;
  const rMax = SCENE_RADIUS * 1.05;
  const minD2 = MIN_SEPARATION * MIN_SEPARATION;
  const placed: { x: number; y: number }[] = [];
  const out = {} as Record<AgentCodename, [number, number, number]>;

  for (const code of AGENT_CODENAMES) {
    let bestX = 0;
    let bestY = 0;
    let bestNearest = -1;
    for (let attempt = 0; attempt < 120; attempt++) {
      const ang = rng() * Math.PI * 2;
      const rad = rMin + rng() * (rMax - rMin);
      const x = Math.cos(ang) * rad;
      const y = Math.sin(ang) * rad;
      let nearest = Infinity;
      for (const p of placed) {
        const dx = x - p.x;
        const dy = y - p.y;
        const d2 = dx * dx + dy * dy;
        if (d2 < nearest) nearest = d2;
      }
      if (nearest >= minD2) {
        bestX = x;
        bestY = y;
        break;
      }
      if (nearest > bestNearest) {
        bestNearest = nearest;
        bestX = x;
        bestY = y;
      }
    }
    placed.push({ x: bestX, y: bestY });
    // Separation is enforced on the circular coords; the X stretch + per-agent
    // nudge are applied only to the final placement, so they can only push orbs
    // further apart / further out. Y is capped at the frame-safe limit (1.07×)
    // so an outward nudge near the top/bottom can't clip off-screen.
    const nudge = RADIUS_NUDGE[code] ?? 1;
    const maxAbsY = SCENE_RADIUS * 1.07;
    const ny = Math.sign(bestY) * Math.min(Math.abs(bestY) * nudge, maxAbsY);
    out[code] = [bestX * nudge * HORIZONTAL_STRETCH, ny, (rng() * 2 - 1) * 8];
  }
  return out;
}

const SCATTER_POSITIONS = buildScatter();

function seedOf(code: string): number {
  let h = 0;
  for (let i = 0; i < code.length; i++) h = (h * 31 + code.charCodeAt(i)) >>> 0;
  return (h % 997) / 997;
}

export function useAgentScene(): {
  renderAgents: RenderAgent[];
  busConnected: boolean;
} {
  const { agents: bus, busConnected } = useAgentEvents();
  // Dev / console overrides. Keyed entries win over the bus for that agent.
  const [sim, setSim] = useState<
    Partial<Record<AgentCodename, AgentLiveState>>
  >({});

  // Merged kind per agent — what the lifecycle reconciler reacts to.
  const effectiveKinds = useMemo(() => {
    const out = {} as Record<AgentCodename, EffectiveKind>;
    for (const c of AGENT_CODENAMES) {
      const raw = sim[c] ?? bus[c];
      out[c] = raw.kind;
    }
    return out;
  }, [sim, bus]);

  const effectiveRef = useRef(effectiveKinds);
  effectiveRef.current = effectiveKinds;

  // Registry holds ALL agents for the whole session (they never leave the ring).
  const registry = useRef<Map<AgentCodename, RegistryEntry>>(new Map());
  const timers = useRef<Map<string, number>>(new Map());
  const [tick, force] = useReducer((x: number) => x + 1, 0);

  const setTimerRef = useRef<
    ((key: string, ms: number, fn: () => void) => void) | null
  >(null);
  if (!setTimerRef.current) {
    setTimerRef.current = (key, ms, fn) => {
      const existing = timers.current.get(key);
      if (existing !== undefined) window.clearTimeout(existing);
      timers.current.set(
        key,
        window.setTimeout(() => {
          timers.current.delete(key);
          fn();
        }, ms),
      );
    };
  }

  // Seed every agent once, spawning in from the centre then settling to idle.
  useEffect(() => {
    const now = Date.now();
    for (const c of AGENT_CODENAMES) {
      if (!registry.current.has(c)) {
        registry.current.set(c, { phase: "spawning", enteredAt: now });
        setTimerRef.current?.(`spawn:${c}`, SPAWN_MS, () => {
          const entry = registry.current.get(c);
          // Only settle to idle if the bus hasn't lit it up in the meantime.
          if (entry && entry.phase === "spawning") {
            entry.phase =
              effectiveRef.current[c] === "dispatched"
                ? "working"
                : effectiveRef.current[c] === "error"
                  ? "error"
                  : "idle";
            force();
          }
        });
      }
    }
    force();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // Reconcile energy state whenever the merged kind-signature changes.
  const signature = AGENT_CODENAMES.map((c) => effectiveKinds[c][0]).join("");

  useEffect(() => {
    const eff = effectiveRef.current;
    const reg = registry.current;
    const now = Date.now();
    let changed = false;

    for (const c of AGENT_CODENAMES) {
      const k = eff[c];
      const cur = reg.get(c);
      if (!cur) continue; // not seeded yet; seed effect handles it

      // Don't interrupt the intro spawn animation.
      if (cur.phase === "spawning") continue;

      const next: AgentPhase =
        k === "dispatched" ? "working" : k === "error" ? "error" : "idle";
      if (cur.phase !== next) {
        cur.phase = next;
        cur.enteredAt = now;
        changed = true;
      }
    }

    if (changed) force();
  }, [signature]);

  // Clear any pending timers on unmount.
  useEffect(() => {
    const map = timers.current;
    return () => {
      for (const id of map.values()) window.clearTimeout(id);
      map.clear();
    };
  }, []);

  // Dev console driver. Maps the prompt's launch/shutdown/setState API onto the
  // sim-override channel so the scene works without a live event bus.
  useEffect(() => {
    if (process.env.NODE_ENV === "production") return;
    const dispatched = (task: string): AgentLiveState => ({
      kind: "dispatched",
      correlationId: "dev",
      task,
      since: Date.now(),
    });
    const api = {
      launchAgent: (c: AgentCodename) =>
        setSim((s) => ({ ...s, [c]: dispatched("(dev launch)") })),
      setAgentState: (c: AgentCodename, state: string) =>
        setSim((s) => ({
          ...s,
          [c]:
            state === "error"
              ? {
                  kind: "error",
                  correlationId: "dev",
                  message: "(dev error)",
                  flashedAt: Date.now(),
                }
              : state === "idle" || state === "shutdown"
                ? { kind: "idle" }
                : dispatched(`(dev ${state})`),
        })),
      shutdownAgent: (c: AgentCodename) =>
        setSim((s) => ({ ...s, [c]: { kind: "idle" } })),
      /** Drop all dev overrides and fall back to the live bus. */
      clear: () => setSim({}),
    };
    (window as unknown as { jarvisAgents?: typeof api }).jarvisAgents = api;
    return () => {
      const w = window as unknown as { jarvisAgents?: typeof api };
      if (w.jarvisAgents === api) delete w.jarvisAgents;
    };
  }, []);

  // All twelve agents at their scattered, non-overlapping slots.
  const renderAgents = useMemo(() => {
    return AGENT_CODENAMES.map((c) => {
      const entry = registry.current.get(c);
      return {
        codename: c,
        label: AGENTS[c].label,
        palette: AGENT_PALETTES[c],
        phase: entry?.phase ?? "spawning",
        targetPosition: SCATTER_POSITIONS[c],
        seed: seedOf(c),
      } satisfies RenderAgent;
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [signature, tick]);

  return { renderAgents, busConnected };
}
