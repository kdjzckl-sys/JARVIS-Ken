import React, { useLayoutEffect } from "react";
import { useThree, type RootState } from "@react-three/fiber";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";
import { pxDistance } from "./util";

/**
 * Stage: one WebGL layer, laid out in CSS pixels.
 *
 * The camera sits at pxDistance(height, fov), so on the z = 0 plane one world unit is one CSS pixel and the
 * origin is the center of the stage. 3D content placed at z = 0 with the camera at rest lands exactly where the
 * equivalent DOM would. Rendering is driven by @remotion/three's ThreeCanvas (frameloop "never", one advance per
 * Remotion frame), so every pixel is a function of useCurrentFrame only.
 *
 * dpr follows the page's devicePixelRatio, which Remotion sets from --scale: a --scale=0.5 draft renders the GL
 * buffer at half size instead of rendering full size and throwing three quarters of it away.
 */
export const STAGE_FOV = 30;

export type CameraPose = {
  /** camera position offset from the rest position, in px */
  x?: number;
  y?: number;
  /** distance multiplier: 1 = pixel-true rest distance, < 1 = dolly in */
  dolly?: number;
  /** orbit around the look target, degrees */
  yaw?: number;
  pitch?: number;
  roll?: number;
  /** look target, px */
  tx?: number;
  ty?: number;
  tz?: number;
};

const CameraRig: React.FC<{ height: number; pose: CameraPose }> = ({ height, pose }) => {
  const camera = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  // layout effect: runs in the same commit, before @remotion/three's frame renderer calls advance()
  useLayoutEffect(() => {
    const D = pxDistance(height, STAGE_FOV) * (pose.dolly ?? 1);
    const yaw = ((pose.yaw ?? 0) * Math.PI) / 180;
    const pitch = ((pose.pitch ?? 0) * Math.PI) / 180;
    const tx = pose.tx ?? 0, ty = pose.ty ?? 0, tz = pose.tz ?? 0;
    camera.position.set(
      tx + (pose.x ?? 0) + D * Math.sin(yaw) * Math.cos(pitch),
      ty + (pose.y ?? 0) + D * Math.sin(pitch),
      tz + D * Math.cos(yaw) * Math.cos(pitch),
    );
    camera.up.set(Math.sin(((pose.roll ?? 0) * Math.PI) / 180), Math.cos(((pose.roll ?? 0) * Math.PI) / 180), 0);
    camera.lookAt(tx + (pose.x ?? 0), ty + (pose.y ?? 0), tz);
    camera.updateProjectionMatrix();
  });
  return null;
};

export const Stage: React.FC<{
  width: number;
  height: number;
  pose?: CameraPose;
  style?: React.CSSProperties;
  onCreated?: (s: RootState) => void;
  children: React.ReactNode;
}> = ({ width, height, pose = {}, style, onCreated, children }) => {
  const D = pxDistance(height, STAGE_FOV);
  const dpr = typeof window !== "undefined" && window.devicePixelRatio ? window.devicePixelRatio : 1;
  return (
    <ThreeCanvas
      width={width}
      height={height}
      dpr={dpr}
      flat
      style={{ position: "absolute", left: 0, top: 0, pointerEvents: "none", ...style }}
      gl={{ antialias: true, alpha: true, preserveDrawingBuffer: true, powerPreference: "high-performance" }}
      camera={{ fov: STAGE_FOV, near: D * 0.05, far: D * 8, position: [0, 0, D] }}
      onCreated={(s) => {
        s.gl.setClearColor(0x000000, 0);
        onCreated?.(s);
      }}
    >
      <CameraRig height={height} pose={pose} />
      {children}
    </ThreeCanvas>
  );
};

/** Default key + fill + ambient rig, so extrusion sides and bevels read as solid. */
export const StudioLights: React.FC<{ tint?: string; intensity?: number }> = ({ tint = "#ffffff", intensity = 1 }) => (
  <>
    <ambientLight intensity={0.55 * intensity} />
    <directionalLight position={[-0.6, 0.9, 1]} intensity={1.6 * intensity} color="#ffffff" />
    <directionalLight position={[0.8, -0.4, 0.6]} intensity={0.7 * intensity} color={tint} />
  </>
);
