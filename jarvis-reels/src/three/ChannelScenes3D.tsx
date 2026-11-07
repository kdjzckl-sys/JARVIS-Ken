import React, { useEffect, useMemo } from "react";
import * as THREE from "three";
import { Stage, StudioLights } from "./Stage";
import { Text3D } from "./Text3D";
import { wrapText } from "./font";
import { softDot } from "./DepthField";
import { DEG, clamp01, easeInCubic, settle, shade } from "./util";

/**
 * WebGL overlays for the AI Job Security channel (ChannelEpisode.tsx). Each renders into the overlay box
 * (the body area between the pass bar and the caption band), so a 3D layer can never sit on the captions.
 * Rule: motion happens on entrance, exit and camera moves. At rest the camera is on axis at the pixel-true
 * distance and every line has an identity transform, so the type reads flat and at its laid-out size.
 */
export type Box3D = { w: number; h: number; k: number; portrait: boolean; fps: number; text: string; muted: string };

type LayoutText = { lines: string[]; size: number; cap: number; gap: number; blockH: number };
const layout = (text: string, fontPx: number, maxWidth: number, maxLines: number, lead: number): LayoutText => {
  const r = wrapText(text, fontPx * 0.7, maxWidth, maxLines);
  const used = r.cap / 0.7;
  const gap = used * lead;
  return { lines: r.lines, size: r.size, cap: r.cap, gap, blockH: (r.lines.length - 1) * gap + r.cap };
};

/* ---------------- title card: extruded title, camera dolly + orbit that settles on axis ---------------- */
export const TitleCard3D: React.FC<{
  box: Box3D; f: number; span: number; title: string; subtitle?: string; bar: string; side: string;
}> = ({ box, f, span, title, subtitle, bar, side }) => {
  const { w, h, k, portrait, fps } = box;
  const fontPx = (portrait ? 84 : 92) * k;
  const L = useMemo(() => layout(title, fontPx, w - 120 * k, 4, 1.08), [title, fontPx, w, k]);
  const centerTop = subtitle ? h * 0.44 : h * 0.5;
  const p = settle(f, fps, { damping: 18, stiffness: 70, mass: 1 });
  const out = easeInCubic((f - (span - 9)) / 9);
  const hold = clamp01((f - 30) / Math.max(1, span - 30));
  const pose = {
    dolly: (1 + (1 - p) * 0.6) * (1 - 0.015 * hold) * (1 - 0.35 * out),
    yaw: (1 - p) * 24,
    pitch: (1 - p) * -9,
  };
  const barW = 260 * k * clamp01((f - 4) / 22);
  const top = centerTop - L.blockH / 2;
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: w, height: h }}>
      <Stage width={w} height={h} pose={pose}>
        <StudioLights tint={side} />
        <Text3D
          lines={L.lines} size={L.size} lineGap={L.gap} depth={L.cap * 0.42} face={box.text} side={side}
          position={[0, h / 2 - centerTop, 0]}
          xf={(i) => {
            const li = settle(f, fps, { damping: 14, stiffness: 110 }, 2 + 3 * i);
            return { z: (1 - li) * -460 * k, rx: (1 - li) * -52 * DEG, opacity: clamp01(li * 1.8) };
          }}
        />
      </Stage>
      <div style={{ position: "absolute", left: (w - barW) / 2, top: top - 40 * k, width: barW, height: 6 * k, background: bar, borderRadius: 4 * k }} />
      {subtitle ? (
        <div style={{ position: "absolute", left: 60 * k, right: 60 * k, top: centerTop + L.blockH / 2 + 0.22 * (L.cap / 0.7) + 22 * k, textAlign: "center", fontSize: 38 * k, color: box.muted, fontWeight: 500, opacity: clamp01((f - 10) / 10) }}>
          {subtitle}
        </div>
      ) : null}
    </div>
  );
};

/* ---------------- huge motion text: lines slam in from depth, camera swings onto axis ---------------- */
export const HugeText3D: React.FC<{ box: Box3D; f: number; span: number; text: string; face: string }> = ({ box, f, span, text, face }) => {
  const { w, h, k, portrait, fps } = box;
  const fontPx = (portrait ? 150 : 170) * k;
  const L = useMemo(() => layout(text, fontPx, w - 100 * k, 4, 1.1), [text, fontPx, w, k]);
  const p = settle(f, fps, { damping: 16, stiffness: 90 });
  const hold = clamp01((f - 24) / Math.max(1, span - 24));
  const out = easeInCubic((f - (span - 8)) / 8);
  const pose = { dolly: (1 + (1 - p) * 0.3) * (1 - 0.03 * hold) * (1 - 0.3 * out), yaw: (1 - p) * -18, pitch: (1 - p) * 6 };
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: w, height: h }}>
      <Stage width={w} height={h} pose={pose}>
        <StudioLights tint={face} />
        <Text3D
          lines={L.lines} size={L.size} lineGap={L.gap} depth={L.cap * 0.5} face={face} side={shade(face, 0.42)}
          xf={(i) => {
            // underdamped: overshoots toward the camera and lands, a deterministic "slam"
            const li = settle(f, fps, { damping: 10, stiffness: 150, mass: 0.8 }, 4 * i);
            return { z: (1 - li) * -2200 * k, rx: (1 - li) * 0.55, ry: (1 - li) * (i % 2 ? -0.35 : 0.35), opacity: clamp01(li * 2.2) };
          }}
        />
      </Stage>
    </div>
  );
};

/* ---------------- level badge: a 3D coin with the level digit, for "Level N" / "PASS N" title cards ---------------- */
export const LEVEL_RE = /^\s*(?:level|pass)\s*([123])\b\s*[.:/|\-]*\s*(.*)$/i;

const Coin: React.FC<{ R: number; color: string }> = ({ R, color }) => {
  const geo = useMemo(() => new THREE.CylinderGeometry(R, R, R * 0.16, 72, 1), [R]);
  const ring = useMemo(() => new THREE.TorusGeometry(R * 1.04, R * 0.05, 18, 96), [R]);
  const mats = useMemo(
    () => [
      new THREE.MeshStandardMaterial({ color, roughness: 0.3, metalness: 0.55 }),
      new THREE.MeshStandardMaterial({ color: "#121826", roughness: 0.55, metalness: 0.2 }),
      new THREE.MeshStandardMaterial({ color: "#121826", roughness: 0.55, metalness: 0.2 }),
    ],
    [color],
  );
  const ringMat = useMemo(() => new THREE.MeshStandardMaterial({ color, roughness: 0.25, metalness: 0.6, emissive: color, emissiveIntensity: 0.25 }), [color]);
  useEffect(() => () => { geo.dispose(); ring.dispose(); mats.forEach((m) => m.dispose()); ringMat.dispose(); }, [geo, ring, mats, ringMat]);
  return (
    <>
      <mesh geometry={geo} material={mats} rotation={[Math.PI / 2, 0, 0]} position={[0, 0, -R * 0.08]} />
      <mesh geometry={ring} material={ringMat} />
    </>
  );
};

export const LevelBadge3D: React.FC<{
  box: Box3D; f: number; span: number; digit: string; label: string; subtitle?: string; color: string;
}> = ({ box, f, span, digit, label, subtitle, color }) => {
  const { w, h, k, fps } = box;
  const R = Math.min(w, h) * 0.2;
  const coinTop = h * 0.4;
  const D = useMemo(() => wrapText(digit, R * 1.0, R * 1.6, 1), [digit, R]);
  const Lb = useMemo(() => wrapText(label.toUpperCase(), R * 0.26, w - 120 * k, 2), [label, R, w, k]);
  const c = settle(f, fps, { damping: 13, stiffness: 85, mass: 1 });
  const l = settle(f, fps, { damping: 15, stiffness: 120 }, 9);
  const out = easeInCubic((f - (span - 9)) / 9);
  const sway = Math.sin(f / 13) * 0.09 * c;
  const coinY = h / 2 - coinTop;
  const labelY = coinY - R * 1.5;
  const labelGap = (Lb.cap / 0.7) * 1.1;
  const labelBottomTop = coinTop + R * 1.5 + ((Lb.lines.length - 1) * labelGap) / 2 + Lb.cap / 2;
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: w, height: h }}>
      <Stage width={w} height={h} pose={{ dolly: 1 - 0.25 * out, yaw: (1 - c) * 14, ty: 0 }}>
        <StudioLights tint={color} intensity={1.1} />
        <mesh position={[0, coinY, -R * 0.9]} scale={R * 4.2 * (0.6 + 0.4 * c)}>
          <planeGeometry args={[1, 1]} />
          <meshBasicMaterial map={softDot()} color={color} transparent opacity={0.32 * c} depthWrite={false} blending={THREE.AdditiveBlending} toneMapped={false} />
        </mesh>
        <group
          position={[0, coinY, (1 - c) * -R * 7 + out * R * 2.5]}
          rotation={[out * 1.2, (1 - c) * -2.5 * Math.PI + sway, 0]}
          scale={0.7 + 0.3 * c}
        >
          <Coin R={R} color={color} />
          <Text3D lines={D.lines} size={D.size} lineGap={0} depth={R * 0.14} face={color} side={shade(color, 0.5)} position={[0, 0, R * 0.15]} />
        </group>
        <Text3D
          lines={Lb.lines} size={Lb.size} lineGap={labelGap} depth={Lb.cap * 0.4} face={box.text} side={color}
          position={[0, labelY, 0]}
          xf={() => ({ y: (1 - l) * -R * 0.45, rx: (1 - l) * 80 * DEG, opacity: clamp01(l * 1.6) * (1 - out) })}
        />
      </Stage>
      {subtitle ? (
        <div style={{ position: "absolute", left: 60 * k, right: 60 * k, top: labelBottomTop + 26 * k, textAlign: "center", fontSize: 36 * k, color: box.muted, fontWeight: 500, opacity: clamp01((f - 14) / 10) * (1 - out) }}>
          {subtitle}
        </div>
      ) : null}
    </div>
  );
};
