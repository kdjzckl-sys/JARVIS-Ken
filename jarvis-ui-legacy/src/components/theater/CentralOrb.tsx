"use client";

import { Canvas, useFrame } from "@react-three/fiber";
import { useMemo, useRef } from "react";
import * as THREE from "three";

export type OrbMode = "idle" | "listening" | "thinking" | "speaking" | "offline";

/**
 * Particle-sphere central orb. ~7000 points distributed on a sphere via
 * Fibonacci spiral, displaced by a noise field in the vertex shader, rendered
 * as additive-blended soft dots over a transparent canvas so the HUD rings
 * show through.
 *
 * Aesthetic: deep blue / cyan particle cloud that breathes.
 */
const MODES: Record<OrbMode, {
  distort: number;
  speed: number;
  color: string;
  pulse: number;
  pulseHz: number;
}> = {
  idle:      { distort: 0.16, speed: 0.30, color: "#5cb8ff", pulse: 0.03, pulseHz: 0.4 },
  listening: { distort: 0.30, speed: 1.20, color: "#74e6fb", pulse: 0.10, pulseHz: 2.0 },
  thinking:  { distort: 0.42, speed: 1.60, color: "#a07cff", pulse: 0.06, pulseHz: 1.4 },
  speaking:  { distort: 0.38, speed: 1.00, color: "#7ce8ff", pulse: 0.12, pulseHz: 2.4 },
  offline:   { distort: 0.05, speed: 0.10, color: "#3a4050", pulse: 0.01, pulseHz: 0.2 },
};

const PARTICLE_COUNT = 7000;
const SPHERE_RADIUS = 1.0;

function generateSpherePositions(count: number, radius: number): Float32Array {
  const positions = new Float32Array(count * 3);
  const phi = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < count; i++) {
    const y = 1 - (i / (count - 1)) * 2;
    const r = Math.sqrt(Math.max(0, 1 - y * y));
    const theta = phi * i;
    positions[i * 3]     = Math.cos(theta) * r * radius;
    positions[i * 3 + 1] = y * radius;
    positions[i * 3 + 2] = Math.sin(theta) * r * radius;
  }
  return positions;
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
  varying float vAlpha;

  ${NOISE_GLSL}

  void main() {
    vec3 dir = normalize(position);
    float n = vnoise(position * 2.4 + uTime * uSpeed);
    float ampPush = 1.0 + uAmplitude * 0.30;
    vec3 displaced = position + dir * (n - 0.5) * 2.0 * uDistort * ampPush;
    displaced *= uScale;
    vec4 mvPos = modelViewMatrix * vec4(displaced, 1.0);
    gl_Position = projectionMatrix * mvPos;
    gl_PointSize = uPointSize * (1.0 + n * 0.8) * (200.0 / max(-mvPos.z, 0.0001));
    vAlpha = 0.45 + n * 0.55;
  }
`;

const FRAGMENT_SHADER = /* glsl */ `
  uniform vec3 uColor;
  varying float vAlpha;
  void main() {
    vec2 uv = gl_PointCoord - 0.5;
    float dist = length(uv);
    if (dist > 0.5) discard;
    float falloff = 1.0 - smoothstep(0.0, 0.5, dist);
    gl_FragColor = vec4(uColor * (1.0 + falloff * 0.6), vAlpha * falloff);
  }
`;

function ParticleOrb({ mode, amplitude }: { mode: OrbMode; amplitude: number }) {
  const cfg = MODES[mode];

  // Refs so useFrame always reads fresh values across mode flips.
  const cfgRef = useRef(cfg);
  cfgRef.current = cfg;
  const ampTarget = useRef(amplitude);
  ampTarget.current = amplitude;

  const geometry = useMemo(() => {
    const g = new THREE.BufferGeometry();
    const positions = generateSpherePositions(PARTICLE_COUNT, SPHERE_RADIUS);
    g.setAttribute("position", new THREE.BufferAttribute(positions, 3));
    return g;
  }, []);

  // Initial uniforms are placeholders — useFrame overwrites every mode-driven
  // value on the next paint. Keeping them mode-independent here means the
  // useMemo can honestly take no deps without an eslint suppression.
  const material = useMemo(() => {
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
        uPointSize: { value: 5.0 },
        uColor: { value: new THREE.Color(0x000000) },
        uAmplitude: { value: 0 },
      },
    });
  }, []);

  const groupRef = useRef<THREE.Group>(null);
  const smoothedAmp = useRef(0);

  useFrame(({ clock }, delta) => {
    const cfg = cfgRef.current;
    const t = clock.getElapsedTime();
    const u = material.uniforms;

    const target = ampTarget.current;
    const k = smoothedAmp.current < target
      ? 1 - Math.exp(-delta / 0.08)
      : 1 - Math.exp(-delta / 0.25);
    smoothedAmp.current += (target - smoothedAmp.current) * k;
    const a = smoothedAmp.current;

    u.uTime.value = t;
    u.uDistort.value = cfg.distort + Math.sin(t * cfg.pulseHz * 0.6) * 0.04 + a * 0.18;
    u.uSpeed.value = cfg.speed * (1 + a * 0.35);
    u.uScale.value = 1.0
      + Math.sin(t * cfg.pulseHz * 2.0 * Math.PI) * cfg.pulse
      + a * 0.18;
    u.uAmplitude.value = a;
    (u.uColor.value as THREE.Color).set(cfg.color);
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

interface Props {
  mode: OrbMode;
  /** Diameter in vmin. Default 38vmin. */
  size?: number;
  /** Live audio amplitude in [0, 1]. Drives radial particle displacement. */
  amplitude?: number;
}

export function CentralOrb({ mode, size = 38, amplitude = 0 }: Props) {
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
        camera={{ position: [0, 0, 3], fov: 45 }}
        dpr={[1, 2]}
        gl={{ antialias: true, alpha: true, premultipliedAlpha: false }}
        onCreated={({ gl }) => {
          gl.setClearColor(0x000000, 0);
        }}
        style={{ background: "transparent" }}
      >
        <ParticleOrb mode={mode} amplitude={amplitude} />
      </Canvas>
    </div>
  );
}
