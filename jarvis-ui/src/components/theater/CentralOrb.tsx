"use client";

import { MeshDistortMaterial, Sphere } from "@react-three/drei";
import { Canvas, useFrame } from "@react-three/fiber";
import { useMemo, useRef } from "react";
import type { MeshPhysicalMaterial } from "three";

export type OrbMode = "idle" | "listening" | "thinking" | "speaking" | "offline";

/**
 * Per-mode visual tuning. Each entry drives:
 *   distort  — peak surface deformation amplitude (0–1)
 *   speed    — distortion oscillation rate
 *   color    — base material color
 *   emissive — glow color (additive)
 *   pulse    — magnitude of size oscillation per second
 *   pulseHz  — oscillation frequency
 */
const MODES: Record<OrbMode, {
  distort: number;
  speed: number;
  color: string;
  emissive: string;
  pulse: number;
  pulseHz: number;
}> = {
  idle:      { distort: 0.18, speed: 0.6, color: "#3a7bff", emissive: "#74aaff", pulse: 0.02, pulseHz: 0.4 },
  listening: { distort: 0.42, speed: 2.0, color: "#74e6fb", emissive: "#a8f4ff", pulse: 0.08, pulseHz: 2.0 },
  thinking:  { distort: 0.55, speed: 2.6, color: "#9b6aff", emissive: "#c9a4ff", pulse: 0.05, pulseHz: 1.4 },
  speaking:  { distort: 0.50, speed: 1.6, color: "#74e6fb", emissive: "#e2f8ff", pulse: 0.10, pulseHz: 2.4 },
  offline:   { distort: 0.05, speed: 0.2, color: "#2a3040", emissive: "#1a1f30", pulse: 0.01, pulseHz: 0.2 },
};

function Orb({ mode }: { mode: OrbMode }) {
  const matRef = useRef<MeshPhysicalMaterial>(null);
  const groupRef = useRef<HTMLDivElement>(null);
  const meshRef = useRef<any>(null);
  const cfg = MODES[mode];

  useFrame(({ clock }) => {
    const t = clock.getElapsedTime();
    if (matRef.current) {
      const m = matRef.current as MeshPhysicalMaterial & {
        distort?: number;
        speed?: number;
      };
      m.distort = cfg.distort + Math.sin(t * cfg.speed) * 0.06;
      m.speed = cfg.speed;
    }
    if (meshRef.current) {
      const scale = 1 + Math.sin(t * cfg.pulseHz * 2 * Math.PI) * cfg.pulse;
      meshRef.current.scale.set(scale, scale, scale);
      meshRef.current.rotation.y = t * 0.15;
      meshRef.current.rotation.x = Math.sin(t * 0.2) * 0.1;
    }
  });

  return (
    <Sphere args={[1, 96, 96]} ref={meshRef}>
      <MeshDistortMaterial
        ref={matRef as any}
        color={cfg.color}
        emissive={cfg.emissive}
        emissiveIntensity={mode === "offline" ? 0.05 : 0.55}
        attach="material"
        distort={cfg.distort}
        speed={cfg.speed}
        roughness={0.18}
        metalness={0.4}
        clearcoat={0.8}
        clearcoatRoughness={0.25}
      />
    </Sphere>
  );
}

interface Props {
  mode: OrbMode;
  /** Diameter in vmin. Default 22vmin. */
  size?: number;
}

/**
 * The central JARVIS orb. Sits at the dead center of theater mode, behind
 * panels (z-0). State-driven for v1 — no live audio reactivity yet (Python
 * would need to publish output amplitude samples for that). Mode swap
 * smoothly transitions distortion + pulse + color.
 */
export function CentralOrb({ mode, size = 22 }: Props) {
  // Memoize the light setup so it doesn't churn on every status poll.
  const lights = useMemo(
    () => (
      <>
        <ambientLight intensity={0.25} />
        <directionalLight position={[5, 5, 5]} intensity={0.8} color="#ffffff" />
        <pointLight position={[-3, -2, -3]} intensity={0.4} color="#7bb8ff" />
      </>
    ),
    [],
  );

  return (
    <div
      aria-hidden
      className="pointer-events-none absolute"
      style={{
        width: `${size}vmin`,
        height: `${size}vmin`,
        left: "50%",
        top: "50%",
        transform: "translate(-50%, -50%)",
        zIndex: 0,
      }}
    >
      <Canvas
        camera={{ position: [0, 0, 2.6], fov: 45 }}
        dpr={[1, 2]}
        gl={{ antialias: true, alpha: true }}
        style={{ background: "transparent" }}
      >
        {lights}
        <Orb mode={mode} />
      </Canvas>
    </div>
  );
}
