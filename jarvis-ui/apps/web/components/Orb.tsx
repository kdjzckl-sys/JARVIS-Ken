"use client";

import { Canvas, useFrame } from "@react-three/fiber";
import { EffectComposer, Bloom } from "@react-three/postprocessing";
import type { BloomEffect } from "postprocessing";
import { useEffect, useMemo, useRef, useState } from "react";
import type { RefObject } from "react";
import * as THREE from "three";
import {
  AGENTS,
  AGENT_CODENAMES,
  type AgentCodename,
  type OrbPalette,
} from "@/config/agents";
import { useAgentEvents } from "@/hooks/useAgentEvents";

/**
 * Public surface — unchanged from the prior CSS implementation so OrbStage
 * doesn't need to know we swapped renderers.
 */
export type OrbState =
  | "idle"
  | "connecting"
  | "listening"
  | "thinking"
  | "talking"
  | "error";

interface Props {
  state?: OrbState;
  amplitude?: number;
  onActivate?: () => void;
  errorMessage?: string | null;
}

/**
 * Per-state behavior knobs. Tune the orb's personality here.
 *   distort  — shape variance from rest (0..1)
 *   speed    — drift churn rate (~rad/s scale)
 *   pulse    — radial breath depth (0..1, fraction of radius)
 *   pulseHz  — breath frequency in Hz (2.4 ≈ 0.42s per cycle, speech cadence)
 * For talking: pulseHz 2.0–2.6 reads as speaking; pulse 0.10–0.14 is the
 * sweet spot (under → barely visible, over → goofy). Pair with
 * STATE_INTENSITY (brightness) and STATE_BLOOM (halo).
 */
const MODES: Record<
  OrbState,
  { distort: number; speed: number; pulse: number; pulseHz: number }
> = {
  idle: { distort: 0.16, speed: 0.3, pulse: 0.03, pulseHz: 0.4 },
  connecting: { distort: 0.2, speed: 0.6, pulse: 0.05, pulseHz: 1.0 },
  listening: { distort: 0.3, speed: 1.2, pulse: 0.1, pulseHz: 2.0 },
  thinking: { distort: 0.42, speed: 1.6, pulse: 0.06, pulseHz: 1.4 },
  talking: { distort: 0.4, speed: 1.1, pulse: 0.13, pulseHz: 2.2 },
  error: { distort: 0.05, speed: 0.1, pulse: 0.01, pulseHz: 0.2 },
};

/**
 * Single JARVIS blue. Every state uses this hue — what differentiates the
 * states is intensity, pulse rate, and motion (see MODES + STATE_INTENSITY),
 * not color. Agent palettes still override on dispatch.
 *   Tune-in-one-place:
 *     #00B8FF — current; bright cyan-blue
 *     #1FB6FF — slightly softer
 *     #00D4FF — closer to MCU HUD blue
 */
const ORB_BLUE = "#00B8FF";

/**
 * Per-state energy multiplier. Brightens or dims the orb without touching
 * hue. Combined with MODES (pulse/speed/distort), this is how the eye reads
 * "what is JARVIS doing right now" — calm idle, hot listening, dim error.
 */
const STATE_INTENSITY: Record<OrbState, number> = {
  idle: 0.85,
  connecting: 0.85,
  listening: 1.0,
  thinking: 1.05,
  talking: 1.25,
  error: 0.55,
};

/**
 * Bloom (halo) intensity multiplier per state. Talking gets the biggest glow
 * so the orb feels like it's pushing air out when JARVIS speaks. The
 * per-frame loop multiplies this by the base intensity AND adds a breath
 * pulse + audio-amp pulse on top, so the halo visibly breathes with both
 * the state's rhythm and the actual TTS volume.
 */
const BLOOM_BASE_INTENSITY = 1.1;
const STATE_BLOOM: Record<OrbState, number> = {
  idle: 1.0,
  connecting: 1.0,
  listening: 1.15,
  thinking: 1.2,
  talking: 1.5,
  error: 0.8,
};

/**
 * Exponential smoothing time constant for state transitions. ~95% of the way
 * to target in 3×TAU (~600ms) — matches the "transition: 600ms" feel of the
 * CSS spec without the harsh keyframe restart on state flips.
 */
const STATE_TRANSITION_TAU = 0.2;

const PARTICLE_COUNT = 9000;
const SPHERE_RADIUS = 0.9; // scene-units radius for the shell (was 30 in spec)
const TET_RADIUS = 0.006;
const PHI = 2.39996322972865332; // golden-angle radians

/**
 * Layered particle budgets. Sums to ~100% — remainder is the outer "sparks"
 * drifting just past the shell. The layers stack into a JARVIS HUD-style
 * hologram: outer atmosphere, shell, tilted orbital rings, radial filaments
 * flowing outward, hot pulsing core.
 *   shell      — Fibonacci-distributed surface
 *   filaments  — 64 fixed rays; particles travel outward then loop
 *   rings      — 9 tilted orbital bands rotating at different rates
 *   core       — hot dense center, throbs faster than the breath
 *   sparks     — the remainder, drift outside the shell
 */
const RATIO_SHELL = 0.35;
const RATIO_FILAMENTS = 0.3;
const RATIO_RINGS = 0.22;
const RATIO_CORE = 0.08;
const N_SHELL = Math.floor(PARTICLE_COUNT * RATIO_SHELL);
const N_FILAMENTS = Math.floor(PARTICLE_COUNT * RATIO_FILAMENTS);
const N_RINGS = Math.floor(PARTICLE_COUNT * RATIO_RINGS);
const N_CORE = Math.floor(PARTICLE_COUNT * RATIO_CORE);
const I_FIL_START = N_SHELL;
const I_RING_START = I_FIL_START + N_FILAMENTS;
const I_CORE_START = I_RING_START + N_RINGS;
const I_SPARK_START = I_CORE_START + N_CORE;
const NUM_RAYS = 64;
const PER_RAY = Math.max(1, Math.floor(N_FILAMENTS / NUM_RAYS));
const NUM_RINGS = 9;
const PER_RING = Math.max(1, Math.floor(N_RINGS / NUM_RINGS));

interface ParticleOrbProps {
  state: OrbState;
  amplitude: number;
  palette: OrbPalette;
  reducedMotion: boolean;
  bloomRef: RefObject<BloomEffect | null>;
}

/**
 * Instanced-mesh particle swarm. Each particle is a tiny tetrahedron placed
 * on a Fibonacci sphere; each frame the JS loop drives its position via:
 *   - curl-style organic drift (sin/cos of base position + time)
 *   - traveling great-circle band (gaussian on a rotating axis)
 *   - mode-driven breath (state's pulseHz × pulse depth)
 *   - audio amplitude swell
 * Color tracks the palette (agent override > state color), brightened on
 * the band crest and with the live audio amp. Bloom downstream of the
 * Canvas adds the glow.
 */
function ParticleOrb({ state, amplitude, palette, reducedMotion, bloomRef }: ParticleOrbProps) {
  const meshRef = useRef<THREE.InstancedMesh>(null);
  const groupRef = useRef<THREE.Group>(null);

  // Target mode/intensity refreshed every render; smoothed values lerp toward
  // them inside useFrame so state flips never snap. Initialized to the
  // current state's values so the very first frame is on-target (no flash).
  const targetMode = useRef(MODES[state]);
  targetMode.current = MODES[state];
  const smoothMode = useRef({ ...MODES[state] });
  const targetIntensity = useRef(STATE_INTENSITY[state]);
  targetIntensity.current = STATE_INTENSITY[state];
  const smoothIntensity = useRef(STATE_INTENSITY[state]);
  const targetBloom = useRef(STATE_BLOOM[state]);
  targetBloom.current = STATE_BLOOM[state];
  const smoothBloom = useRef(STATE_BLOOM[state]);

  const ampRef = useRef(amplitude);
  ampRef.current = amplitude;
  const paletteRef = useRef(palette);
  paletteRef.current = palette;

  // Reusable scratch — never allocated inside the per-particle loop.
  const dummy = useMemo(() => new THREE.Object3D(), []);
  const colorScratch = useMemo(() => new THREE.Color(), []);
  const colorPrimary = useMemo(() => new THREE.Color(), []);
  const hslScratch = useMemo(() => ({ h: 0, s: 0, l: 0 }), []);
  const smoothedAmp = useRef(0);
  // Audio-scaled time accumulator. Grows faster when amplitude is high so the
  // whole animation (drift, band, breath, rotation) speeds up with voice —
  // covers both JARVIS speaking (output volume) and the user speaking (input
  // volume), since OrbStage selects the right source from conv.mode.
  const audioTimeRef = useRef(0);

  const geometry = useMemo(() => new THREE.TetrahedronGeometry(TET_RADIUS), []);
  const material = useMemo(
    () =>
      new THREE.MeshBasicMaterial({
        color: 0xffffff,
        transparent: true,
        depthWrite: false,
      }),
    [],
  );

  // Seed each particle at its rest position (also the path the static
  // reduced-motion render uses).
  useEffect(() => {
    if (!meshRef.current) return;
    for (let i = 0; i < PARTICLE_COUNT; i++) {
      const y = 1 - (i / (PARTICLE_COUNT - 1)) * 2;
      const ring = Math.sqrt(Math.max(0, 1 - y * y));
      const ang = PHI * i;
      dummy.position.set(
        Math.cos(ang) * ring * SPHERE_RADIUS,
        y * SPHERE_RADIUS,
        Math.sin(ang) * ring * SPHERE_RADIUS,
      );
      dummy.updateMatrix();
      meshRef.current.setMatrixAt(i, dummy.matrix);
      colorScratch.set(ORB_BLUE);
      meshRef.current.setColorAt(i, colorScratch);
    }
    meshRef.current.instanceMatrix.needsUpdate = true;
    if (meshRef.current.instanceColor) {
      meshRef.current.instanceColor.needsUpdate = true;
    }
  }, [dummy, colorScratch]);

  useFrame(({ clock }, delta) => {
    if (reducedMotion || !meshRef.current) return;

    // Smooth mode params + intensity toward their targets. Same exp-smoothing
    // shape as the amplitude easing below. With TAU=0.2s, a state flip
    // visibly settles over ~600ms — long enough to read as a transition,
    // short enough not to feel sluggish.
    const kState = 1 - Math.exp(-delta / STATE_TRANSITION_TAU);
    const tm = targetMode.current;
    const sm = smoothMode.current;
    sm.distort += (tm.distort - sm.distort) * kState;
    sm.speed += (tm.speed - sm.speed) * kState;
    sm.pulse += (tm.pulse - sm.pulse) * kState;
    sm.pulseHz += (tm.pulseHz - sm.pulseHz) * kState;
    smoothIntensity.current +=
      (targetIntensity.current - smoothIntensity.current) * kState;
    smoothBloom.current +=
      (targetBloom.current - smoothBloom.current) * kState;
    const cfg = smoothMode.current;
    const intensity = smoothIntensity.current;

    // Amplitude easing — fast attack, slow release. Same shape as the prior
    // shader's smoothing so audio reactivity feels identical.
    const ampTarget = ampRef.current;
    const k =
      smoothedAmp.current < ampTarget
        ? 1 - Math.exp(-delta / 0.08)
        : 1 - Math.exp(-delta / 0.25);
    smoothedAmp.current += (ampTarget - smoothedAmp.current) * k;
    const a = smoothedAmp.current;

    // Audio-scaled time advance — at amp=0 runs at 1x (state-driven baseline);
    // at amp=1 runs at 1.8x. Replaces clock.getElapsedTime() in every motion
    // formula below so voice (his or yours) speeds the whole animation up.
    const speedScale = 1 + a * 0.8;
    audioTimeRef.current += delta * speedScale;
    const t = audioTimeRef.current;

    // Resolve palette hue once per frame. Agent palettes still tint the orb;
    // otherwise we sit at ORB_BLUE's hue (~0.54, cyan-blue). Saturation and
    // lightness come from each particle's distance ramp, not the palette.
    const p = paletteRef.current;
    colorPrimary.set(p.primary || ORB_BLUE);
    colorPrimary.getHSL(hslScratch);
    const baseHue = hslScratch.h;

    // HUD timings — all frequencies driven by smoothed state, so transitions
    // accelerate/decelerate the whole hologram in lockstep.
    const breathSine = Math.sin(t * cfg.pulseHz * 2 * Math.PI);
    const breath = 1 + cfg.pulse * breathSine;
    const corePulse = 1 + 0.35 * Math.sin(t * cfg.pulseHz * 4);
    const raySpin = t * 0.25 * cfg.speed;

    // Animate bloom intensity: per-state base × breath pulse × amp pulse.
    // The halo grows on each breath peak AND on each spike of TTS audio, so
    // when JARVIS speaks the glow visibly pushes outward in sync with the
    // words — the "pushing air out" effect from the spec.
    if (bloomRef.current) {
      const breathPulse = 1 + breathSine * 0.15;
      const ampPulse = 1 + a * 0.3;
      bloomRef.current.intensity =
        BLOOM_BASE_INTENSITY * smoothBloom.current * breathPulse * ampPulse;
    }

    const mesh = meshRef.current;
    const r0 = SPHERE_RADIUS;
    const distScale = 1 / (r0 * 1.3); // for the per-particle proximity ramp

    for (let i = 0; i < PARTICLE_COUNT; i++) {
      let px = 0;
      let py = 0;
      let pz = 0;
      let layer = 0.5;

      if (i < N_SHELL) {
        // Sphere shell — Fibonacci distribution, breathes radially.
        const f = (i + 0.5) / N_SHELL;
        const yy = 1 - 2 * f;
        const rr = Math.sqrt(Math.max(0, 1 - yy * yy));
        const ang = i * PHI + raySpin;
        const r = r0 * breath;
        px = Math.cos(ang) * rr * r;
        py = yy * r;
        pz = Math.sin(ang) * rr * r;
        layer = 0.55;
      } else if (i < I_RING_START) {
        // Radial filaments — 64 fixed rays; particles flow outward and loop.
        // State.speed scales the flow rate so talking pushes filaments faster.
        const j = i - I_FIL_START;
        const rayIdx = ((j / PER_RAY) | 0) % NUM_RAYS;
        const onRay = j - Math.floor(j / PER_RAY) * PER_RAY;
        const ryy = 1 - 2 * ((rayIdx + 0.5) / NUM_RAYS);
        const rrr = Math.sqrt(Math.max(0, 1 - ryy * ryy));
        const rang = rayIdx * PHI;
        const dx = Math.cos(rang) * rrr;
        const dy = ryy;
        const dz = Math.sin(rang) * rrr;
        const baseT = onRay / PER_RAY;
        const flow = ((baseT + t * 0.35 * cfg.speed) % 1 + 1) % 1;
        const dist = flow * r0 * 1.4 * breath;
        px = dx * dist;
        py = dy * dist;
        pz = dz * dist;
        layer = 0.9 - flow * 0.55;
      } else if (i < I_CORE_START) {
        // Tilted orbital rings — 9 bands rotating at varying rates.
        const j = i - I_RING_START;
        const ringIdx = ((j / PER_RING) | 0) % NUM_RINGS;
        const onRing = j - Math.floor(j / PER_RING) * PER_RING;
        const ringR = (0.4 + 0.65 * ((ringIdx + 0.5) / NUM_RINGS)) * r0;
        const tilt = (ringIdx / NUM_RINGS) * Math.PI * 0.9;
        const spin = raySpin * (1 + ringIdx * 0.12) + ringIdx * 0.7;
        const aRing = (onRing / PER_RING) * Math.PI * 2 + spin;
        const rx = Math.cos(aRing) * ringR;
        const rz = Math.sin(aRing) * ringR;
        const ct = Math.cos(tilt);
        const st = Math.sin(tilt);
        px = rx;
        py = -rz * st;
        pz = rz * ct;
        layer = 0.95;
      } else if (i < I_SPARK_START) {
        // Hot dense core — pulses faster than the breath. Tight & bright.
        const j = i - I_CORE_START;
        const f2 = (j + 0.5) / N_CORE;
        const yy2 = 1 - 2 * f2;
        const rr2 = Math.sqrt(Math.max(0, 1 - yy2 * yy2));
        const ang2 = j * PHI + t * 0.6 * cfg.speed;
        const cR = r0 * 0.12 * corePulse;
        px = Math.cos(ang2) * rr2 * cR;
        py = yy2 * cR;
        pz = Math.sin(ang2) * rr2 * cR;
        layer = 1.0;
      } else {
        // Outer sparks — drifting atmosphere just past the shell.
        const j = i - I_SPARK_START;
        const sang = j * PHI + t * 0.08;
        const sf = ((j * 0.7311 + t * 0.04) % 1 + 1) % 1;
        const syy = 1 - 2 * sf;
        const srr = Math.sqrt(Math.max(0, 1 - syy * syy));
        const sR = r0 * (1.15 + 0.25 * Math.sin(j * 0.31 + t * 0.7));
        px = Math.cos(sang) * srr * sR;
        py = syy * sR;
        pz = Math.sin(sang) * srr * sR;
        layer = 0.3;
      }

      dummy.position.set(px, py, pz);
      dummy.updateMatrix();
      mesh.setMatrixAt(i, dummy.matrix);

      // Color: white-hot center, cyan-blue edge. Lightness scales with
      // smoothed state intensity (talking bright, error dim) plus a small
      // audio-amp lift so the hologram visibly brightens with voice.
      const d = Math.sqrt(px * px + py * py + pz * pz) * distScale;
      const proximity = 1 - Math.min(1, d);
      const prox2 = proximity * proximity * layer;
      const sat = 1 - 0.25 * prox2;
      const lit = Math.min(
        0.95,
        (0.4 + 0.55 * prox2) * intensity * (1 + a * 0.2),
      );
      colorScratch.setHSL(baseHue, sat, lit);
      mesh.setColorAt(i, colorScratch);
    }

    mesh.instanceMatrix.needsUpdate = true;
    if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;

    if (groupRef.current) {
      groupRef.current.rotation.y = t * 0.07;
      groupRef.current.rotation.x = Math.sin(t * 0.13) * 0.08;
    }
  });

  return (
    <group ref={groupRef}>
      <instancedMesh
        ref={meshRef}
        args={[geometry, material, PARTICLE_COUNT]}
        frustumCulled={false}
      />
    </group>
  );
}

/**
 * Pick the agent whose palette should drive the central orb. Most-recently-
 * dispatched wins; ties resolved by AGENT_CODENAMES order. Returns null when
 * all agents are idle.
 */
function pickDispatchedAgent(
  agents: ReturnType<typeof useAgentEvents>["agents"],
): AgentCodename | null {
  let winner: AgentCodename | null = null;
  let winnerSince = -1;
  for (const code of AGENT_CODENAMES) {
    const s = agents[code];
    if (s.kind === "dispatched" && s.since > winnerSince) {
      winner = code;
      winnerSince = s.since;
    }
  }
  return winner;
}

export function Orb({
  state = "idle",
  amplitude = 0,
  onActivate,
  errorMessage = null,
}: Props) {
  const amp = Math.max(0, Math.min(1, amplitude));
  const interactive = !!onActivate;

  // Shared ref so ParticleOrb's per-frame loop can mutate the bloom pass's
  // intensity directly — keeps the halo in sync with the particle breath
  // and TTS amplitude without any React re-renders.
  const bloomRef = useRef<BloomEffect | null>(null);

  const { agents } = useAgentEvents();
  const dispatched = pickDispatchedAgent(agents);
  // Agent palette wins; otherwise the sphere takes on the current state's
  // color so listening / thinking / talking are visually distinct.
  const palette: OrbPalette = dispatched
    ? AGENTS[dispatched].orbPalette
    : { primary: ORB_BLUE };

  const [reducedMotion, setReducedMotion] = useState(false);
  useEffect(() => {
    const m = window.matchMedia("(prefers-reduced-motion: reduce)");
    setReducedMotion(m.matches);
    const onChange = (e: MediaQueryListEvent) => setReducedMotion(e.matches);
    m.addEventListener("change", onChange);
    return () => m.removeEventListener("change", onChange);
  }, []);

  // Ring follows the sphere — breathing scale, slow rotation, and per-state
  // opacity. All three smoothed toward their targets with the same TAU as
  // the particle shader, so state flips animate instead of snapping. Phase
  // and rotation are accumulators so a pulseHz change mid-cycle doesn't jerk
  // the sine wave.
  const ringRef = useRef<HTMLDivElement>(null);
  const stateRef = useRef(state);
  stateRef.current = state;
  const ampRef = useRef(amp);
  ampRef.current = amp;
  useEffect(() => {
    if (reducedMotion) {
      if (ringRef.current) {
        ringRef.current.style.transform = "";
        ringRef.current.style.opacity = "0.8";
      }
      return;
    }
    let raf = 0;
    let phase = 0;
    let rotation = 0;
    const smooth = { ...MODES[stateRef.current] };
    let smoothI = STATE_INTENSITY[stateRef.current];
    let lastT = performance.now() / 1000;
    const tick = () => {
      const now = performance.now() / 1000;
      const dt = Math.min(now - lastT, 0.1);
      lastT = now;
      const target = MODES[stateRef.current];
      const targetI = STATE_INTENSITY[stateRef.current];
      const k = 1 - Math.exp(-dt / STATE_TRANSITION_TAU);
      smooth.distort += (target.distort - smooth.distort) * k;
      smooth.speed += (target.speed - smooth.speed) * k;
      smooth.pulse += (target.pulse - smooth.pulse) * k;
      smooth.pulseHz += (target.pulseHz - smooth.pulseHz) * k;
      smoothI += (targetI - smoothI) * k;
      const a = ampRef.current;
      // Same audio-scale shape as ParticleOrb — amp=0 → 1x, amp=1 → 1.8x.
      // Drives both the breath frequency and the rotation rate so the ring
      // visibly accelerates when JARVIS or the user speaks.
      const speedScale = 1 + a * 0.8;
      phase += dt * smooth.pulseHz * 2 * Math.PI * speedScale;
      rotation += dt * smooth.speed * 6 * speedScale;
      const breath = Math.sin(phase) * smooth.pulse * 1.8 + a * 0.18;
      const scale = 1 + breath;
      if (ringRef.current) {
        ringRef.current.style.transform = `rotate(${rotation}deg) scale(${scale})`;
        // Ring opacity tracks state intensity — never invisible, but the
        // delta is enough to read at a glance.
        ringRef.current.style.opacity = (0.45 + smoothI * 0.4).toFixed(3);
      }
      raf = window.requestAnimationFrame(tick);
    };
    raf = window.requestAnimationFrame(tick);
    return () => window.cancelAnimationFrame(raf);
  }, [reducedMotion]);

  const ariaLabel =
    state === "idle"
      ? "Start conversation with JARVIS"
      : state === "connecting"
        ? "Connecting"
        : state === "talking"
          ? "JARVIS is speaking"
          : state === "listening"
            ? "Listening"
            : state === "thinking"
              ? "Thinking"
              : "Conversation error";

  // Wrapper scales +18% when an agent is dispatched — the "zoom in to the
  // agent's orb" beat from Kenneth's spec.
  const wrapperScale = dispatched ? 1.18 : 1;

  return (
    <div className="relative grid place-items-center">
      <div
        aria-hidden
        className="absolute pointer-events-none"
        style={{
          transform: `scale(${wrapperScale})`,
          transition: "transform 600ms cubic-bezier(0.4, 0, 0.2, 1)",
        }}
      >
        <div
          ref={ringRef}
          className="rounded-full"
          style={{
            height: "40vmin",
            width: "40vmin",
            border: `1px dotted ${ORB_BLUE}`,
            opacity: 0.8,
          }}
        />
      </div>
      <button
        type="button"
        onClick={onActivate}
        disabled={!interactive}
        aria-label={ariaLabel}
        data-orb-state={state}
        data-orb-agent={dispatched ?? "idle"}
        className="group relative grid place-items-center rounded-full focus:outline-none focus-visible:ring-2 focus-visible:ring-accent"
        style={{
          height: "32vmin",
          width: "32vmin",
          ["--amp" as unknown as string]: amp.toFixed(3),
          cursor: interactive ? "pointer" : "default",
          transform: `scale(${wrapperScale})`,
          transition: "transform 600ms cubic-bezier(0.4, 0, 0.2, 1)",
        }}
      >
        <Canvas
          camera={{ position: [0, 0, 3], fov: 45 }}
          dpr={[1, 2]}
          gl={{ antialias: true, alpha: true, premultipliedAlpha: false }}
          onCreated={({ gl }) => {
            gl.setClearColor(0x000000, 0);
          }}
          style={{ background: "transparent", width: "100%", height: "100%" }}
        >
          <ParticleOrb
            state={state}
            amplitude={amp}
            palette={palette}
            reducedMotion={reducedMotion}
            bloomRef={bloomRef}
          />
          <EffectComposer>
            <Bloom
              ref={bloomRef}
              intensity={BLOOM_BASE_INTENSITY}
              luminanceThreshold={0}
              luminanceSmoothing={0.4}
              mipmapBlur
            />
          </EffectComposer>
        </Canvas>
      </button>
      {errorMessage ? (
        <div
          role="status"
          aria-live="polite"
          className="absolute pointer-events-none text-[11px] uppercase tracking-[0.32em]"
          style={{
            top: "calc(50% + 22vmin)",
            left: "50%",
            transform: "translateX(-50%)",
            color: "#ff8888",
            textShadow: "0 0 8px rgba(255, 80, 80, 0.4)",
            whiteSpace: "nowrap",
          }}
        >
          {errorMessage}
        </div>
      ) : null}
    </div>
  );
}

/**
 * Dev-only state cycler. Unchanged from the prior implementation —
 * OrbStage's flag mounts it under NODE_ENV !== 'production'.
 */
export function OrbStateCycler({
  state,
  setState,
}: {
  state: OrbState;
  setState: (s: OrbState) => void;
}) {
  const [mounted, setMounted] = useState(false);
  useEffect(() => setMounted(true), []);
  if (!mounted) return null;

  const states: OrbState[] = [
    "idle",
    "connecting",
    "listening",
    "thinking",
    "talking",
    "error",
  ];

  return (
    <div className="fixed bottom-3 left-3 z-50 flex gap-1 rounded border border-accent-edge bg-bg-raised/80 px-2 py-1 text-[10px] uppercase tracking-wide2 backdrop-blur">
      <span className="text-text-faint">orb:</span>
      {states.map((s) => (
        <button
          key={s}
          type="button"
          onClick={() => setState(s)}
          className={
            s === state
              ? "text-accent"
              : "text-text-dim hover:text-accent transition-colors"
          }
        >
          {s}
        </button>
      ))}
    </div>
  );
}
