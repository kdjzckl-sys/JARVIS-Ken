"use client";

import { Canvas, useFrame, useThree } from "@react-three/fiber";
import { Bloom, EffectComposer } from "@react-three/postprocessing";
import { useEffect, useMemo, useRef, useState } from "react";
import type { MutableRefObject } from "react";
import * as THREE from "three";
import { LineSegments2 } from "three/examples/jsm/lines/LineSegments2.js";
import { LineSegmentsGeometry } from "three/examples/jsm/lines/LineSegmentsGeometry.js";
import { LineMaterial } from "three/examples/jsm/lines/LineMaterial.js";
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
const CAMERA_Z = 252; // pulled back so the widened agent ring clears JARVIS yet keeps top/bottom orbs in frame (Y is capped ~90 in useAgentScene)
const LABEL_Y_OFFSET = 13; // world-units above the orb centre for the label
const HEADER_GUARD_PX = 64; // top band owned by the z-20 <Header>; labels above this get flipped below their orb
const LINE_WIDTH_PX = 2.4; // dendrite stroke width in pixels (LineSegments2 fat lines)
const GLOBAL_PACKET_CAP = 12;
// JARVIS sits at the scene origin; dendrites reach in to it.
const JARVIS_KEY = "__jarvis__";
const JARVIS_POS = new THREE.Vector3(0, 0, 0);

// `y` is the lifted anchor (orb centre raised by LABEL_Y_OFFSET) used for the
// default above-the-orb placement; `oy` is the orb centre itself, used to flip
// the label below the orb when the above placement would collide with the
// header (the top-of-ring orbs — see AgentLabels).
type LabelEntry = { x: number; y: number; oy: number; visible: boolean };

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

// Per-vertex brightness by phase. The WHOLE web stays clearly visible at rest
// (every tendril readable, not dimmed away), and a WORKING tendril fires
// brighter + pulses at ~0.5s (matching the orb fire-up) so the path to the
// active agent stands out on top of the always-on mesh. Clamped so additive
// bloom doesn't blow out.
const WORK_PULSE_HZ = 2;
function edgeBrightness(
  phase: AgentPhase | undefined,
  t: number,
  reducedMotion: boolean,
): number {
  switch (phase) {
    case "working":
      return reducedMotion
        ? 1.7
        : 1.25 + 0.55 * (0.5 + 0.5 * Math.sin(t * WORK_PULSE_HZ * 2 * Math.PI));
    case "spawning":
    case "connecting":
      return 0.5;
    case "error":
      return reducedMotion ? 0.5 : 0.45 + 0.25 * Math.sin(t * 20);
    default:
      return 0.12; // idle / at rest — web nearly vanishes, leaving a clean orb + ring; working tendrils pop hard above this
  }
}

// Resting tendrils desaturate toward this cool HUD blue so the at-rest web reads
// as one cohesive filament field, not 16 clashing brand colors. A working agent
// snaps back to its own hue (mix factor 0) so the active path stands out.
const REST_BLUE: [number, number, number] = (() => {
  const c = new THREE.Color("#2f6ea5");
  return [c.r, c.g, c.b];
})();

function restMix(phase: AgentPhase | undefined): number {
  if (phase === "working") return 0; // full brand color when active
  if (phase === "error" || phase === "connecting" || phase === "spawning") return 0.35;
  return 0.62; // idle — mostly unified blue, a hint of the agent's color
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
 * single clean tendril in to the central orb — a smooth, gently bowed filament
 * (one consistent arc, not random jitter), no side branches. Topology is
 * generated once (seeded) in a local orb→JARVIS frame; each frame the world
 * positions are rebuilt from the live orb centres (so the tendrils track the
 * scattered orbs), coloured as a gradient from the orb's colour into JARVIS
 * blue. A tendril lights up and pulses when its orb works.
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
    const M = 10; // main-filament segments (more = smoother arc)
    for (let i = 0; i < n; i++) {
      const a = AGENT_CODENAMES[i];
      const b = JARVIS_KEY;
      const push = (u: number, v: number) =>
        out.push({ a, b, u, v, phase: rng() * Math.PI * 2 });

      // Smooth main filament: a single gentle bow to one side (consistent per
      // orb, no per-node jitter), anchored exactly on both ends (v=0 at u=0,1).
      const dir = rng() < 0.5 ? 1 : -1;
      const amp = 0.05 + rng() * 0.03; // subtle, clean curvature
      const vAt = (u: number) => dir * amp * Math.sin(Math.PI * u);
      const main: { u: number; v: number }[] = [];
      for (let k = 0; k <= M; k++) {
        const u = k / M;
        main.push({ u, v: vAt(u) });
      }
      for (let k = 0; k < M; k++) {
        push(main[k].u, main[k].v);
        push(main[k + 1].u, main[k + 1].v);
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

  // Fat lines: LineSegments2 gives true pixel-width strokes (plain THREE.Line
  // ignores linewidth on Windows/ANGLE — clamped to 1px). Positions/colours live
  // in the geometry's interleaved instance buffers; we write into those arrays in
  // place each frame (no per-frame allocation), same as the old BufferGeometry.
  const positions = useMemo(() => new Float32Array(verts.length * 3), [verts]);
  const colors = useMemo(() => new Float32Array(verts.length * 3), [verts]);
  const geometry = useMemo(() => {
    const g = new LineSegmentsGeometry();
    g.setPositions(positions); // copies into instanceStart/instanceEnd buffer
    g.setColors(colors); // copies into instanceColorStart/End buffer
    return g;
  }, [positions, colors]);
  const material = useMemo(
    () =>
      new LineMaterial({
        vertexColors: true,
        transparent: true,
        opacity: 1.0,
        linewidth: LINE_WIDTH_PX, // in pixels (worldUnits:false)
        worldUnits: false,
        depthWrite: false,
        blending: THREE.AdditiveBlending,
      }),
    [],
  );
  const segments = useMemo(() => {
    const s = new LineSegments2(geometry, material);
    s.frustumCulled = false;
    return s;
  }, [geometry, material]);

  // The interleaved instance buffers backing position/colour (one buffer each;
  // instanceStart + instanceEnd share it, layout [sx,sy,sz, ex,ey,ez] per seg —
  // identical to our pair-ordered verts, so the per-vert index `i*3` still maps).
  const posBuf = (geometry.attributes.instanceStart as THREE.InterleavedBufferAttribute).data;
  const colBuf = (geometry.attributes.instanceColorStart as THREE.InterleavedBufferAttribute).data;
  const posArr = posBuf.array as Float32Array;
  const colArr = colBuf.array as Float32Array;

  useFrame(({ clock, size }) => {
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
      // No time-based wiggle: the dendrite shape is static (the bow comes from
      // the baked dv.v offsets). With orb sway also off, the whole mesh holds
      // dead still — only brightness/colour animate per frame.
      const off = len * dv.v;
      posArr[o] = pa.x + dx * u + px * off;
      posArr[o + 1] = pa.y + dy * u + py * off;
      posArr[o + 2] = pa.z + dz * u;

      const ba = edgeBrightness(phases[dv.a], t, reducedMotion);
      // The JARVIS end of a tendril normally sits faint, but lifts toward full
      // when its agent is working — so the path lights up along its whole length
      // into the central orb, not just at the orb end.
      const bb =
        dv.b === JARVIS_KEY
          ? 0.4 + 0.6 * Math.max(0, Math.min(1, ba - 0.4))
          : edgeBrightness(phases[dv.b], t, reducedMotion);
      const br = ba * (1 - u) + bb * u;
      // Colour: the agent's own hue, but desaturated toward a unified HUD blue
      // while at rest (restMix) so the idle web is calm rather than a rainbow.
      // Brightness still fades toward the hub.
      const km = restMix(phases[dv.a]);
      const ra = agentRGB[dv.a];
      const cr = ra[0] * (1 - km) + REST_BLUE[0] * km;
      const cg = ra[1] * (1 - km) + REST_BLUE[1] * km;
      const cb = ra[2] * (1 - km) + REST_BLUE[2] * km;
      colArr[o] = cr * br;
      colArr[o + 1] = cg * br;
      colArr[o + 2] = cb * br;
    }
    posBuf.needsUpdate = true;
    colBuf.needsUpdate = true;
    // Pixel linewidth needs the viewport resolution; keep it in sync (cheap).
    material.resolution.set(size.width, size.height);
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
      // Lifted anchor (orb centre + headroom) → default above-orb label slot.
      v.copy(pos);
      v.y += LABEL_Y_OFFSET;
      v.project(camera);
      const x = (v.x * 0.5 + 0.5) * size.width;
      const y = (-v.y * 0.5 + 0.5) * size.height;
      // Orb centre (no lift) → used to flip the label below the orb when the
      // above slot would land under the header.
      v.copy(pos);
      v.project(camera);
      const oy = (-v.y * 0.5 + 0.5) * size.height;
      labelRegistry.current[code] = { x, y, oy, visible: v.z < 1 };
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
      const vw = window.innerWidth;
      for (const agent of agentsRef.current) {
        const el = nodes.current.get(agent.codename);
        if (!el) continue;
        const entry = labelRegistry.current[agent.codename];
        // Resting names sit quiet (so 16 labels don't shout); a working /
        // erroring / connecting agent's name lifts to full. Spawn / shutdown
        // transitions hide it entirely.
        const targetOpacity =
          agent.phase === "spawning" || agent.phase === "shutting_down"
            ? 0
            : agent.phase === "working" ||
                agent.phase === "error" ||
                agent.phase === "connecting"
              ? 1
              : 0.42;
        const visible = entry?.visible ?? false;
        if (entry && visible && targetOpacity > 0) {
          // Clamp the centred label so an outer-ring orb's name can't slide off
          // the left/right edge — keeps every name fully on-screen.
          const half = el.offsetWidth / 2 + 8;
          const cx = Math.max(half, Math.min(vw - half, entry.x));
          // Default: label sits ABOVE the orb. For the top-of-ring orbs that
          // above-slot lands inside the z-20 header band (~52px) and gets
          // painted over — so if the label's top would clip the header guard,
          // flip it BELOW the orb (mirror the lift across the orb centre).
          const labelH = el.offsetHeight || 16;
          const aboveTop = entry.y - 1.2 * labelH;
          if (aboveTop < HEADER_GUARD_PX) {
            const belowAnchor = 2 * entry.oy - entry.y; // lift mirrored below orb
            el.style.transform = `translate3d(${cx}px, ${belowAnchor}px, 0) translate(-50%, 0%)`;
          } else {
            el.style.transform = `translate3d(${cx}px, ${entry.y}px, 0) translate(-50%, -120%)`;
          }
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
