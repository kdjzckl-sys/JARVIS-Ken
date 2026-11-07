import React, { useEffect, useMemo, useState } from "react";
import * as THREE from "three";
import { Img, cancelRender, continueRender, delayRender, staticFile, useVideoConfig } from "remotion";
import { Stage, StudioLights, type CameraPose } from "./Stage";
import { Text3D } from "./Text3D";
import { sizeForCap, wrapText } from "./font";
import { softDot } from "./DepthField";
import { DEG, clamp01, easeInOutSine, easeOutCubic, hashSeed, lerp, mulberry32, pxDistance, settle } from "./util";
import { STAGE_FOV } from "./Stage";

/**
 * 3D for the Nap Time Network reels (NapReel.tsx), on the free path.
 *
 * Stills are single FLUX images with no depth information, so this is MULTI-PLANE parallax, not a depth-displaced
 * "3D photo": a blurred far backdrop (DOM), the still as a physical slab with thickness and a soft shadow (WebGL),
 * and seeded light motes in front of it (WebGL). The camera orbits, dollies and trucks around the slab per the
 * beat's camera move, so the three planes slide against each other. The characters themselves do not move.
 * The slab stays inside the still's 2D footprint, so the top text and the burned-in captions keep their bands.
 */

type Move = { yaw: [number, number]; pitch: [number, number]; dolly: [number, number]; truck: [number, number]; zoom: [number, number]; pan: [number, number, number, number]; wobble?: boolean };
// zoom/pan = Ken-Burns inside the slab (UV); yaw/pitch/dolly/truck = the 3D camera around it
const MOVES: Record<string, Move> = {
  static_medium: { yaw: [-8, 8], pitch: [3, -2], dolly: [1.0, 0.975], truck: [0, 0], zoom: [1.02, 1.05], pan: [0, 0, 0, 0] },
  close_up: { yaw: [7, -5], pitch: [-5, 1], dolly: [0.985, 0.95], truck: [0, 0], zoom: [1.1, 1.16], pan: [0, 0, 0, -0.01] },
  two_shot: { yaw: [-12, 12], pitch: [2, 2], dolly: [1.0, 0.98], truck: [-0.012, 0.012], zoom: [1.0, 1.04], pan: [-0.01, 0.01, 0, 0] },
  slow_push_in: { yaw: [-6, 4], pitch: [4, 0], dolly: [1.0, 0.91], truck: [0, 0], zoom: [1.03, 1.12], pan: [0, 0, 0, 0] },
  slow_pull_out: { yaw: [5, -5], pitch: [0, 4], dolly: [0.91, 1.0], truck: [0, 0], zoom: [1.12, 1.03], pan: [0, 0, 0, 0] },
  over_shoulder: { yaw: [-15, -7], pitch: [2, 1], dolly: [0.99, 0.965], truck: [-0.012, -0.004], zoom: [1.03, 1.08], pan: [-0.012, 0.012, 0, 0] },
  wide_establishing: { yaw: [8, -4], pitch: [10, 1], dolly: [1.03, 1.0], truck: [0.01, -0.01], zoom: [1.0, 1.05], pan: [0.012, -0.012, 0, 0] },
  handheld_interview: { yaw: [-4, 4], pitch: [1, 1], dolly: [0.99, 0.975], truck: [0, 0], zoom: [1.05, 1.08], pan: [0.004, -0.004, 0.003, -0.003], wobble: true },
  insert_object: { yaw: [4, -4], pitch: [-6, 0], dolly: [0.97, 0.9], truck: [0, 0], zoom: [1.1, 1.18], pan: [0, 0, 0, 0] },
};

/** Soft-edged rectangle alpha, for the slab's contact shadow. */
const softRect = (() => {
  let tex: THREE.DataTexture | null = null;
  return () => {
    if (tex) return tex;
    const n = 96, edge = 0.16;
    const data = new Uint8Array(n * n * 4);
    for (let y = 0; y < n; y++)
      for (let x = 0; x < n; x++) {
        const u = (x + 0.5) / n, v = (y + 0.5) / n;
        const d = Math.min(u, v, 1 - u, 1 - v);
        const a = clamp01(d / edge);
        const i = (y * n + x) * 4;
        data[i] = data[i + 1] = data[i + 2] = 0;
        data[i + 3] = Math.round(255 * a * a * (3 - 2 * a));
      }
    tex = new THREE.DataTexture(data, n, n, THREE.RGBAFormat);
    tex.needsUpdate = true;
    tex.magFilter = THREE.LinearFilter;
    tex.minFilter = THREE.LinearFilter;
    return tex;
  };
})();

/** Load an image as a texture and hold the frame until the WebGL layer has drawn it once. */
const usePhotoTexture = (src: string) => {
  const [handle] = useState(() => delayRender(`3D still texture ${src}`));
  const [tex, setTex] = useState<THREE.Texture | null>(null);
  useEffect(() => {
    let alive = true;
    new THREE.TextureLoader().load(
      staticFile(src),
      (t) => {
        if (!alive) return;
        t.colorSpace = THREE.SRGBColorSpace;
        t.anisotropy = 4;
        t.generateMipmaps = true;
        t.minFilter = THREE.LinearMipmapLinearFilter;
        setTex(t);
      },
      undefined,
      (e) => cancelRender(e instanceof Error ? e : new Error(`3D still texture failed: ${src}`)),
    );
    return () => {
      alive = false;
    };
  }, [src]);
  useEffect(() => () => tex?.dispose(), [tex]);
  // released from the Stage's onCreated, i.e. after the first GL frame WITH the texture has been drawn
  return { tex, release: () => continueRender(handle) };
};

const Motes: React.FC<{ seed: number; W: number; H: number; f: number; D: number; color: string; count?: number }> = ({ seed, W, H, f, D, color, count = 34 }) => {
  const geo = useMemo(() => {
    const rnd = mulberry32(seed);
    const pos: number[] = [];
    let guard = 0;
    while (pos.length < count * 3 && guard++ < count * 20) {
      const z = D * (0.12 + rnd() * 0.45);
      const scale = (D - z) / D; // frustum half-size shrinks toward the camera
      const x = (rnd() - 0.5) * W * scale * 1.1;
      const y = (rnd() - 0.5) * H * scale * 1.05;
      // keep the middle of the frame (faces) clear
      if (Math.abs(x / scale) < W * 0.3 && Math.abs(y / scale) < H * 0.2) continue;
      pos.push(x, y, z);
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    return g;
  }, [seed, W, H, D, count]);
  useEffect(() => () => geo.dispose(), [geo]);
  return (
    <points geometry={geo} position={[Math.sin(f / 37 + seed) * W * 0.01, Math.sin(f / 53) * H * 0.006 + f * 0.25, 0]}>
      <pointsMaterial map={softDot()} color={color} size={Math.max(W, H) / 50} sizeAttenuation transparent opacity={0.5} depthWrite={false} blending={THREE.AdditiveBlending} toneMapped={false} />
    </points>
  );
};

export const PhotoBeat3D: React.FC<{ src: string; W: number; H: number; f: number; frames: number; camera: string }> = ({ src, W, H, f, frames, camera }) => {
  const { fps } = useVideoConfig();
  const { tex, release } = usePhotoTexture(src);
  const wide = W > H;
  const lift = wide ? 0 : 90; // portrait: the still sits 90 px above center, as in the 2D layout
  const Hc = H + 2 * lift;
  const side = (wide ? H : W) * 0.92;
  const m = MOVES[camera] ?? MOVES.static_medium;
  const t = easeInOutSine(frames > 1 ? f / (frames - 1) : 0);
  const e = easeOutCubic(f / 7); // quick settle on the cut
  let yaw = lerp(m.yaw[0], m.yaw[1], t) + (1 - e) * 5;
  let pitch = lerp(m.pitch[0], m.pitch[1], t);
  let roll = 0;
  if (m.wobble) {
    yaw += Math.sin(f * 0.21) * 0.9 + Math.sin(f * 0.53) * 0.35;
    pitch += Math.cos(f * 0.17) * 0.6;
    roll = Math.sin(f * 0.11) * 0.35;
  }
  const dolly = lerp(m.dolly[0], m.dolly[1], t) + (1 - e) * 0.06;
  const truck = lerp(m.truck[0], m.truck[1], t) * W;
  const pose: CameraPose = { yaw, pitch, roll, dolly, x: truck };
  const zoom = lerp(m.zoom[0], m.zoom[1], t) * lerp(1.03, 1, e);
  if (tex) {
    const r = 1 / zoom, room = (1 - r) / 2;
    tex.repeat.set(r, r);
    tex.offset.set(room + Math.max(-room, Math.min(room, lerp(m.pan[0], m.pan[1], t))), room + Math.max(-room, Math.min(room, lerp(m.pan[2], m.pan[3], t))));
  }
  const mats = useMemo(() => {
    if (!tex) return null;
    const edge = new THREE.MeshStandardMaterial({ color: "#f3e6d4", roughness: 0.55, metalness: 0.05 });
    return [edge, edge, edge, edge, new THREE.MeshBasicMaterial({ map: tex, toneMapped: false }), edge];
  }, [tex]);
  useEffect(() => () => mats?.forEach((x) => x.dispose()), [mats]);
  const seed = hashSeed(src);
  const bx = -Math.sin(yaw * DEG) * W * 0.05 - truck * 0.25;
  const by = Math.sin(pitch * DEG) * H * 0.03;
  return (
    <>
      <div style={{ position: "absolute", inset: 0, overflow: "hidden", background: "#0b0814" }}>
        <Img
          src={staticFile(src)}
          style={{
            position: "absolute", left: "50%", top: "50%", height: Math.max(W, H) * 1.3, width: Math.max(W, H) * 1.3,
            transform: `translate(calc(-50% + ${bx}px), calc(-50% + ${by}px)) scale(${1 + (1 - dolly) * 0.35})`,
            objectFit: "cover", filter: "blur(38px) brightness(0.5) saturate(1.2)",
          }}
        />
      </div>
      {tex && mats ? (
        <Stage width={W} height={Hc} pose={pose} style={{ top: -2 * lift }} onCreated={release}>
          <StudioLights intensity={0.9} />
          <mesh position={[0, -side * 0.035, -side * 0.09]} scale={[side * 1.2, side * 1.2, 1]}>
            <planeGeometry args={[1, 1]} />
            <meshBasicMaterial map={softRect()} transparent opacity={0.75} depthWrite={false} toneMapped={false} />
          </mesh>
          <mesh material={mats}>
            <boxGeometry args={[side, side, side * 0.05]} />
          </mesh>
          <Motes seed={seed} W={W} H={Hc} f={f} D={pxDistance(Hc, STAGE_FOV)} color="#fff1d0" />
        </Stage>
      ) : null}
    </>
  );
};

/* ---------------- card beat: extruded title over floating toy shapes, camera settles on axis ---------------- */
const PASTEL = ["#ff9ecf", "#8fd3ff", "#ffd84a", "#b8a6ff", "#9df2c8"];

const Toys: React.FC<{ seed: number; W: number; H: number; f: number; D: number; clearH: number; cy: number }> = ({ seed, W, H, f, D, clearH, cy }) => {
  const items = useMemo(() => {
    const rnd = mulberry32(seed);
    const out: { kind: number; x: number; y: number; z: number; s: number; color: string; ph: number; spin: number }[] = [];
    let guard = 0;
    while (out.length < 16 && guard++ < 400) {
      const z = -D * 0.7 + rnd() * D * 0.75;
      const scale = (D - z) / D;
      const x = (rnd() - 0.5) * W * 1.05 * scale;
      const y = (rnd() - 0.5) * H * 0.95 * scale;
      if (Math.abs(y / scale - cy) < clearH / 2 + H * 0.05 && Math.abs(x / scale) < W * 0.48) continue; // keep the title band clear
      out.push({ kind: Math.floor(rnd() * 3), x, y, z, s: (34 + rnd() * 70) * (W / 1080), color: PASTEL[Math.floor(rnd() * PASTEL.length)], ph: rnd() * 6.28, spin: 0.5 + rnd() });
    }
    return out;
  }, [seed, W, H, D, clearH, cy]);
  const geos = useMemo(() => [new THREE.SphereGeometry(1, 28, 18), new THREE.TorusGeometry(0.8, 0.32, 16, 40), new THREE.OctahedronGeometry(1.1, 0)], []);
  useEffect(() => () => geos.forEach((g) => g.dispose()), [geos]);
  return (
    <>
      {items.map((it, i) => (
        <mesh
          key={i}
          geometry={geos[it.kind]}
          position={[it.x, it.y + Math.sin(f / 22 + it.ph) * 16, it.z]}
          rotation={[f * 0.012 * it.spin + it.ph, f * 0.017 * it.spin, 0]}
          scale={it.s}
        >
          <meshStandardMaterial color={it.color} roughness={0.35} metalness={0.05} />
        </mesh>
      ))}
    </>
  );
};

export const CardBeat3D: React.FC<{ text: string; W: number; H: number; f: number; frames: number }> = ({ text, W, H, f, frames }) => {
  const { fps } = useVideoConfig();
  const wide = W > H;
  const cap = wide ? 66 : 92;
  // " - " separates series and episode ("DIAPER & CO. - EPISODE 1: ..."): it is a hard line break, so no line starts with a dash
  const L = useMemo(() => {
    const segs = text.toUpperCase().split(/\s+[-–—]\s+/).filter(Boolean);
    const maxW = W * (wide ? 0.7 : 0.84);
    const parts = segs.map((s) => wrapText(s, cap, maxW, 5));
    const capUsed = Math.min(...parts.map((p) => p.cap));
    const fit = parts.map((p, i) => (p.cap === capUsed ? p : wrapText(segs[i], capUsed, maxW, 5, capUsed)));
    return { lines: fit.flatMap((p) => p.lines), size: fit[0]?.size ?? sizeForCap(cap), cap: capUsed };
  }, [text, cap, W, wide]);
  const gap = (L.cap / 0.7) * 1.12;
  const blockH = (L.lines.length - 1) * gap + L.cap;
  const cyTop = H * (wide ? 0.47 : 0.42);
  const cy = H / 2 - cyTop;
  const p = settle(f, fps, { damping: 16, stiffness: 60, mass: 1 });
  const out = clamp01((f - (frames - 8)) / 8);
  const pose: CameraPose = { dolly: (1 + (1 - p) * 0.5) * (1 - 0.2 * out), yaw: (1 - p) * -20 + Math.sin(f / 40) * 1.2 * p, pitch: (1 - p) * 8 };
  const D = pxDistance(H, STAGE_FOV);
  return (
    <>
      <div style={{ position: "absolute", inset: 0, background: "linear-gradient(160deg,#2c1f48,#0b0814)" }} />
      <Stage width={W} height={H} pose={pose}>
        <StudioLights tint="#ffd84a" />
        <Toys seed={hashSeed(text)} W={W} H={H} f={f} D={D} clearH={blockH} cy={cy} />
        <Text3D
          lines={L.lines} size={L.size} lineGap={gap} depth={L.cap * 0.55} face="#ffffff" side="#d99a12"
          position={[0, cy, 0]}
          xf={(i) => {
            const li = settle(f, fps, { damping: 12, stiffness: 120 }, 2 + 3 * i);
            return { y: (1 - li) * H * 0.18, z: (1 - li) * -600, rx: (1 - li) * -70 * DEG, opacity: clamp01(li * 1.8) };
          }}
        />
      </Stage>
    </>
  );
};
