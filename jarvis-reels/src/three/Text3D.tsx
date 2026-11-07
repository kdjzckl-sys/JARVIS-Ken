import React, { useEffect, useMemo } from "react";
import * as THREE from "three";
import { TextGeometry } from "three/examples/jsm/geometries/TextGeometry.js";
import { capHeightPerSize, displayFont } from "./font";

/**
 * Text3D: real extruded type (TextGeometry), one mesh per line, centered on its own cap height.
 * Face = unlit flat color (exact brand color, crisp at rest); sides + bevel = lit standard material,
 * which is what makes it read as solid 3D the moment the camera or the line moves off axis.
 *
 * Geometry is built once per (lines, size, depth) and reused every frame; all motion comes from
 * the per-line transform callback, which is a pure function of the current frame.
 */
export type LineXf = { x?: number; y?: number; z?: number; rx?: number; ry?: number; rz?: number; s?: number; opacity?: number };

export const Text3D: React.FC<{
  lines: string[];
  size: number;
  /** distance between line centers, px */
  lineGap: number;
  depth: number;
  face: string;
  side: string;
  /** per-line transform (radians for rotations) */
  xf?: (i: number) => LineXf;
  position?: [number, number, number];
}> = ({ lines, size, lineGap, depth, face, side, xf, position = [0, 0, 0] }) => {
  const key = `${lines.join("\n")}|${size.toFixed(2)}|${depth.toFixed(2)}`;
  const geoms = useMemo(() => {
    const font = displayFont();
    const cap = capHeightPerSize() * size;
    return lines.map((line) => {
      const g = new TextGeometry(line || " ", {
        font, size, depth, curveSegments: 5,
        bevelEnabled: true, bevelThickness: depth * 0.22, bevelSize: Math.max(0.6, size * 0.016), bevelSegments: 2,
      });
      g.computeBoundingBox();
      const bb = g.boundingBox!;
      // center horizontally on the glyph box, vertically on the cap height, in depth on the front face
      g.translate(-(bb.min.x + bb.max.x) / 2, -cap / 2, -depth);
      return g;
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key]);
  const mats = useMemo(
    () =>
      lines.map(() => [
        new THREE.MeshBasicMaterial({ color: face, transparent: true, toneMapped: false }),
        new THREE.MeshStandardMaterial({ color: side, roughness: 0.42, metalness: 0.18, transparent: true }),
      ]),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [key, face, side],
  );
  useEffect(() => () => geoms.forEach((g) => g.dispose()), [geoms]);
  useEffect(() => () => mats.forEach((m) => m.forEach((x) => x.dispose())), [mats]);

  const n = lines.length;
  return (
    <group position={position}>
      {geoms.map((g, i) => {
        const t = xf?.(i) ?? {};
        const op = t.opacity ?? 1;
        mats[i][0].opacity = op;
        mats[i][1].opacity = op;
        mats[i][0].depthWrite = op > 0.99;
        mats[i][1].depthWrite = op > 0.99;
        const baseY = ((n - 1) / 2 - i) * lineGap;
        return (
          <mesh
            key={i}
            geometry={g}
            material={mats[i]}
            visible={op > 0.002}
            position={[t.x ?? 0, baseY + (t.y ?? 0), t.z ?? 0]}
            rotation={[t.rx ?? 0, t.ry ?? 0, t.rz ?? 0]}
            scale={t.s ?? 1}
          />
        );
      })}
    </group>
  );
};
