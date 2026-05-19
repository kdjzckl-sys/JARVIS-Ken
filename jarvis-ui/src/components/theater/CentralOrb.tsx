"use client";

import { Canvas, useFrame } from "@react-three/fiber";
import { useMemo, useRef } from "react";
import * as THREE from "three";

export type OrbMode = "idle" | "listening" | "thinking" | "speaking" | "offline";

/**
 * Particle-sphere central orb. ~6000 points distributed on a sphere via
 * Fibonacci spiral (even spacing), displaced by a noise field in the
 * vertex shader, rendered as additive-blended soft dots.
 *
 * Mode-driven visual tuning — distort/speed/color/pulse vary per state.
 *
 * Aesthetic: deep blue / cyan particle cloud that breathes. References:
 * Kenneth's two reference images — particle wireframe sphere with subtle
 * radial displacement and additive glow.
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

/** Fibonacci-sphere point distribution — flat float array, [x,y,z,...]. */
function generateSpherePositions(count: number, radius: number): Float32Array {
  const positions = new Float32Array(count * 3);
  const phi = Math.PI * (3 - Math.sqrt(5));   // golden angle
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

// 3D value noise — small, fast, plenty good for surface displacement.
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
  uniform float uAmplitude;   // smoothed live audio amplitude in [0, 1]
  varying float vAlpha;

  ${NOISE_GLSL}

  void main() {
    vec3 dir = normalize(position);
    float n = vnoise(position * 2.4 + uTime * uSpeed);
    // Audio-reactive radial kick: louder voice => particles push outward.
    // 0 amp = the base noise displacement; high amp = ~+30% radial throw.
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

  // Mirror cfg + amplitude into refs so useFrame always reads the freshest
  // values regardless of R3F's callback-registration semantics. Without this,
  // mode changes propagate the prop but the useFrame closure can fire on
  // stale `cfg` for a beat, which manifests as "orb never updates."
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

  const material = useMemo(() => {
    return new THREE.ShaderMaterial({
      vertexShader: VERTEX_SHADER,
      fragmentShader: FRAGMENT_SHADER,
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
      uniforms: {
        uTime: { value: 0 },
        uDistort: { value: cfg.distort },
        uSpeed: { value: cfg.speed },
        uScale: { value: 1.0 },
        uPointSize: { value: 5.0 },
        uColor: { value: new THREE.Color(cfg.color) },
        uAmplitude: { value: 0 },
      },
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // Build Points ONCE. The previous version called `new THREE.Points(...)`
  // inline on every render, which forces R3F to unmount + remount the
  // primitive — eating the first frames after each mode change.
  const points = useMemo(
    () => new THREE.Points(geometry, material),
    [geometry, material],
  );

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

/**
 * TEMP DEBUG — isolates R3F prop-attachment vs imperative material.
 *   - LEFT cube: pre-built material via `material` prop (imperative path).
 *     Should always be RED.
 *   - RIGHT cube: JSX child `<meshBasicMaterial color="lime" />`.
 *     If R3F prop attachment works → GREEN. If broken → WHITE.
 */
function DebugCubes() {
  const redMat = useMemo(() => new THREE.MeshBasicMaterial({ color: 0xff0000 }), []);
  return (
    <>
      <mesh position={[-0.8, 0, 0]} material={redMat}>
        <boxGeometry args={[0.5, 0.5, 0.5]} />
      </mesh>
      <mesh position={[0.8, 0, 0]}>
        <boxGeometry args={[0.5, 0.5, 0.5]} />
        <meshBasicMaterial color="lime" />
      </mesh>
    </>
  );
}

interface Props {
  mode: OrbMode;
  /** Diameter in vmin. Default 38vmin. */
  size?: number;
  /**
   * Live audio amplitude in [0, 1]. Drives radial particle displacement and
   * speed-up in `listening` and `speaking` states. Pass 0 (or omit) to keep
   * the orb on its base motion only — useful for `thinking` / `idle` where
   * there is no audio to react to.
   *
   * The orb internally low-pass filters this value, so it's safe to pass raw
   * 15 Hz RMS samples without visible juddering.
   */
  amplitude?: number;
}

/**
 * Central JARVIS orb. Pure particle visual — no solid mesh. Transparent
 * canvas via gl.alpha=true + explicit clear color. Sits dead-center of the
 * viewport at z-0 alongside the satellite agent orbs.
 */
export function CentralOrb({ mode, size = 38, amplitude = 0 }: Props) {
  const cfg = MODES[mode];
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
      {/* TEMP DEBUG — visible color swatch + mode text proves prop drilling.
          If this changes color but the particles stay the same, the bug is
          in the WebGL render path, not the data flow. Remove after debugging. */}
      <div
        style={{
          position: "absolute",
          top: -40,
          left: "50%",
          transform: "translateX(-50%)",
          padding: "4px 10px",
          background: "rgba(0,0,0,0.85)",
          color: cfg.color,
          font: "12px monospace",
          border: `2px solid ${cfg.color}`,
          borderRadius: 4,
          whiteSpace: "nowrap",
          zIndex: 100,
        }}
      >
        ORB sees: {mode} · {cfg.color} · amp={amplitude.toFixed(3)}
      </div>
      <Canvas
        camera={{ position: [0, 0, 3], fov: 45 }}
        dpr={[1, 2]}
        gl={{ antialias: true, alpha: true, premultipliedAlpha: false }}
        onCreated={({ gl }) => {
          // Belt + suspenders: make absolutely sure the WebGL clear color
          // is transparent, regardless of any css/body styles around us.
          gl.setClearColor(0x000000, 0);
        }}
        style={{ background: "transparent" }}
      >
        {/* TEMP DEBUG — basic mesh with imperative material so R3F's prop
            attachment isn't in the path. If this cube is RED, R3F's
            JSX prop attachment is broken. If GREEN, JSX attachment works
            and the earlier white was a different bug. */}
        <DebugCubes />
        <ParticleOrb key={mode} mode={mode} amplitude={amplitude} />
      </Canvas>
    </div>
  );
}
