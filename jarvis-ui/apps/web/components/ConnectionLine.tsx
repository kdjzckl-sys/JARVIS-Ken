"use client";

import { useFrame } from "@react-three/fiber";
import { useMemo, useRef } from "react";
import type { MutableRefObject } from "react";
import * as THREE from "three";
import type { AgentCodename } from "@/config/agents";
import type { AgentPalette } from "@/lib/agentPalette";
import type { AgentPhase } from "@/hooks/useAgentScene";

/**
 * The neural-network link from the central JARVIS orb (origin) to one
 * agent-orb. A quadratic Bezier with a perpendicular midpoint offset so it
 * reads as flowing energy, not a straight wire.
 *
 * The far endpoint is read live from AgentNetwork's shared positions ref, so:
 *   - on spawn the orb flies out from origin and the line grows along with it
 *   - on shutdown an internal `reach` factor lerps 1 → 0 and the drawn curve
 *     retracts back toward the central orb
 *
 * State-driven:
 *   working → bright soft-colour line, packets travel JARVIS → agent at ~1Hz
 *   spawning → growing line, mid brightness, no packets yet
 *   error → flickering, colour shifts toward `deep`, no packets
 *   shutting_down → retracts + fades
 *
 * Packets are capped globally by AgentNetwork (passed in as `maxPackets`) so
 * total draw calls stay bounded regardless of how many agents are active.
 *
 * No per-frame allocations: the curve is sampled into a preallocated buffer,
 * and all vector math reuses scratch objects from useMemo.
 */

const SEGMENTS = 32;
const MID_OFFSET = 10; // perpendicular bow of the curve, scene units
const PACKET_HZ = 0.8; // traversal frequency (~1Hz per the spec)
const PACKET_BASE_SIZE = 0.9;

interface ConnectionLineProps {
  codename: AgentCodename;
  fromPosition: [number, number, number];
  palette: AgentPalette;
  agentState: AgentPhase;
  /** "out" = JARVIS → agent (working); "in" = agent → JARVIS (listening). */
  direction: "out" | "in";
  /** Per-line packet budget after the global cap is applied. */
  maxPackets: number;
  positionsRef: MutableRefObject<Record<string, THREE.Vector3>>;
  reducedMotion: boolean;
}

export function ConnectionLine({
  codename,
  fromPosition,
  palette,
  agentState,
  direction,
  maxPackets,
  positionsRef,
  reducedMotion,
}: ConnectionLineProps) {
  const stateRef = useRef(agentState);
  stateRef.current = agentState;
  const directionRef = useRef(direction);
  directionRef.current = direction;

  // Geometry: a preallocated position buffer we rewrite each frame.
  const positions = useMemo(() => new Float32Array((SEGMENTS + 1) * 3), []);
  const geometry = useMemo(() => {
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(positions, 3));
    return g;
  }, [positions]);
  const lineMaterial = useMemo(
    () =>
      new THREE.LineBasicMaterial({
        color: new THREE.Color(palette.core),
        transparent: true,
        opacity: 0.55,
        depthWrite: false,
        blending: THREE.AdditiveBlending,
      }),
    [palette.core],
  );
  const line = useMemo(() => {
    const l = new THREE.Line(geometry, lineMaterial);
    l.frustumCulled = false;
    return l;
  }, [geometry, lineMaterial]);

  const packetGeo = useMemo(
    () => new THREE.SphereGeometry(PACKET_BASE_SIZE, 8, 8),
    [],
  );
  const packetMat = useMemo(
    () =>
      new THREE.MeshBasicMaterial({
        color: new THREE.Color(palette.white),
        transparent: true,
        opacity: 0.95,
        depthWrite: false,
        blending: THREE.AdditiveBlending,
      }),
    [palette.white],
  );

  const packetCount = Math.max(0, Math.min(3, maxPackets));
  const packetRefs = useRef<(THREE.Mesh | null)[]>([]);

  // Scratch — allocated once, mutated in-frame.
  const from = useMemo(() => new THREE.Vector3(), []);
  const to = useMemo(() => new THREE.Vector3(), []);
  const dir = useMemo(() => new THREE.Vector3(), []);
  const up = useMemo(() => new THREE.Vector3(), []);
  const perp = useMemo(() => new THREE.Vector3(), []);
  const control = useMemo(() => new THREE.Vector3(), []);
  const colDeep = useMemo(() => new THREE.Color(palette.deep), [palette.deep]);
  const colCore = useMemo(() => new THREE.Color(palette.core), [palette.core]);
  const colSoft = useMemo(() => new THREE.Color(palette.soft), [palette.soft]);

  const reachRef = useRef(1);

  // Sample the quadratic Bezier at param u into (out). No allocations.
  const bezier = (u: number, out: THREE.Vector3) => {
    const omu = 1 - u;
    const b0 = omu * omu;
    const b1 = 2 * omu * u;
    const b2 = u * u;
    out.set(
      b0 * from.x + b1 * control.x + b2 * to.x,
      b0 * from.y + b1 * control.y + b2 * to.y,
      b0 * from.z + b1 * control.z + b2 * to.z,
    );
    return out;
  };

  useFrame(({ clock }, delta) => {
    const t = clock.getElapsedTime();
    const state = stateRef.current;

    from.set(fromPosition[0], fromPosition[1], fromPosition[2]);
    const live = positionsRef.current[codename];
    if (live) to.copy(live);
    else to.set(0, 0, 0);

    // Retract on shutdown: reach 1 → 0.
    const reachTarget = state === "shutting_down" ? 0 : 1;
    const kReach = 1 - Math.exp(-delta / 0.12);
    reachRef.current += (reachTarget - reachRef.current) * kReach;
    const reach = reachRef.current;

    // Control point: midpoint + perpendicular bow.
    dir.subVectors(to, from);
    const len = dir.length() || 1;
    up.set(0, 1, 0);
    if (Math.abs(dir.y / len) > 0.92) up.set(1, 0, 0); // dir ≈ vertical
    perp.crossVectors(dir, up).normalize();
    control
      .copy(from)
      .addScaledVector(dir, 0.5)
      .addScaledVector(perp, MID_OFFSET);

    // Rewrite the curve, drawing only up to `reach` (retract effect).
    const scratch = perp; // reuse perp as the sample scratch after control set
    for (let j = 0; j <= SEGMENTS; j++) {
      const u = reach * (j / SEGMENTS);
      bezier(u, scratch);
      const o = j * 3;
      positions[o] = scratch.x;
      positions[o + 1] = scratch.y;
      positions[o + 2] = scratch.z;
    }
    geometry.attributes.position.needsUpdate = true;

    // Line colour + opacity by state.
    if (state === "error") {
      const flick = 0.5 + 0.5 * Math.sin(t * 24 + codename.length);
      lineMaterial.color.copy(colDeep);
      lineMaterial.opacity = 0.22 + 0.22 * flick;
    } else if (state === "working") {
      // Fire up: bright soft-colour line carrying packets — the lit path.
      lineMaterial.color.copy(colSoft);
      lineMaterial.opacity = 0.95;
    } else if (state === "spawning") {
      lineMaterial.color.copy(colCore);
      lineMaterial.opacity = 0.6;
    } else {
      // idle / shutting_down / fallback — clearly visible at rest (every link
      // on), with working lines firing brighter on top.
      lineMaterial.color.copy(colCore);
      lineMaterial.opacity = 0.55 * reach;
    }

    // Packets — only when working. Travel out (or in) along the curve, ~1Hz,
    // staggered, scaled by a sin profile so they fade in/out at the ends.
    const showPackets = state === "working" && !reducedMotion && packetCount > 0;
    for (let p = 0; p < packetRefs.current.length; p++) {
      const mesh = packetRefs.current[p];
      if (!mesh) continue;
      if (!showPackets) {
        mesh.scale.setScalar(0.0001);
        continue;
      }
      const offset = p / packetCount;
      let u = ((t * PACKET_HZ + offset) % 1 + 1) % 1;
      if (directionRef.current === "in") u = 1 - u;
      u *= reach;
      bezier(u, mesh.position);
      const fade = Math.sin(Math.PI * (u / (reach || 1))); // 0 at ends, 1 mid
      mesh.scale.setScalar(Math.max(0.0001, fade));
    }
  });

  return (
    <group>
      <primitive object={line} />
      {Array.from({ length: packetCount }).map((_, p) => (
        <mesh
          key={p}
          ref={(m: THREE.Mesh | null) => {
            packetRefs.current[p] = m;
          }}
          geometry={packetGeo}
          material={packetMat}
        />
      ))}
    </group>
  );
}
