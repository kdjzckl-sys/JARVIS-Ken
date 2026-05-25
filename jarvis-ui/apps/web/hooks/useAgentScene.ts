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
 * introducing a Zustand store. The bus only emits three kinds
 * (idle / dispatched / error); this hook layers the richer *visual* lifecycle
 * the orbs animate against on top:
 *
 *   bus idle → dispatched       ⇒  spawning  (800ms) → working
 *   bus dispatched (steady)     ⇒  working
 *   bus → error                 ⇒  error
 *   bus dispatched/error → idle ⇒  shutting_down (500ms) → removed
 *
 * Only agents with a live render entry are returned, so AgentNetwork renders
 * exactly the orbs that should be on screen. Positions are assigned by
 * Fibonacci sphere distribution over the *currently rendered* set, so adding
 * or removing an agent re-spaces the rest evenly (the orbs lerp to the new
 * targets in AgentOrb).
 *
 * Dev injector: in non-production, `window.jarvisAgents` exposes
 * launchAgent / setAgentState / shutdownAgent so the scene can be driven from
 * the browser console without a live bus (the prompt's verification steps).
 */

/** Radius of the sphere the agent-orbs distribute on (scene units). */
export const SCENE_RADIUS = 50;

const GOLDEN_ANGLE = Math.PI * (3 - Math.sqrt(5));

export type AgentPhase =
  | "spawning"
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

/**
 * Fibonacci sphere point. Uses the (i+0.5)/n offset variant so points avoid
 * the exact poles and a single agent lands on the equator (clean line to the
 * central orb) rather than straight at the camera.
 */
function fibonacciPoint(
  index: number,
  count: number,
  radius: number,
): [number, number, number] {
  const n = Math.max(1, count);
  const y = 1 - 2 * ((index + 0.5) / n);
  const ring = Math.sqrt(Math.max(0, 1 - y * y));
  const theta = GOLDEN_ANGLE * index;
  return [
    Math.cos(theta) * ring * radius,
    y * radius,
    Math.sin(theta) * ring * radius,
  ];
}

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

  // Latest kinds, readable inside timer callbacks without stale closure.
  const effectiveRef = useRef(effectiveKinds);
  effectiveRef.current = effectiveKinds;

  const registry = useRef<Map<AgentCodename, RegistryEntry>>(new Map());
  const timers = useRef<Map<string, number>>(new Map());
  // `tick` bumps on every registry mutation so the render list below recomputes
  // even when the bus signature is unchanged (e.g. spawning → working advance).
  const [tick, force] = useReducer((x: number) => x + 1, 0);

  // Reconcile whenever the merged kind-signature changes.
  const signature = AGENT_CODENAMES.map((c) => effectiveKinds[c][0]).join("");

  useEffect(() => {
    const setTimer = (key: string, ms: number, fn: () => void) => {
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

    const eff = effectiveRef.current;
    const reg = registry.current;
    const now = Date.now();
    let changed = false;

    for (const c of AGENT_CODENAMES) {
      const k = eff[c];
      const cur = reg.get(c);

      if (k === "dispatched") {
        if (!cur) {
          reg.set(c, { phase: "spawning", enteredAt: now });
          changed = true;
        } else if (cur.phase === "error" || cur.phase === "shutting_down") {
          // Re-launch a fading / errored orb: spawn it again.
          cur.phase = "spawning";
          cur.enteredAt = now;
          changed = true;
        }
        // spawning → working is handled by the timer below; working stays.
        if (reg.get(c)?.phase === "spawning") {
          setTimer(`spawn:${c}`, 800, () => {
            const entry = registry.current.get(c);
            if (
              entry &&
              entry.phase === "spawning" &&
              effectiveRef.current[c] === "dispatched"
            ) {
              entry.phase = "working";
              force();
            }
          });
        }
      } else if (k === "error") {
        if (!cur || cur.phase !== "error") {
          reg.set(c, { phase: "error", enteredAt: now });
          changed = true;
        }
      } else {
        // idle / complete
        if (cur && cur.phase !== "shutting_down") {
          cur.phase = "shutting_down";
          cur.enteredAt = now;
          changed = true;
          setTimer(`kill:${c}`, 500, () => {
            const entry = registry.current.get(c);
            if (
              entry &&
              entry.phase === "shutting_down" &&
              effectiveRef.current[c] === "idle"
            ) {
              registry.current.delete(c);
              force();
            }
          });
        }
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

  // Build the render list from the live registry, ordered by AGENT_CODENAMES
  // for stable Fibonacci index assignment.
  const renderAgents = useMemo(() => {
    const present = AGENT_CODENAMES.filter((c) => registry.current.has(c));
    const count = present.length;
    return present.map((c, idx) => {
      const entry = registry.current.get(c)!;
      return {
        codename: c,
        label: AGENTS[c].label,
        palette: AGENT_PALETTES[c],
        phase: entry.phase,
        targetPosition: fibonacciPoint(idx, count, SCENE_RADIUS),
        seed: seedOf(c),
      } satisfies RenderAgent;
    });
    // `tick` advances on every registry mutation; `signature` covers bus/sim
    // changes before the reconciler runs. Both must re-derive the list.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [signature, tick]);

  return { renderAgents, busConnected };
}
