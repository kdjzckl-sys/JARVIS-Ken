import React, { useEffect, useMemo } from "react";
import * as THREE from "three";
import { mulberry32, pxDistance } from "./util";
import { STAGE_FOV } from "./Stage";

/**
 * DepthField: the subtle 3D depth behind the channel. A perspective floor grid that recedes to a horizon and
 * scrolls toward the camera, plus a seeded field of soft particles at many depths that parallax as the camera
 * drifts. Tinted by the pass accent. Fog fades both into the background color, so nothing competes with text.
 * Deterministic: particle layout from a fixed seed, all motion from the frame number.
 */

/** Soft round sprite as a DataTexture (no canvas, no image fetch). */
export const softDot = (() => {
  let tex: THREE.DataTexture | null = null;
  return () => {
    if (tex) return tex;
    const n = 64;
    const data = new Uint8Array(n * n * 4);
    for (let y = 0; y < n; y++)
      for (let x = 0; x < n; x++) {
        const dx = (x + 0.5) / n - 0.5, dy = (y + 0.5) / n - 0.5;
        const r = Math.sqrt(dx * dx + dy * dy) * 2;
        const a = Math.max(0, 1 - r);
        const i = (y * n + x) * 4;
        data[i] = data[i + 1] = data[i + 2] = 255;
        data[i + 3] = Math.round(255 * a * a * (3 - 2 * a));
      }
    tex = new THREE.DataTexture(data, n, n, THREE.RGBAFormat);
    tex.needsUpdate = true;
    tex.magFilter = THREE.LinearFilter;
    tex.minFilter = THREE.LinearFilter;
    return tex;
  };
})();

export const DepthField: React.FC<{
  width: number;
  height: number;
  frame: number;
  accent: string;
  bg: string;
  seed?: number;
  count?: number;
}> = ({ width, height, frame, accent, bg, seed = 7, count = 240 }) => {
  const D = pxDistance(height, STAGE_FOV);
  const cell = Math.max(width, height) / 9;

  const points = useMemo(() => {
    const rnd = mulberry32(seed);
    const pos = new Float32Array(count * 3);
    for (let i = 0; i < count; i++) {
      const z = -D * 2.6 + rnd() * D * 2.9; // from far behind the panels to a little in front of them
      const spread = (D - z) / D; // wider at depth so the field fills the frustum
      pos[i * 3] = (rnd() - 0.5) * width * 1.15 * spread;
      pos[i * 3 + 1] = (rnd() - 0.5) * height * 1.1 * spread;
      pos[i * 3 + 2] = z;
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    return g;
  }, [seed, count, width, height, D]);

  const grid = useMemo(() => {
    const span = Math.max(width, height) * 5;
    const depth = D * 3.4;
    const v: number[] = [];
    for (let x = -span / 2; x <= span / 2 + 0.1; x += cell) v.push(x, 0, cell, x, 0, -depth);
    for (let z = cell; z >= -depth; z -= cell) v.push(-span / 2, 0, z, span / 2, 0, z);
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(v, 3));
    return g;
  }, [width, height, D, cell]);
  useEffect(() => () => points.dispose(), [points]);
  useEffect(() => () => grid.dispose(), [grid]);

  // slow, frame-driven drift: the grid scrolls toward the camera, the particle field breathes sideways
  const scroll = ((frame * cell) / 150) % cell;
  const swayX = Math.sin(frame / 210) * width * 0.04;
  const swayY = Math.cos(frame / 290) * height * 0.012;
  const floorY = -height * 0.5;
  return (
    <>
      {/* declarative: attached during the commit, before @remotion/three draws the frame */}
      <fog attach="fog" args={[bg, D * 0.9, D * 3.3]} />
      <group position={[swayX * 0.4, 0, 0]}>
        <lineSegments geometry={grid} position={[0, floorY, scroll]}>
          <lineBasicMaterial color={accent} transparent opacity={0.22} fog />
        </lineSegments>
        <lineSegments geometry={grid} position={[0, -floorY, scroll]} rotation={[0, 0, 0]}>
          <lineBasicMaterial color={accent} transparent opacity={0.08} fog />
        </lineSegments>
      </group>
      <points geometry={points} position={[swayX, swayY, 0]}>
        <pointsMaterial
          map={softDot()}
          color={accent}
          size={Math.max(width, height) / 160}
          sizeAttenuation
          transparent
          opacity={0.75}
          depthWrite={false}
          blending={THREE.AdditiveBlending}
          fog
        />
      </points>
    </>
  );
};
