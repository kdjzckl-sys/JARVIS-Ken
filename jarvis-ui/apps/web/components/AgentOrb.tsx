"use client";

import { useFrame } from "@react-three/fiber";
import { useEffect, useMemo, useRef } from "react";
import type { MutableRefObject } from "react";
import * as THREE from "three";
import type { AgentCodename } from "@/config/agents";
import type { AgentPalette } from "@/lib/agentPalette";
import type { AgentPhase } from "@/hooks/useAgentScene";

/**
 * A single satellite agent-orb. Same particle architecture as the central
 * JARVIS orb (Fibonacci shell + radial filaments + tilted rings + hot core +
 * outer sparks), reproduced here at satellite scale and tinted by the agent's
 * palette. It is intentionally NOT the central orb component: that component
 * owns its own <Canvas> + EffectComposer and mutates a single shared Bloom
 * pass — neither of which composes inside a multi-orb scene. The math is the
 * same shape, the budget is smaller (the central orb runs 9000 particles; a
 * satellite at ~1/3 scale runs far fewer), and bloom here is the scene-level
 * pass in AgentNetwork picking up each orb's emissive brightness.
 *
 * All animation is written directly to refs inside useFrame — no React state
 * per frame. The only allocations live in useMemo; the per-particle loop
 * reuses scratch objects.
 */

const PARTICLE_COUNT = 1200;
const ORB_RADIUS = 8; // shell radius in scene units (satellite size on the 50u sphere)
// Particle size is tuned for the agent camera distance (~160u), NOT the orb's
// own scale: at that distance a 0.05u tetrahedron is sub-pixel (invisible). 0.3
// puts each particle at ~2px on screen — matching the central orb's read.
const TET_RADIUS = 0.3;
const PHI = 2.39996322972865332; // golden-angle radians
// Positional sway is OFF: orbs hold their scattered slot dead still so the
// neural-mesh dendrites anchored to their centres don't shimmer. The orbs stay
// alive via internal particle flow + slow group rotation, not by drifting.
const SWAY_AMP = 0; // bounded positional sway amplitude (scene units)

// Layer budgets — same ratios as the central orb.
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
const NUM_RAYS = 48;
const PER_RAY = Math.max(1, Math.floor(N_FILAMENTS / NUM_RAYS));
const NUM_RINGS = 7;
const PER_RING = Math.max(1, Math.floor(N_RINGS / NUM_RINGS));

interface OrbVisual {
  distort: number;
  speed: number;
  pulse: number;
  pulseHz: number;
  /** Brightness multiplier folded into particle lightness. */
  intensity: number;
  /** 0..1 saturation knock-down (error reads desaturated). */
  desat: number;
  /** Non-pulsing base group scale. */
  scaleBase: number;
  /** Rhythmic scale pulse amplitude (working "breathing"). */
  scalePulse: number;
  scalePulseHz: number;
}

/**
 * Steady-state visual target per phase. spawning / shutting_down scale is
 * driven by an explicit timeline (see useFrame) so it hits 800ms / 500ms
 * exactly; the scaleBase here is the value the timeline animates toward / from.
 */
const PHASE_VISUAL: Record<AgentPhase, OrbVisual> = {
  spawning: {
    distort: 0.2,
    speed: 0.8,
    pulse: 0.05,
    pulseHz: 1.2,
    intensity: 0.7,
    desat: 0.1,
    scaleBase: 1.0,
    scalePulse: 0,
    scalePulseHz: 0,
  },
  // At-rest ring member: dim, slow ~4s breath. Present but clearly dormant.
  idle: {
    distort: 0.16,
    speed: 0.3,
    pulse: 0.04,
    pulseHz: 0.25,
    intensity: 0.75,
    desat: 0.05,
    scaleBase: 1.0,
    scalePulse: 0.015,
    scalePulseHz: 0.25,
  },
  // Hand-off beat between idle and working.
  connecting: {
    distort: 0.25,
    speed: 1.0,
    pulse: 0.06,
    pulseHz: 1.0,
    intensity: 0.9,
    desat: 0.05,
    scaleBase: 1.0,
    scalePulse: 0,
    scalePulseHz: 0,
  },
  // The "fire up": bright, fast radial flow, rhythmic 0.5s scale pulse.
  working: {
    distort: 0.42,
    speed: 1.6,
    pulse: 0.12,
    pulseHz: 2.0,
    intensity: 1.4,
    desat: 0,
    scaleBase: 1.05,
    scalePulse: 0.05, // 1.05 ± 0.05 → pulses 1.0 ↔ 1.1
    scalePulseHz: 2.0, // 0.5s period
  },
  error: {
    distort: 0.05,
    speed: 0.2,
    pulse: 0.02,
    pulseHz: 0.4,
    intensity: 0.5,
    desat: 0.55,
    scaleBase: 0.92,
    scalePulse: 0,
    scalePulseHz: 0,
  },
  shutting_down: {
    distort: 0.1,
    speed: 0.4,
    pulse: 0.03,
    pulseHz: 0.6,
    intensity: 0.45,
    desat: 0.2,
    scaleBase: 1.0,
    scalePulse: 0,
    scalePulseHz: 0,
  },
};

// Smoothing time constants (seconds). Intensity is fastest so the working
// fire-up ramps in ~200ms; motion params ease over ~450ms like the central orb.
const TAU_INTENSITY = 0.08;
const TAU_MOTION = 0.15;
const TAU_SCALE = 0.1;

const easeOutCubic = (p: number) => 1 - Math.pow(1 - p, 3);
const easeInCubic = (p: number) => p * p * p;

interface AgentOrbProps {
  codename: AgentCodename;
  phase: AgentPhase;
  palette: AgentPalette;
  targetPosition: [number, number, number];
  /** 0..1 seed for drift phase offset (keeps orbs out of lockstep). */
  seed: number;
  reducedMotion: boolean;
  /** Shared map AgentNetwork owns; we write our live world centre here. */
  positionsRef: MutableRefObject<Record<string, THREE.Vector3>>;
}

export function AgentOrb({
  codename,
  phase,
  palette,
  targetPosition,
  seed,
  reducedMotion,
  positionsRef,
}: AgentOrbProps) {
  const meshRef = useRef<THREE.InstancedMesh>(null);
  const groupRef = useRef<THREE.Group>(null);

  // Targets refreshed every render; smoothed values lerp toward them in-frame.
  const target = useRef(PHASE_VISUAL[phase]);
  target.current = PHASE_VISUAL[phase];
  const phaseRef = useRef(phase);
  phaseRef.current = phase;
  const targetPosRef = useRef(targetPosition);
  targetPosRef.current = targetPosition;

  // Smoothed scalar state (all mutated in-frame, never via setState).
  const sm = useRef({ ...PHASE_VISUAL[phase] });
  const intensityRef = useRef(PHASE_VISUAL[phase].intensity);
  const desatRef = useRef(PHASE_VISUAL[phase].desat);
  const scaleBaseRef = useRef(0); // start collapsed → spawn animates up
  const opacityRef = useRef(0);
  const audioTimeRef = useRef(seed * 100); // desync orbs via seed offset
  const phaseStartRef = useRef<number | null>(null);
  const prevPhaseRef = useRef<AgentPhase | null>(null);

  const dummy = useMemo(() => new THREE.Object3D(), []);
  const colorScratch = useMemo(() => new THREE.Color(), []);

  // Resolve the orb's 1–3 particle tones once per palette. Particles cycle
  // through them by index (i % count) — the multi-tone generalisation of the
  // central orb's mod(gl_VertexID, 2) two-tone.
  const hues = useMemo(() => {
    const c = new THREE.Color();
    const t = { h: 0, s: 0, l: 0 };
    const hue: number[] = [];
    const sat: number[] = [];
    for (const hex of palette.orbHues) {
      c.set(hex);
      c.getHSL(t);
      hue.push(t.h);
      sat.push(t.s);
    }
    return { hue, sat, count: Math.max(1, hue.length) };
  }, [palette]);
  const huesRef = useRef(hues);
  huesRef.current = hues;

  const geometry = useMemo(() => new THREE.TetrahedronGeometry(TET_RADIUS), []);
  const material = useMemo(
    () =>
      new THREE.MeshBasicMaterial({
        color: 0xffffff,
        transparent: true,
        opacity: 0,
        depthWrite: false,
        blending: THREE.AdditiveBlending,
      }),
    [],
  );

  // Register a shared Vector3 for this orb (the connection line reads it). The
  // orb starts at the central origin so the line begins collapsed and grows as
  // the orb flies out. AgentNetwork also pre-seeds this; belt-and-suspenders.
  useEffect(() => {
    const positions = positionsRef.current;
    if (!positions[codename]) {
      positions[codename] = new THREE.Vector3(0, 0, 0);
    }
    return () => {
      delete positions[codename];
    };
  }, [codename, positionsRef]);

  // Seed rest positions / colors once.
  useEffect(() => {
    const mesh = meshRef.current;
    if (!mesh) return;
    colorScratch.set(palette.core);
    for (let i = 0; i < PARTICLE_COUNT; i++) {
      const y = 1 - (i / (PARTICLE_COUNT - 1)) * 2;
      const ring = Math.sqrt(Math.max(0, 1 - y * y));
      const ang = PHI * i;
      dummy.position.set(
        Math.cos(ang) * ring * ORB_RADIUS,
        y * ORB_RADIUS,
        Math.sin(ang) * ring * ORB_RADIUS,
      );
      dummy.updateMatrix();
      mesh.setMatrixAt(i, dummy.matrix);
      mesh.setColorAt(i, colorScratch);
    }
    mesh.instanceMatrix.needsUpdate = true;
    if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
    // palette.core intentionally excluded — reseeding on palette change is
    // unnecessary (the per-frame loop recolors), and palettes are stable.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [dummy, colorScratch]);

  useFrame(({ clock }, delta) => {
    const group = groupRef.current;
    const mesh = meshRef.current;
    if (!group || !mesh) return;

    const t = clock.getElapsedTime();
    const [bx, by, bz] = targetPosRef.current; // fixed Fibonacci slot (base)

    // Reduced motion: park at the static base, no orbit/churn.
    if (reducedMotion) {
      group.position.set(bx, by, bz);
      group.scale.setScalar(phaseRef.current === "shutting_down" ? 0.001 : 1);
      material.opacity = phaseRef.current === "shutting_down" ? 0 : 0.9;
      positionsRef.current[codename]?.set(bx, by, bz);
      return;
    }

    // Static scattered slot (no revolution) — just hold position, with sway.
    const tx = bx;
    const ty = by;
    const tz = bz;

    // Track phase-entry time for the spawn / shutdown timelines.
    if (prevPhaseRef.current !== phaseRef.current) {
      prevPhaseRef.current = phaseRef.current;
      phaseStartRef.current = t;
    }
    const phaseAge = t - (phaseStartRef.current ?? t);

    // Smooth motion params + intensity + desat toward the phase target.
    const kMotion = 1 - Math.exp(-delta / TAU_MOTION);
    const kInt = 1 - Math.exp(-delta / TAU_INTENSITY);
    const tg = target.current;
    sm.current.distort += (tg.distort - sm.current.distort) * kMotion;
    sm.current.speed += (tg.speed - sm.current.speed) * kMotion;
    sm.current.pulse += (tg.pulse - sm.current.pulse) * kMotion;
    sm.current.pulseHz += (tg.pulseHz - sm.current.pulseHz) * kMotion;
    intensityRef.current += (tg.intensity - intensityRef.current) * kInt;
    desatRef.current += (tg.desat - desatRef.current) * kMotion;
    const cfg = sm.current;

    // Audio-free time accumulator (satellites have no per-orb audio); speed is
    // purely state-driven. Keeps the same churn structure as the central orb.
    audioTimeRef.current += delta * (0.6 + cfg.speed * 0.5);
    const at = audioTimeRef.current;

    // ── Group transform: position lerp + bounded sway, scale timeline, opacity ──
    // Lerp toward the target PLUS a small oscillation, so the orb breathes
    // around its slot without integrating into an unbounded drift.
    const kPos = 1 - Math.exp(-delta / 0.25);
    const swayX = Math.sin(t * 0.5 + seed * 6.28) * SWAY_AMP;
    const swayY = Math.cos(t * 0.37 + seed * 6.28) * SWAY_AMP;
    group.position.x += (tx + swayX - group.position.x) * kPos;
    group.position.y += (ty + swayY - group.position.y) * kPos;
    group.position.z += (tz - group.position.z) * kPos;

    // Scale: explicit timeline for spawn/shutdown, smoothed base otherwise.
    let scaleTargetBase = tg.scaleBase;
    let opacityTarget = 1;
    if (phaseRef.current === "spawning") {
      const p = Math.min(1, phaseAge / 0.8);
      scaleTargetBase = easeOutCubic(p);
      opacityTarget = p;
    } else if (phaseRef.current === "shutting_down") {
      const p = Math.min(1, phaseAge / 0.5);
      scaleTargetBase = 1 - easeInCubic(p);
      opacityTarget = 1 - p;
    }
    const kScale = 1 - Math.exp(-delta / TAU_SCALE);
    scaleBaseRef.current += (scaleTargetBase - scaleBaseRef.current) * kScale;
    opacityRef.current += (opacityTarget - opacityRef.current) * kScale;

    const pulseScale =
      tg.scalePulse > 0
        ? tg.scalePulse * Math.sin(t * tg.scalePulseHz * 2 * Math.PI)
        : 0;
    const finalScale = Math.max(0.0001, scaleBaseRef.current + pulseScale);
    group.scale.setScalar(finalScale);
    material.opacity = Math.max(0, Math.min(1, opacityRef.current)) * 0.95;

    // Error flicker on brightness.
    let intensity = intensityRef.current;
    if (phaseRef.current === "error") {
      intensity *= 0.78 + 0.22 * Math.sin(t * 31 + seed * 50) * Math.cos(t * 13);
    }

    // Particle hues resolved once per frame (chosen per-particle in the loop).
    const H = huesRef.current;
    const desat = desatRef.current;

    const breathSine = Math.sin(at * cfg.pulseHz * 2 * Math.PI);
    const breath = 1 + cfg.pulse * breathSine;
    const corePulse = 1 + 0.35 * Math.sin(at * cfg.pulseHz * 4);
    const raySpin = at * 0.25 * cfg.speed;
    const r0 = ORB_RADIUS;
    const distScale = 1 / (r0 * 1.3);
    // White-hot core strength scales with how far past 1.0 the intensity is
    // (i.e. working pushes a white centre; idle/error don't).
    const whiteCore = Math.max(0, Math.min(0.6, intensity - 1));

    for (let i = 0; i < PARTICLE_COUNT; i++) {
      let px = 0;
      let py = 0;
      let pz = 0;
      let layer = 0.5;

      if (i < N_SHELL) {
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
        const flow = (((baseT + at * 0.35 * cfg.speed) % 1) + 1) % 1;
        const dist = flow * r0 * 1.4 * breath;
        px = dx * dist;
        py = dy * dist;
        pz = dz * dist;
        layer = 0.9 - flow * 0.55;
      } else if (i < I_CORE_START) {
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
        const j = i - I_CORE_START;
        const f2 = (j + 0.5) / N_CORE;
        const yy2 = 1 - 2 * f2;
        const rr2 = Math.sqrt(Math.max(0, 1 - yy2 * yy2));
        const ang2 = j * PHI + at * 0.6 * cfg.speed;
        const cR = r0 * 0.12 * corePulse;
        px = Math.cos(ang2) * rr2 * cR;
        py = yy2 * cR;
        pz = Math.sin(ang2) * rr2 * cR;
        layer = 1.0;
      } else {
        const j = i - I_SPARK_START;
        const sang = j * PHI + at * 0.08;
        const sf = (((j * 0.7311 + at * 0.04) % 1) + 1) % 1;
        const syy = 1 - 2 * sf;
        const srr = Math.sqrt(Math.max(0, 1 - syy * syy));
        const sR = r0 * (1.15 + 0.25 * Math.sin(j * 0.31 + at * 0.7));
        px = Math.cos(sang) * srr * sR;
        py = syy * sR;
        pz = Math.sin(sang) * srr * sR;
        layer = 0.3;
      }

      dummy.position.set(px, py, pz);
      dummy.updateMatrix();
      mesh.setMatrixAt(i, dummy.matrix);

      const d = Math.sqrt(px * px + py * py + pz * pz) * distScale;
      const proximity = 1 - Math.min(1, d);
      const prox2 = proximity * proximity * layer;
      // Cycle particles across the agent's 1–3 tones by index.
      const ti = H.count > 1 ? i % H.count : 0;
      const baseHue = H.hue[ti];
      const baseSat = H.sat[ti];
      // Saturation: base hue saturation, knocked toward white at the hot centre
      // (whiteCore) and toward grey by the error desat.
      const sat = baseSat * (1 - 0.25 * prox2) * (1 - whiteCore * prox2) * (1 - desat);
      const lit = Math.min(0.97, (0.38 + 0.55 * prox2) * intensity);
      colorScratch.setHSL(baseHue, Math.max(0, sat), lit);
      mesh.setColorAt(i, colorScratch);
    }

    mesh.instanceMatrix.needsUpdate = true;
    if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;

    group.rotation.y = at * 0.12;
    group.rotation.x = Math.sin(at * 0.17) * 0.1;

    // Publish live world centre for the connection line + label projection.
    positionsRef.current[codename]?.copy(group.position);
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
