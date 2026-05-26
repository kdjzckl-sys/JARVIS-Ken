"use client";

import { Canvas, useFrame, useThree } from "@react-three/fiber";
import { Bloom, EffectComposer } from "@react-three/postprocessing";
import { useEffect, useMemo, useRef, useState } from "react";
import type { MutableRefObject } from "react";
import * as THREE from "three";
import { AGENT_CODENAMES } from "@/config/agents";
import { AGENT_PALETTES } from "@/lib/agentPalette";
import { AgentOrb } from "./AgentOrb";
import { ConnectionLine } from "./ConnectionLine";
import {
  useAgentScene,
  type RenderAgent,
  type AgentPhase,
} from "@/hooks/useAgentScene";

/**
 * The multi-agent visualization layer. A full-viewport, transparent,
 * pointer-events-none <Canvas> mounted BEHIND the central JARVIS orb (which
 * keeps its own untouched canvas). Scene origin [0,0,0] projects to viewport
 * centre — i.e. the central orb — so connection lines emanate from it.
 *
 * Data comes from useAgentScene (which adapts the existing ws event bus; no
 * Zustand store). This component owns:
 *   - the shared live-position map (agent orbs write, connection lines read)
 *   - the global packet budget (capped so draw calls stay bounded)
 *   - a projected DOM label overlay (billboarded by construction — labels are
 *     2D HTML positioned from each orb's projected screen coordinate; this
 *     replaces drei's <Html>, which isn't a project dependency)
 */

const FROM_ORIGIN: [number, number, number] = [0, 0, 0];
const CAMERA_Z = 252; // pulled back so the SCENE_RADIUS-84 ring clears JARVIS yet keeps top/bottom orbs in frame
const LABEL_Y_OFFSET = 13; // world-units above the orb centre for the label
const GLOBAL_PACKET_CAP = 12;
// JARVIS sits at the scene origin; dendrites reach in to it.
const JARVIS_KEY = "__jarvis__";
const JARVIS_POS = new THREE.Vector3(0, 0, 0);
const JARVIS_RGB: [number, number, number] = (() => {
  const c = new THREE.Color("#00B8FF");
  return [c.r, c.g, c.b];
})();

type LabelEntry = { x: number; y: number; visible: boolean };

export function AgentNetwork() {
  const { renderAgents } = useAgentScene();

  const [reducedMotion, setReducedMotion] = useState(false);
  useEffect(() => {
    const m = window.matchMedia("(prefers-reduced-motion: reduce)");
    setReducedMotion(m.matches);
    const onChange = (e: MediaQueryListEvent) => setReducedMotion(e.matches);
    m.addEventListener("change", onChange);
    return () => m.removeEventListener("change", onChange);
  }, []);

  // Live world centres, written by AgentOrb and read by ConnectionLine + the
  // projection updater. Owned here so lifecycle (seed/cleanup) is centralized.
  const positionsRef = useRef<Record<string, THREE.Vector3>>({});
  const labelRegistry = useRef<Record<string, LabelEntry>>({});

  // Seed a position for any new agent (at origin → lines start collapsed) and
  // drop entries for agents that have left the scene.
  useEffect(() => {
    const present = new Set(renderAgents.map((a) => a.codename));
    for (const a of renderAgents) {
      if (!positionsRef.current[a.codename]) {
        positionsRef.current[a.codename] = new THREE.Vector3(0, 0, 0);
      }
    }
    for (const key of Object.keys(positionsRef.current)) {
      if (!present.has(key as RenderAgent["codename"])) {
        delete positionsRef.current[key];
        delete labelRegistry.current[key];
      }
    }
  }, [renderAgents]);

  // Global packet budget: split the cap across currently-working lines, 1..3 each.
  const workingCount = renderAgents.filter((a) => a.phase === "working").length;
  const maxPackets =
    workingCount > 0
      ? Math.max(1, Math.min(3, Math.floor(GLOBAL_PACKET_CAP / workingCount)))
      : 0;

  // Live phase lookup for the neural mesh (so links can light up when either
  // endpoint agent is working). A ref so the mesh's per-frame loop reads the
  // latest phases without a stale closure.
  const phaseMap = useMemo(() => {
    const m: Record<string, AgentPhase> = {};
    for (const a of renderAgents) m[a.codename] = a.phase;
    return m;
  }, [renderAgents]);
  const phaseRef = useRef(phaseMap);
  phaseRef.current = phaseMap;

  return (
    <div className="pointer-events-none absolute inset-0">
      <Canvas
        camera={{ position: [0, 0, CAMERA_Z], fov: 45, near: 0.1, far: 1000 }}
        dpr={[1, 2]}
        gl={{ antialias: true, alpha: true, premultipliedAlpha: false }}
        onCreated={({ gl }) => gl.setClearColor(0x000000, 0)}
        style={{ background: "transparent", width: "100%", height: "100%" }}
        frameloop={renderAgents.length === 0 ? "never" : "always"}
      >
        <NeuralMesh
          positionsRef={positionsRef}
          phaseRef={phaseRef}
          reducedMotion={reducedMotion}
        />
        {renderAgents.map((agent) => (
          <AgentOrb
            key={agent.codename}
            codename={agent.codename}
            phase={agent.phase}
            palette={agent.palette}
            targetPosition={agent.targetPosition}
            seed={agent.seed}
            reducedMotion={reducedMotion}
            positionsRef={positionsRef}
          />
        ))}
        {renderAgents.map((agent) => (
          <ConnectionLine
            key={`link-${agent.codename}`}
            codename={agent.codename}
            fromPosition={FROM_ORIGIN}
            palette={agent.palette}
            agentState={agent.phase}
            direction="out"
            maxPackets={maxPackets}
            positionsRef={positionsRef}
            reducedMotion={reducedMotion}
          />
        ))}
        <ProjectionUpdater
          positionsRef={positionsRef}
          labelRegistry={labelRegistry}
        />
        <EffectComposer>
          <Bloom
            intensity={1.6}
            luminanceThreshold={0.14}
            luminanceSmoothing={0.4}
            mipmapBlur
          />
        </EffectComposer>
      </Canvas>

      <AgentLabels renderAgents={renderAgents} labelRegistry={labelRegistry} />
    </div>
  );
}

// Per-vertex brightness by phase. Working edges glow and pulse at ~0.5s
// (matching the orb fire-up); idle sits faint; spawning/connecting mid; error
// flickers. Clamped so additive bloom doesn't blow out.
const WORK_PULSE_HZ = 2;
function edgeBrightness(
  phase: AgentPhase | undefined,
  t: number,
  reducedMotion: boolean,
): number {
  switch (phase) {
    case "working":
      return reducedMotion
        ? 1.4
        : 1.0 + 0.6 * (0.5 + 0.5 * Math.sin(t * WORK_PULSE_HZ * 2 * Math.PI));
    case "spawning":
    case "connecting":
      return 0.85;
    case "error":
      return reducedMotion ? 0.4 : 0.35 + 0.25 * Math.sin(t * 20);
    default:
      return 0.78; // idle / at rest — kept clearly visible, not just a hint
  }
}

// Tiny deterministic RNG so the dendrite topology is stable across renders.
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

/** A dendrite vertex described in the A→B local frame (u = along, v = perp). */
interface DVert {
  a: string; // source orb
  b: string; // target orb
  u: number; // 0..1 along the A→B axis
  v: number; // perpendicular offset coefficient (× chord length)
  phase: number; // wiggle phase
}

/**
 * The neural network as DENDRITES reaching in to JARVIS: each orb grows a
 * branching tendril from itself to the central orb — a jagged main filament
 * with side-forks and twigs, rather than a straight spoke. Topology is
 * generated once (seeded) in a local orb→JARVIS frame; each frame the world
 * positions are rebuilt from the live orb centres (so the tendrils track the
 * scattered orbs) with a slow wiggle, coloured as a gradient from the orb's
 * colour into JARVIS blue. A tendril lights up and pulses when its orb works.
 *
 * One THREE.LineSegments, per-vertex colour — a single draw call. No per-frame
 * allocations: positions/colours are written into preallocated buffers.
 */
function NeuralMesh({
  positionsRef,
  phaseRef,
  reducedMotion,
}: {
  positionsRef: MutableRefObject<Record<string, THREE.Vector3>>;
  phaseRef: MutableRefObject<Record<string, AgentPhase>>;
  reducedMotion: boolean;
}) {
  // Build the dendrite vertex list once. One tendril per orb, reaching from the
  // orb (u=0) in to JARVIS at the centre (u=1). Vertices come in pairs (each
  // pair = one line segment).
  const verts = useMemo<DVert[]>(() => {
    const rng = mulberry32(0x5eed);
    const out: DVert[] = [];
    const n = AGENT_CODENAMES.length;
    const M = 6; // main-filament segments
    for (let i = 0; i < n; i++) {
      const a = AGENT_CODENAMES[i];
      const b = JARVIS_KEY;
      const push = (u: number, v: number) =>
        out.push({ a, b, u, v, phase: rng() * Math.PI * 2 });

      // Jagged main filament, anchored exactly on both orbs (v=0 at ends).
      const main: { u: number; v: number }[] = [];
      for (let k = 0; k <= M; k++) {
        const u = k / M;
        const taper = Math.sin(Math.PI * u); // 0 at the orbs, max mid-span
        const v = k === 0 || k === M ? 0 : (rng() * 2 - 1) * 0.13 * taper;
        main.push({ u, v });
      }
      for (let k = 0; k < M; k++) {
        push(main[k].u, main[k].v);
        push(main[k + 1].u, main[k + 1].v);
      }

      // Side branches off two interior nodes — a fork plus a short twig each.
      for (const baseIdx of [2, 4]) {
        const base = main[baseIdx];
        const dir = rng() < 0.5 ? 1 : -1;
        const n1u = base.u + 0.06;
        const n1v = base.v + dir * (0.12 + rng() * 0.06);
        const n2u = n1u + 0.05;
        const n2v = n1v + dir * (0.14 + rng() * 0.08);
        const twU = n1u - 0.03;
        const twV = n1v - dir * (0.08 + rng() * 0.05);
        push(base.u, base.v);
        push(n1u, n1v); // fork base → node1
        push(n1u, n1v);
        push(n2u, n2v); // node1 → node2 (tip)
        push(n1u, n1v);
        push(twU, twV); // node1 → twig
      }
    }
    return out;
  }, []);

  // Precompute each agent's core RGB once (never inside useFrame).
  const agentRGB = useMemo(() => {
    const m: Record<string, [number, number, number]> = {};
    const c = new THREE.Color();
    for (const code of AGENT_CODENAMES) {
      c.set(AGENT_PALETTES[code].core);
      m[code] = [c.r, c.g, c.b];
    }
    return m;
  }, []);

  const positions = useMemo(() => new Float32Array(verts.length * 3), [verts]);
  const colors = useMemo(() => new Float32Array(verts.length * 3), [verts]);
  const geometry = useMemo(() => {
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(positions, 3));
    g.setAttribute("color", new THREE.BufferAttribute(colors, 3));
    return g;
  }, [positions, colors]);
  const material = useMemo(
    () =>
      new THREE.LineBasicMaterial({
        vertexColors: true,
        transparent: true,
        opacity: 0.95,
        depthWrite: false,
        blending: THREE.AdditiveBlending,
      }),
    [],
  );
  const segments = useMemo(() => {
    const s = new THREE.LineSegments(geometry, material);
    s.frustumCulled = false;
    return s;
  }, [geometry, material]);

  useFrame(({ clock }) => {
    const t = clock.getElapsedTime();
    const pos = positionsRef.current;
    const phases = phaseRef.current;
    for (let i = 0; i < verts.length; i++) {
      const dv = verts[i];
      const pa = pos[dv.a];
      const pb = dv.b === JARVIS_KEY ? JARVIS_POS : pos[dv.b];
      const o = i * 3;
      if (!pa || !pb) continue;

      const dx = pb.x - pa.x;
      const dy = pb.y - pa.y;
      const dz = pb.z - pa.z;
      const len = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1;
      // Perpendicular in the screen (XY) plane.
      let px = -dy;
      let py = dx;
      const pl = Math.sqrt(px * px + py * py) || 1;
      px /= pl;
      py /= pl;

      const u = dv.u;
      const wig = reducedMotion ? 1 : 1 + 0.3 * Math.sin(t * 1.5 + dv.phase);
      const off = len * dv.v * wig;
      positions[o] = pa.x + dx * u + px * off;
      positions[o + 1] = pa.y + dy * u + py * off;
      positions[o + 2] = pa.z + dz * u;

      const ba = edgeBrightness(phases[dv.a], t, reducedMotion);
      const bb =
        dv.b === JARVIS_KEY ? 0.55 : edgeBrightness(phases[dv.b], t, reducedMotion);
      const br = ba * (1 - u) + bb * u;
      const ra = agentRGB[dv.a];
      const rb = dv.b === JARVIS_KEY ? JARVIS_RGB : agentRGB[dv.b];
      colors[o] = (ra[0] * (1 - u) + rb[0] * u) * br;
      colors[o + 1] = (ra[1] * (1 - u) + rb[1] * u) * br;
      colors[o + 2] = (ra[2] * (1 - u) + rb[2] * u) * br;
    }
    geometry.attributes.position.needsUpdate = true;
    geometry.attributes.color.needsUpdate = true;
  });

  return <primitive object={segments} />;
}

/**
 * Runs inside the Canvas. Projects each orb's live world centre (offset up by
 * LABEL_Y_OFFSET) to screen pixels and stashes it in labelRegistry for the DOM
 * overlay to read. One scratch vector, reused every frame.
 */
function ProjectionUpdater({
  positionsRef,
  labelRegistry,
}: {
  positionsRef: MutableRefObject<Record<string, THREE.Vector3>>;
  labelRegistry: MutableRefObject<Record<string, LabelEntry>>;
}) {
  const { camera, size } = useThree();
  const v = useMemo(() => new THREE.Vector3(), []);

  useFrame(() => {
    for (const code of Object.keys(positionsRef.current)) {
      const pos = positionsRef.current[code];
      v.copy(pos);
      v.y += LABEL_Y_OFFSET;
      v.project(camera);
      labelRegistry.current[code] = {
        x: (v.x * 0.5 + 0.5) * size.width,
        y: (-v.y * 0.5 + 0.5) * size.height,
        visible: v.z < 1,
      };
    }
  });

  return null;
}

/**
 * DOM label overlay. One billboarded label per agent, positioned each animation
 * frame from labelRegistry (so it tracks the orb). Opacity follows phase:
 * working = full, error = dimmed, spawning / shutting_down = hidden.
 */
function AgentLabels({
  renderAgents,
  labelRegistry,
}: {
  renderAgents: RenderAgent[];
  labelRegistry: MutableRefObject<Record<string, LabelEntry>>;
}) {
  const nodes = useRef<Map<string, HTMLDivElement>>(new Map());
  const agentsRef = useRef(renderAgents);
  agentsRef.current = renderAgents;

  useEffect(() => {
    let raf = 0;
    const tick = () => {
      for (const agent of agentsRef.current) {
        const el = nodes.current.get(agent.codename);
        if (!el) continue;
        const entry = labelRegistry.current[agent.codename];
        const targetOpacity =
          agent.phase === "spawning" || agent.phase === "shutting_down"
            ? 0
            : agent.phase === "idle"
              ? 0.5
              : agent.phase === "error"
                ? 0.85
                : 1;
        const visible = entry?.visible ?? false;
        if (entry && visible && targetOpacity > 0) {
          el.style.transform = `translate3d(${entry.x}px, ${entry.y}px, 0) translate(-50%, -120%)`;
          el.style.opacity = String(targetOpacity);
        } else {
          el.style.opacity = "0";
        }
      }
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [labelRegistry]);

  return (
    <div className="pointer-events-none absolute inset-0 overflow-hidden">
      {renderAgents.map((agent) => (
        <div
          key={agent.codename}
          ref={(el) => {
            if (el) nodes.current.set(agent.codename, el);
            else nodes.current.delete(agent.codename);
          }}
          className="absolute left-0 top-0 whitespace-nowrap text-[12px] font-medium uppercase tracking-[0.18em]"
          style={{
            color: agent.palette.soft,
            textShadow: `0 0 8px ${agent.palette.core}`,
            opacity: 0,
            transition: "opacity 300ms ease",
            willChange: "transform, opacity",
          }}
        >
          {agent.label}
        </div>
      ))}
    </div>
  );
}
