"use client";

import { Canvas, useFrame } from "@react-three/fiber";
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
 * Distinct color override per state. The sphere reads this when no agent is
 * dispatched; an agent palette wins when present. Hues chosen for visible
 * separation between states — listening (teal) ≠ thinking (violet) ≠
 * talking (mint).
 */
const STATE_COLOR: Record<OrbState, string> = {
  idle: "#7ec4ff",       // light blue — at rest
  connecting: "#9ad3ff", // slightly warmer blue — handshake
  listening: "#5eead4",  // teal — receptive (matches app accent)
  thinking: "#a78bfa",   // violet — processing
  talking: "#86efac",    // mint — speaking back
  error: "#ff7070",      // red — failure
};

const PARTICLE_COUNT = 7000;
const SPHERE_RADIUS = 1.0;
const MAX_PULSES = 3;

function generateSpherePositions(count: number, radius: number): Float32Array {
  const positions = new Float32Array(count * 3);
  const phi = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < count; i++) {
    const y = 1 - (i / (count - 1)) * 2;
    const r = Math.sqrt(Math.max(0, 1 - y * y));
    const theta = phi * i;
    positions[i * 3] = Math.cos(theta) * r * radius;
    positions[i * 3 + 1] = y * radius;
    positions[i * 3 + 2] = Math.sin(theta) * r * radius;
  }
  return positions;
}

/** Per-vertex tone attribute — 0 or 1, alternating. Two-tone agents key off this. */
function generateToneAttribute(count: number): Float32Array {
  const tones = new Float32Array(count);
  for (let i = 0; i < count; i++) tones[i] = i % 2;
  return tones;
}

const NOISE_GLSL = /* glsl */ `
  vec4 _perm(vec4 x) { return mod(((x*34.0)+1.0)*x, 289.0); }
  float vnoise(vec3 p) {
    vec3 a = floor(p);
    vec3 d = p - a;
    d = d * d * (3.0 - 2.0 * d);
    vec4 b = a.xxyy + vec4(0.0, 1.0, 0.0, 1.0);
    vec4 k1 = _perm(b.xyxy);
    vec4 k2 = _perm(k1.xyxy + b.zzww);
    vec4 c = k2 + a.zzzz;
    vec4 k3 = _perm(c);
    vec4 k4 = _perm(c + 1.0);
    vec4 o1 = fract(k3 * (1.0 / 41.0));
    vec4 o2 = fract(k4 * (1.0 / 41.0));
    vec4 o3 = o2 * d.z + o1 * (1.0 - d.z);
    vec2 o4 = o3.yw * d.x + o3.xz * (1.0 - d.x);
    return o4.y * d.y + o4.x * (1.0 - d.y);
  }
`;

const VERTEX_SHADER = /* glsl */ `
  uniform float uTime;
  uniform float uDistort;
  uniform float uSpeed;
  uniform float uScale;
  uniform float uPointSize;
  uniform float uAmplitude;
  uniform vec4  uPulses[3];   // xyz = axis, w = phase (radians)
  uniform float uTwoTone;     // 0.0 = single tone (use uColorPrimary only), 1.0 = two tone
  attribute float aTone;      // 0 or 1, alternating
  varying float vAlpha;
  varying float vTone;
  varying float vPulse;

  ${NOISE_GLSL}

  void main() {
    vec3 dir = normalize(position);
    float n = vnoise(position * 2.4 + uTime * uSpeed);
    float ampPush = 1.0 + uAmplitude * 0.30;

    // Great-circle pulse bands: brighten + push points whose normal lies
    // along each pulse axis at the current phase.
    float pulseSum = 0.0;
    for (int i = 0; i < 3; i++) {
      float d = dot(dir, uPulses[i].xyz);
      float band = exp(-pow((d - cos(uPulses[i].w)) * 8.0, 2.0));
      pulseSum += band;
    }
    vPulse = clamp(pulseSum, 0.0, 1.5);

    vec3 displaced = position
      + dir * (n - 0.5) * 2.0 * uDistort * ampPush
      + dir * vPulse * 0.06;
    displaced *= uScale;

    vec4 mvPos = modelViewMatrix * vec4(displaced, 1.0);
    gl_Position = projectionMatrix * mvPos;
    gl_PointSize = uPointSize * (1.0 + n * 0.8 + vPulse * 0.6)
                   * (200.0 / max(-mvPos.z, 0.0001));
    vAlpha = 0.45 + n * 0.55;
    vTone = aTone * uTwoTone;
  }
`;

const FRAGMENT_SHADER = /* glsl */ `
  uniform vec3 uColorPrimary;
  uniform vec3 uColorSecondary;
  varying float vAlpha;
  varying float vTone;
  varying float vPulse;
  void main() {
    vec2 uv = gl_PointCoord - 0.5;
    float dist = length(uv);
    if (dist > 0.5) discard;
    float falloff = 1.0 - smoothstep(0.0, 0.5, dist);
    vec3 base = mix(uColorPrimary, uColorSecondary, vTone);
    vec3 lit = base * (1.0 + falloff * 0.6 + vPulse * 0.8);
    gl_FragColor = vec4(lit, vAlpha * falloff);
  }
`;

interface ParticleOrbProps {
  state: OrbState;
  amplitude: number;
  palette: OrbPalette;
  reducedMotion: boolean;
}

function ParticleOrb({ state, amplitude, palette, reducedMotion }: ParticleOrbProps) {
  const modeRef = useRef(MODES[state]);
  modeRef.current = MODES[state];
  const ampTarget = useRef(amplitude);
  ampTarget.current = amplitude;
  const stateColorRef = useRef(STATE_COLOR[state]);
  stateColorRef.current = STATE_COLOR[state];
  const paletteRef = useRef(palette);
  paletteRef.current = palette;

  const geometry = useMemo(() => {
    const g = new THREE.BufferGeometry();
    const positions = generateSpherePositions(PARTICLE_COUNT, SPHERE_RADIUS);
    const tones = generateToneAttribute(PARTICLE_COUNT);
    g.setAttribute("position", new THREE.BufferAttribute(positions, 3));
    g.setAttribute("aTone", new THREE.BufferAttribute(tones, 1));
    return g;
  }, []);

  const material = useMemo(() => {
    const pulses = new Array(MAX_PULSES)
      .fill(0)
      .map(
        (_, i) =>
          new THREE.Vector4(
            Math.cos((i / MAX_PULSES) * Math.PI * 2),
            Math.sin((i / MAX_PULSES) * Math.PI * 2),
            (i % 2 === 0 ? 1 : -1) * 0.4,
            (i / MAX_PULSES) * Math.PI * 2,
          ),
      );
    return new THREE.ShaderMaterial({
      vertexShader: VERTEX_SHADER,
      fragmentShader: FRAGMENT_SHADER,
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
      uniforms: {
        uTime: { value: 0 },
        uDistort: { value: 0 },
        uSpeed: { value: 0 },
        uScale: { value: 1.0 },
        uPointSize: { value: 0.05 },
        uAmplitude: { value: 0 },
        uPulses: { value: pulses },
        uTwoTone: { value: 0 },
        uColorPrimary: { value: new THREE.Color("#7ec4ff") },
        uColorSecondary: { value: new THREE.Color("#7ec4ff") },
      },
    });
  }, []);

  const groupRef = useRef<THREE.Group>(null);
  const smoothedAmp = useRef(0);
  const pulsePhases = useRef<number[]>(
    new Array(MAX_PULSES).fill(0).map((_, i) => (i / MAX_PULSES) * Math.PI * 2),
  );

  useFrame(({ clock }, delta) => {
    if (reducedMotion) return;
    const cfg = modeRef.current;
    const t = clock.getElapsedTime();
    const u = material.uniforms;

    const target = ampTarget.current;
    const k =
      smoothedAmp.current < target
        ? 1 - Math.exp(-delta / 0.08)
        : 1 - Math.exp(-delta / 0.25);
    smoothedAmp.current += (target - smoothedAmp.current) * k;
    const a = smoothedAmp.current;

    u.uTime.value = t;
    u.uDistort.value =
      cfg.distort + Math.sin(t * cfg.pulseHz * 0.6) * 0.04 + a * 0.18;
    u.uSpeed.value = cfg.speed * (1 + a * 0.35);
    u.uScale.value =
      1.0 +
      Math.sin(t * cfg.pulseHz * 2.0 * Math.PI) * cfg.pulse +
      a * 0.18;
    u.uAmplitude.value = a;

    // Advance pulse phases; each loops 0..2π at its own rate.
    const pulses = u.uPulses.value as THREE.Vector4[];
    for (let i = 0; i < MAX_PULSES; i++) {
      pulsePhases.current[i] += delta * (0.6 + i * 0.25);
      if (pulsePhases.current[i] > Math.PI * 2)
        pulsePhases.current[i] -= Math.PI * 2;
      pulses[i].w = pulsePhases.current[i];
    }

    // Palette: agent palette wins when present; otherwise state color.
    const p = paletteRef.current;
    const primary = p.primary || stateColorRef.current;
    const secondary = p.secondary || primary;
    (u.uColorPrimary.value as THREE.Color).set(primary);
    (u.uColorSecondary.value as THREE.Color).set(secondary);
    u.uTwoTone.value = p.secondary ? 1 : 0;

    if (groupRef.current) {
      groupRef.current.rotation.y = t * 0.07;
      groupRef.current.rotation.x = Math.sin(t * 0.13) * 0.08;
    }
  });

  return (
    <group ref={groupRef}>
      <points geometry={geometry} material={material} />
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
    : { primary: STATE_COLOR[state] };

  const [reducedMotion, setReducedMotion] = useState(false);
  useEffect(() => {
    const m = window.matchMedia("(prefers-reduced-motion: reduce)");
    setReducedMotion(m.matches);
    const onChange = (e: MediaQueryListEvent) => setReducedMotion(e.matches);
    m.addEventListener("change", onChange);
    return () => m.removeEventListener("change", onChange);
  }, []);

  // Ring follows the sphere — breathing scale + slow rotation driven by the
  // same per-state MODES table as the shader. Phase and rotation are
  // accumulators so changes to pulseHz/speed (on state transitions) don't
  // jerk the sine wave or snap the rotation.
  const ringRef = useRef<HTMLDivElement>(null);
  const stateRef = useRef(state);
  stateRef.current = state;
  const ampRef = useRef(amp);
  ampRef.current = amp;
  useEffect(() => {
    if (reducedMotion) {
      if (ringRef.current) ringRef.current.style.transform = "";
      return;
    }
    let raf = 0;
    let phase = 0;
    let rotation = 0;
    let lastT = performance.now() / 1000;
    const tick = () => {
      const now = performance.now() / 1000;
      const dt = Math.min(now - lastT, 0.1);
      lastT = now;
      const cfg = MODES[stateRef.current];
      const a = ampRef.current;
      // Match the shader's uScale breath, slightly amplified so a 1px
      // dotted ring reads at all. Audio amp adds extra push when live.
      phase += dt * cfg.pulseHz * 2 * Math.PI;
      rotation += dt * cfg.speed * 6;
      const breath = Math.sin(phase) * cfg.pulse * 1.8 + a * 0.18;
      const scale = 1 + breath;
      if (ringRef.current) {
        ringRef.current.style.transform = `rotate(${rotation}deg) scale(${scale})`;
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
            border: `1px dotted ${STATE_COLOR[state]}`,
            opacity: 0.8,
            transition: "border-color 600ms ease",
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
