import React from "react";
import { Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";

export const C = {
  bg: "#07080A",
  ink: "#ECEDEF",
  dim: "#8A8F98",
  faint: "#2A2D33",
  amber: "#F0A93A",
  amberDim: "rgba(240,169,58,0.16)",
  deny: "#C9574A",
} as const;

export const SANS = `"Inter", "Helvetica Neue", Arial, sans-serif`;
export const MONO = `"JetBrains Mono", Consolas, monospace`;

/** One sizing unit: min(w,h)/1080. Both cuts share it; layout differs, scale does not. */
export const useLayout = () => {
  const { width, height } = useVideoConfig();
  const u = Math.min(width, height) / 1080;
  const vertical = height > width;
  return { u, vertical, width, height, margin: (vertical ? 88 : 168) * u };
};

const ease = Easing.bezier(0.2, 0.7, 0.1, 1);

/** 0→1 over `dur` frames starting at `start`. */
export const ramp = (frame: number, start: number, dur = 18) =>
  interpolate(frame, [start, start + dur], [0, 1], {
    easing: ease,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

/** Fades the whole scene in at its head and out at its tail. */
export const SceneFade: React.FC<{ dur: number; children: React.ReactNode }> = ({ dur, children }) => {
  const f = useCurrentFrame();
  const o = Math.min(ramp(f, 0, 10), 1 - ramp(f, dur - 12, 12));
  // text-wrap is inherited: balance short lines so no scene ends on a one-word widow.
  const style = { position: "absolute", inset: 0, opacity: o, textWrap: "pretty" } as React.CSSProperties;
  return <div style={style}>{children}</div>;
};

/** A line of text that rises 14u and fades in at `at`. */
export const Reveal: React.FC<{ at: number; children: React.ReactNode; style?: React.CSSProperties }> = ({
  at,
  children,
  style,
}) => {
  const f = useCurrentFrame();
  const { u } = useLayout();
  const p = ramp(f, at, 20);
  return (
    <div style={{ opacity: p, transform: `translateY(${(1 - p) * 14 * u}px)`, ...style }}>{children}</div>
  );
};

/** Source line pinned to the bottom-left margin. */
export const Source: React.FC<{ at: number; children: React.ReactNode }> = ({ at, children }) => {
  const f = useCurrentFrame();
  const { u, margin } = useLayout();
  return (
    <div
      style={{
        position: "absolute",
        left: margin,
        right: margin,
        bottom: 72 * u,
        fontFamily: SANS,
        fontSize: 22 * u,
        color: C.dim,
        opacity: ramp(f, at, 20) * 0.9,
      }}
    >
      {children}
    </div>
  );
};

/** Left-aligned content column, vertically centered. */
export const Column: React.FC<{ children: React.ReactNode; maxWidth?: number }> = ({ children, maxWidth }) => {
  const { margin, u } = useLayout();
  return (
    <div
      style={{
        position: "absolute",
        left: margin,
        right: margin,
        top: 0,
        bottom: 0,
        display: "flex",
        flexDirection: "column",
        justifyContent: "center",
        maxWidth: maxWidth ? maxWidth * u : undefined,
      }}
    >
      {children}
    </div>
  );
};
