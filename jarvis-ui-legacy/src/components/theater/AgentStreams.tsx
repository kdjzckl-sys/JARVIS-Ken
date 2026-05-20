"use client";

import { useEffect, useRef } from "react";
import {
  AGENTS,
  agentOffsetVmin,
  type AgentCodename,
} from "@/config/agents";
import type { AgentState } from "./AgentStatusRing";

/**
 * Inter-agent particle streams. Single 2D canvas overlaying the viewport.
 *
 * Two flow directions per agent:
 *   - `out`: center → agent. Spawned continuously while the agent is
 *     state==='thinking'. Reads as JARVIS feeding work to the agent.
 *   - `in` : agent → center. Spawned once as an ~800 ms burst when the
 *     agent transitions out of `thinking` (to idle or error). Reads as the
 *     agent returning output to the center.
 *
 * Why a single canvas: one animation loop, one composite pass. Each agent
 * orb already has its own React-managed glow; layering five extra canvases
 * for the streams would drop frames. The streams are presentational only —
 * no pointer events, no a11y semantics.
 */

type FlowDir = "out" | "in";

interface Particle {
  agent: AgentCodename;
  dir: FlowDir;
  t: number;          // progress 0..1 along the path
  speed: number;      // 1/sec
  jitterPhase: number;
  jitterAmp: number;
  color: string;
  size: number;
}

// Radial distance (vmin) of the agent orb centers from the viewport center.
// Mirrors AgentStatusRing's default — keep these in sync or the streams
// won't land on the orbs.
const AGENT_RADIUS_VMIN = 32;

// Cap so a runaway state machine can't blow up the particle pool. Sized
// generously — five agents thinking simultaneously at 60 fps stays well
// under this.
const MAX_PARTICLES = 1200;

// How many out-bound particles to spawn per second per `thinking` agent.
// Tuned by eye — high enough to read as a flow, not a trickle; low enough
// that two agents at once doesn't become a haze.
const OUTBOUND_SPAWN_HZ = 35;

// One-shot burst when an agent finishes. Total spawned across the burst
// window so the "returning" visual has weight without being a fountain.
const INBOUND_BURST_COUNT = 28;
const INBOUND_BURST_MS = 800;

interface AgentStateInput {
  codename: AgentCodename;
  state: AgentState;
}

interface Props {
  agents: AgentStateInput[];
}

interface CompletionBurst {
  agent: AgentCodename;
  startedAt: number;     // performance.now()
  remaining: number;     // particles left to spawn from this burst
}

export function AgentStreams({ agents }: Props) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  // Latest snapshot kept on a ref so the rAF loop sees fresh state without
  // restarting on every render.
  const statesRef = useRef<Record<AgentCodename, AgentState>>(emptyStates());
  const prevStatesRef = useRef<Record<AgentCodename, AgentState>>(emptyStates());
  const burstsRef = useRef<CompletionBurst[]>([]);
  const particlesRef = useRef<Particle[]>([]);

  // Push the latest agent state set into the ref, AND detect any
  // thinking → !thinking transitions to schedule a return burst.
  useEffect(() => {
    const next = emptyStates();
    for (const a of agents) next[a.codename] = a.state;
    const prev = statesRef.current;
    for (const code of Object.keys(next) as AgentCodename[]) {
      if (prev[code] === "thinking" && next[code] !== "thinking") {
        burstsRef.current.push({
          agent: code,
          startedAt: performance.now(),
          remaining: INBOUND_BURST_COUNT,
        });
      }
    }
    prevStatesRef.current = prev;
    statesRef.current = next;
  }, [agents]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d", { alpha: true });
    if (!ctx) return;

    let raf = 0;
    let last = performance.now();
    let running = true;

    const dpr = Math.max(1, Math.min(window.devicePixelRatio || 1, 2));

    const sizeCanvas = () => {
      const w = window.innerWidth;
      const h = window.innerHeight;
      canvas.width = Math.floor(w * dpr);
      canvas.height = Math.floor(h * dpr);
      canvas.style.width = w + "px";
      canvas.style.height = h + "px";
      // setTransform is idempotent — safe to call on every resize.
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    sizeCanvas();
    window.addEventListener("resize", sizeCanvas);

    const onVisibility = () => {
      if (document.hidden) {
        running = false;
      } else if (!running) {
        running = true;
        last = performance.now();
        raf = requestAnimationFrame(tick);
      }
    };
    document.addEventListener("visibilitychange", onVisibility);

    // Spawn-rate accumulator per agent — fractional particles carry over
    // between frames so a 35 Hz target at 60 fps isn't rounded to zero.
    const spawnAcc: Record<AgentCodename, number> = emptySpawnAcc();

    const tick = (now: number) => {
      if (!running) return;
      const dt = Math.min(0.05, (now - last) / 1000); // clamp to dodge tab-blur jumps
      last = now;
      step(dt, now);
      draw(ctx);
      raf = requestAnimationFrame(tick);
    };

    const step = (dt: number, now: number) => {
      const states = statesRef.current;
      const w = canvas.clientWidth;
      const h = canvas.clientHeight;
      const cx = w / 2;
      const cy = h / 2;
      const vmin = Math.min(w, h) / 100;

      // Continuous outbound spawn for every thinking agent.
      for (const code of Object.keys(states) as AgentCodename[]) {
        if (states[code] !== "thinking") {
          spawnAcc[code] = 0;
          continue;
        }
        spawnAcc[code] += dt * OUTBOUND_SPAWN_HZ;
        while (spawnAcc[code] >= 1) {
          spawnAcc[code] -= 1;
          if (particlesRef.current.length < MAX_PARTICLES) {
            particlesRef.current.push(makeParticle(code, "out"));
          }
        }
      }

      // Completion bursts — spawn over the burst window, then drop.
      const bursts = burstsRef.current;
      for (let i = bursts.length - 1; i >= 0; i--) {
        const b = bursts[i];
        const elapsed = now - b.startedAt;
        if (elapsed > INBOUND_BURST_MS || b.remaining <= 0) {
          bursts.splice(i, 1);
          continue;
        }
        const wantSpawnedByNow = Math.floor(
          INBOUND_BURST_COUNT * (elapsed / INBOUND_BURST_MS),
        );
        const alreadySpawned = INBOUND_BURST_COUNT - b.remaining;
        const toSpawn = Math.max(0, wantSpawnedByNow - alreadySpawned);
        for (let k = 0; k < toSpawn; k++) {
          if (particlesRef.current.length >= MAX_PARTICLES) break;
          particlesRef.current.push(makeParticle(b.agent, "in"));
          b.remaining -= 1;
        }
      }

      // Advance + cull.
      const ps = particlesRef.current;
      let write = 0;
      for (let i = 0; i < ps.length; i++) {
        const p = ps[i];
        p.t += p.speed * dt;
        if (p.t < 1.0) {
          ps[write++] = p;
        }
      }
      ps.length = write;

      // Pre-compute draw positions in a moment in draw(); pass coords via closure.
      drawState.cx = cx;
      drawState.cy = cy;
      drawState.vmin = vmin;
    };

    const drawState = { cx: 0, cy: 0, vmin: 1 };

    const draw = (ctx2: CanvasRenderingContext2D) => {
      const w = canvas.clientWidth;
      const h = canvas.clientHeight;
      // Light alpha-clear so previous frames fade rather than hard-blank.
      // Pure clearRect looks cleaner but loses the velocity-trail feel.
      ctx2.clearRect(0, 0, w, h);

      ctx2.globalCompositeOperation = "lighter";

      const { cx, cy, vmin } = drawState;
      const ps = particlesRef.current;
      for (let i = 0; i < ps.length; i++) {
        const p = ps[i];
        const tgt = AGENTS[p.agent];
        const radiusPx = AGENT_RADIUS_VMIN * vmin;
        const ax = cx + Math.cos((tgt.positionDeg * Math.PI) / 180) * radiusPx;
        const ay = cy + Math.sin((tgt.positionDeg * Math.PI) / 180) * radiusPx;

        // Parameter t goes 0→1. Out flows center→agent; in flows agent→center.
        const t = p.dir === "out" ? p.t : 1 - p.t;
        // Slight ease-out — particles look like they "arrive" rather than
        // crash into the destination at constant speed.
        const eased = 1 - Math.pow(1 - t, 1.6);

        // Lateral jitter that fades to zero at both endpoints, peaks midway.
        // Without this the streams read as straight rays — boring, mechanical.
        const lateral = Math.sin(eased * Math.PI) * p.jitterAmp;
        const phase = p.jitterPhase + p.t * 7;

        // Path direction from center to agent — used to compute a perpendicular
        // for the lateral offset.
        const dx = ax - cx;
        const dy = ay - cy;
        const len = Math.hypot(dx, dy) || 1;
        const nx = -dy / len;
        const ny = dx / len;

        const baseX = cx + dx * eased;
        const baseY = cy + dy * eased;
        const x = baseX + nx * lateral * Math.cos(phase);
        const y = baseY + ny * lateral * Math.cos(phase);

        // Alpha envelope: ramp up over first 15%, hold, ramp down over last 25%.
        let alpha: number;
        if (p.t < 0.15) alpha = p.t / 0.15;
        else if (p.t > 0.75) alpha = (1 - p.t) / 0.25;
        else alpha = 1;
        alpha = Math.max(0, Math.min(1, alpha)) * 0.7;

        ctx2.fillStyle = withAlpha(p.color, alpha);
        ctx2.beginPath();
        ctx2.arc(x, y, p.size, 0, Math.PI * 2);
        ctx2.fill();
      }
      ctx2.globalCompositeOperation = "source-over";
    };

    raf = requestAnimationFrame(tick);
    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener("resize", sizeCanvas);
      document.removeEventListener("visibilitychange", onVisibility);
      particlesRef.current = [];
    };
  }, []);

  return (
    <canvas
      ref={canvasRef}
      aria-hidden
      className="pointer-events-none fixed inset-0 z-0"
    />
  );
}

function emptyStates(): Record<AgentCodename, AgentState> {
  return {
    mercedes: "idle",
    aston: "idle",
    bugatti: "idle",
    ferrari: "idle",
    bmw: "idle",
  };
}

function emptySpawnAcc(): Record<AgentCodename, number> {
  return { mercedes: 0, aston: 0, bugatti: 0, ferrari: 0, bmw: 0 };
}

function makeParticle(agent: AgentCodename, dir: FlowDir): Particle {
  const def = AGENTS[agent];
  // Glow color reads better on the dark HUD than the body color for the
  // dark-bodied agents — match what AgentStatusRing uses for the ring.
  const color = def.glow ?? def.color;
  // Slightly faster out than in so the "feeding" stream looks energetic
  // and the "returning" burst lands with weight.
  const speed = dir === "out"
    ? 0.9 + Math.random() * 0.45         // 0.9–1.35 paths/sec ≈ 750–1100 ms transit
    : 1.2 + Math.random() * 0.5;
  return {
    agent,
    dir,
    t: 0,
    speed,
    jitterPhase: Math.random() * Math.PI * 2,
    jitterAmp: 4 + Math.random() * 6,    // px
    color,
    size: 1.2 + Math.random() * 1.4,
  };
}

/** Apply an alpha to a hex color (#rrggbb or 3-digit) and return rgba(). */
function withAlpha(hex: string, alpha: number): string {
  let r = 255, g = 255, b = 255;
  if (hex.length === 7 && hex[0] === "#") {
    r = parseInt(hex.slice(1, 3), 16);
    g = parseInt(hex.slice(3, 5), 16);
    b = parseInt(hex.slice(5, 7), 16);
  } else if (hex.length === 4 && hex[0] === "#") {
    r = parseInt(hex[1] + hex[1], 16);
    g = parseInt(hex[2] + hex[2], 16);
    b = parseInt(hex[3] + hex[3], 16);
  }
  return `rgba(${r}, ${g}, ${b}, ${alpha})`;
}
