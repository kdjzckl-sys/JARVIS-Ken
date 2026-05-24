"use client";

import { Canvas, useFrame } from "@react-three/fiber";
import { EffectComposer, Bloom } from "@react-three/postprocessing";
import { useEffect, useMemo, useRef, useState } from "react";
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
 * Mode table — distort + speed + pulse rate are JARVIS-mode driven (idle vs
 * listening vs talking). Color is overridden when an agent is dispatched.
 * Light-blue family by default; violet drift on thinking; desaturated red
 * on error.
 */
const MODES: Record<
  OrbState,
  { distort: number; speed: number; pulse: number; pulseHz: number }
> = {
  idle: { distort: 0.16, speed: 0.3, pulse: 0.03, pulseHz: 0.4 },
  connecting: { distort: 0.2, speed: 0.6, pulse: 0.05, pulseHz: 1.0 },
  listening: { distort: 0.3, speed: 1.2, pulse: 0.1, pulseHz: 2.0 },
  thinking: { distort: 0.42, speed: 1.6, pulse: 0.06, pulseHz: 1.4 },
  talking: { distort: 0.38, speed: 1.0, pulse: 0.12, pulseHz: 2.4 },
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
  talking: 1.15,
  error: 0.55,
};

/**
 * Exponential smoothing time constant for state transitions. ~95% of the way
 * to target in 3×TAU (~600ms) — matches the "transition: 600ms" feel of the
 * CSS spec without the harsh keyframe restart on state flips.
 */
const STATE_TRANSITION_TAU = 0.2;

const PARTICLE_COUNT = 6000;
const SPHERE_RADIUS = 0.9;
const TET_RADIUS = 0.006;
const PHI = 2.39996322972865332; // golden-angle radians

interface ParticleOrbProps {
  state: OrbState;
  amplitude: number;
  palette: OrbPalette;
  reducedMotion: boolean;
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
function ParticleOrb({ state, amplitude, palette, reducedMotion }: ParticleOrbProps) {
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

  const ampRef = useRef(amplitude);
  ampRef.current = amplitude;
  const paletteRef = useRef(palette);
  paletteRef.current = palette;

  // Reusable scratch — never allocated inside the per-particle loop.
  const dummy = useMemo(() => new THREE.Object3D(), []);
  const colorScratch = useMemo(() => new THREE.Color(), []);
  const colorPrimary = useMemo(() => new THREE.Color(), []);
  const colorSecondary = useMemo(() => new THREE.Color(), []);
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

    // Resolve palette once per frame.
    const p = paletteRef.current;
    colorPrimary.set(p.primary || "#7ec4ff");
    colorSecondary.set(p.secondary || p.primary || "#7ec4ff");
    const twoTone = !!p.secondary;

    // Rotating band axis (shared across all particles).
    const axRawX = Math.sin(t * 0.55);
    const axRawY = Math.cos(t * 0.42);
    const axRawZ = Math.sin(t * 0.31 + 1.2);
    const axLen = Math.sqrt(axRawX * axRawX + axRawY * axRawY + axRawZ * axRawZ) + 1e-5;
    const axNX = axRawX / axLen;
    const axNY = axRawY / axLen;
    const axNZ = axRawZ / axLen;
    const bandPhase = Math.cos(t * cfg.pulseHz);
    const breathBase = cfg.pulse * Math.sin(t * cfg.pulseHz * 2 * Math.PI);
    const ampSwell = a * 0.18;

    const mesh = meshRef.current;
    for (let i = 0; i < PARTICLE_COUNT; i++) {
      // Fibonacci-sphere unit position.
      const y = 1 - (i / (PARTICLE_COUNT - 1)) * 2;
      const ring = Math.sqrt(Math.max(0, 1 - y * y));
      const ang = PHI * i;
      const bx = Math.cos(ang) * ring;
      const by = y;
      const bz = Math.sin(ang) * ring;

      // Curl-style organic drift; state.speed drives how fast it churns.
      const drift =
        Math.sin(bx * 3.1 + t * cfg.speed * 0.9) *
        Math.cos(by * 2.7 - t * cfg.speed * 0.7) *
        Math.sin(bz * 3.3 + t * cfg.speed * 1.1);

      // Distance from the traveling band crest along the rotating axis.
      const axDot = bx * axNX + by * axNY + bz * axNZ;
      const bandArg = (axDot - bandPhase) * 5;
      const band = Math.exp(-bandArg * bandArg);

      const swell =
        1 + breathBase + cfg.distort * drift * 0.22 + band * 0.18 + ampSwell;
      const finalR = SPHERE_RADIUS * swell;

      dummy.position.set(bx * finalR, by * finalR, bz * finalR);
      dummy.updateMatrix();
      mesh.setMatrixAt(i, dummy.matrix);

      // Color: palette base; alternate to secondary when two-tone agent;
      // brighten on band crest + audio amp. Multiplying past 1.0 is fine —
      // the bloom pass will glow on the overshoot.
      if (twoTone && i % 2) {
        colorScratch.copy(colorSecondary);
      } else {
        colorScratch.copy(colorPrimary);
      }
      // State intensity multiplies through here — same blue everywhere,
      // brighter on listening/thinking/talking, dimmer on idle/error.
      const lift = (0.7 + band * 0.9 + a * 0.4) * intensity;
      colorScratch.multiplyScalar(lift);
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
          />
          <EffectComposer>
            <Bloom
              intensity={1.1}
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
