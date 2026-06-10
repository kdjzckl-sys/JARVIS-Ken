"use client";

import { useEffect, useMemo, useReducer, useRef, useState } from "react";
import {
  AGENTS,
  AGENT_CODENAMES,
  type AgentCodename,
} from "@/config/agents";
import { AGENT_PALETTES, type AgentPalette } from "@/lib/agentPalette";
import {
  useAgentEvents,
  type AgentLiveState,
  type HandoffPing,
} from "@/hooks/useAgentEvents";

/**
 * Bridges the existing event-bus hook (`useAgentEvents`, ws://localhost:8300)
 * into the data shape the 3D scene needs — WITHOUT touching useAgentEvents or
 * introducing a Zustand store.
 *
 * Every agent is ALWAYS rendered, evenly spaced on a single ring in
 * AGENT_CODENAMES order (so each business clusters on its own arc), giving an
 * organized, stable neural-network ring rather than a random scatter. The bus
 * only drives each orb's *energy*, not its presence:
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
export const SCENE_RADIUS = 92;

/**
 * Horizontal stretch on the ring. The viewport is landscape, so the ring has
 * far more room left/right than top/bottom — stretching X fills that unused
 * width AND pushes the side orbs clear of JARVIS's central footprint. The
 * top/bottom of the ring is the binding constraint (least screen room), so the
 * extra spread goes sideways. 1.0 = circular.
 */
const HORIZONTAL_STRETCH = 1.55;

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
  /** Target slot on the ring (orb lerps toward this). */
  targetPosition: [number, number, number];
  /** Stable 0..1 seed for per-orb drift phase offset. */
  seed: number;
}

type EffectiveKind = "idle" | "dispatched" | "error";

interface RegistryEntry {
  phase: AgentPhase;
  enteredAt: number;
}

/**
 * Even-ring positions for all agents, generated once. Each agent gets an equal
 * angular slice (360°/n) in AGENT_CODENAMES order — so the agents land in a
 * clean, predictable ring and each business clusters on its own arc, instead of
 * a random scatter. A half-step start offset keeps orbs off the exact
 * top/bottom (where label headroom is tightest). The whole ring is flat (z=0)
 * so screen spacing matches world spacing and nothing hides behind anything.
 *
 * The ring radius (SCENE_RADIUS) sits a full radius out from JARVIS, opening a
 * clean gap around the central orb. X is stretched into the landscape frame;
 * Y is held to a frame-safe cap (~0.98×) so the top/bottom orbs never clip.
 */
function buildRing(): Record<AgentCodename, [number, number, number]> {
  const out = {} as Record<AgentCodename, [number, number, number]>;
  const n = AGENT_CODENAMES.length;
  const start = -Math.PI / 2 + Math.PI / n; // top-ish, offset by half a slice
  const maxAbsY = SCENE_RADIUS * 0.98;
  for (let i = 0; i < n; i++) {
    const ang = start + (i / n) * Math.PI * 2;
    const x = Math.cos(ang) * SCENE_RADIUS * HORIZONTAL_STRETCH;
    const ry = Math.sin(ang) * SCENE_RADIUS;
    const y = Math.sign(ry) * Math.min(Math.abs(ry), maxAbsY);
    out[AGENT_CODENAMES[i]] = [x, y, 0];
  }
  return out;
}

const RING_POSITIONS = buildRing();

function seedOf(code: string): number {
  let h = 0;
  for (let i = 0; i < code.length; i++) h = (h * 31 + code.charCodeAt(i)) >>> 0;
  return (h % 997) / 997;
}

export function useAgentScene(): {
  renderAgents: RenderAgent[];
  busConnected: boolean;
  lastHandoff: HandoffPing | null;
} {
  const { agents: bus, busConnected, lastHandoff } = useAgentEvents();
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
        targetPosition: RING_POSITIONS[c],
        seed: seedOf(c),
      } satisfies RenderAgent;
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [signature, tick]);

  return { renderAgents, busConnected, lastHandoff };
}
