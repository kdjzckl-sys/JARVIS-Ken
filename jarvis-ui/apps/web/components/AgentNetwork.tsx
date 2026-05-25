"use client";

import { Canvas, useFrame, useThree } from "@react-three/fiber";
import { Bloom, EffectComposer } from "@react-three/postprocessing";
import { useEffect, useMemo, useRef, useState } from "react";
import type { MutableRefObject } from "react";
import * as THREE from "three";
import { AgentOrb } from "./AgentOrb";
import { ConnectionLine } from "./ConnectionLine";
import { useAgentScene, type RenderAgent } from "@/hooks/useAgentScene";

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
const CAMERA_Z = 160;
const LABEL_Y_OFFSET = 13; // world-units above the orb centre for the label
const GLOBAL_PACKET_CAP = 12;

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
            intensity={1.4}
            luminanceThreshold={0.2}
            luminanceSmoothing={0.4}
            mipmapBlur
          />
        </EffectComposer>
      </Canvas>

      <AgentLabels renderAgents={renderAgents} labelRegistry={labelRegistry} />
    </div>
  );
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
