import { spring, type SpringConfig } from "remotion";

/**
 * Deterministic helpers for the 3D kit. Everything here is a pure function of its inputs:
 * no wall clock, no Math.random. Same frame in, same pixels out.
 */

/** mulberry32: tiny seeded PRNG. Returns a function yielding floats in [0, 1). */
export const mulberry32 = (seed: number) => {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
};

/** FNV-1a 32-bit hash: turns a stable string (asset path, element text) into a seed. */
export const hashSeed = (s: string) => {
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 0x01000193);
  }
  return h >>> 0;
};

export const clamp01 = (x: number) => (x < 0 ? 0 : x > 1 ? 1 : x);
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const easeOutCubic = (t: number) => 1 - Math.pow(1 - clamp01(t), 3);
export const easeInOutSine = (t: number) => -(Math.cos(Math.PI * clamp01(t)) - 1) / 2;
export const easeInCubic = (t: number) => Math.pow(clamp01(t), 3);
export const DEG = Math.PI / 180;

/**
 * A spring from 0 to 1 that SNAPS to exactly 1 once it is visually at rest, so anything driven by it
 * (rotation, depth) lands on an exact identity transform. Text that has to be read settles perfectly flat.
 */
export const settle = (frame: number, fps: number, config: Partial<SpringConfig> = {}, delay = 0) => {
  if (frame < delay) return 0;
  const v = spring({ frame: frame - delay, fps, config: { damping: 15, stiffness: 120, mass: 0.9, ...config } });
  return Math.abs(1 - v) < 0.0025 && frame - delay > 12 ? 1 : v;
};

/**
 * Camera distance at which one world unit equals one CSS pixel on the z = 0 plane for a viewport of
 * heightPx and a vertical field of view fovDeg. Lets the 3D layer be laid out in the same pixel space as the DOM.
 */
export const pxDistance = (heightPx: number, fovDeg: number) => heightPx / 2 / Math.tan((fovDeg * DEG) / 2);

/** Multiply an sRGB hex color's channels by f (f < 1 darkens). Used for extrusion side colors. */
export const shade = (hex: string, f: number) => {
  const n = parseInt(hex.replace("#", "").slice(0, 6), 16);
  const ch = (s: number) => Math.max(0, Math.min(255, Math.round(((n >> s) & 255) * f)));
  return `#${[16, 8, 0].map((s) => ch(s).toString(16).padStart(2, "0")).join("")}`;
};

/** Linear mix of two sRGB hex colors. */
export const mixHex = (a: string, b: string, t: number) => {
  const pa = parseInt(a.replace("#", "").slice(0, 6), 16);
  const pb = parseInt(b.replace("#", "").slice(0, 6), 16);
  const c = (s: number) => Math.round(lerp((pa >> s) & 255, (pb >> s) & 255, clamp01(t)));
  return `#${[16, 8, 0].map((s) => c(s).toString(16).padStart(2, "0")).join("")}`;
};
