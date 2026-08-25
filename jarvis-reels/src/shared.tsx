import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { BRANDS, type ReelSpec } from "./schema";
import { bodyStack } from "./fonts";

/** Frames of enter/exit blend on every scene — the "transition". */
export const TRANSITION = 8;

type Brand = keyof typeof BRANDS;

// ── persistent background ─────────────────────────────────────────────────
// Rendered once at the top of the reel (not per-scene) so it drifts smoothly
// across the whole video; scene content fades over it, which reads as a clean
// dip-to-background transition between scenes.
export const Background: React.FC<{ brand: Brand }> = ({ brand }) => {
  const b = BRANDS[brand];
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, 300], [1.04, 1.12], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ backgroundColor: b.bg }}>
      <AbsoluteFill
        style={{
          background: `radial-gradient(120% 80% at 50% 16%, ${b.bgSoft} 0%, ${b.bg} 62%)`,
          transform: `scale(${scale})`,
        }}
      />
    </AbsoluteFill>
  );
};

// ── per-scene background still (optional) ─────────────────────────────────
// Crossfades in/out at the scene edges with a slow Ken-Burns push, layered
// over the persistent gradient. Absent image → nothing, gradient shows through.
export const ImageLayer: React.FC<{
  brand: Brand;
  image?: string;
  durationInFrames: number;
}> = ({ brand, image, durationInFrames }) => {
  const b = BRANDS[brand];
  const frame = useCurrentFrame();
  if (!image) return null;
  const scale = interpolate(frame, [0, durationInFrames], [1.08, 1.18], { extrapolateRight: "clamp" });
  const opacity = interpolate(
    frame,
    [0, TRANSITION, durationInFrames - TRANSITION, durationInFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );
  return (
    <AbsoluteFill style={{ opacity }}>
      <Img
        src={image}
        style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${scale})`, filter: "saturate(0.9)" }}
      />
      <AbsoluteFill
        style={{ background: `linear-gradient(180deg, ${b.bg}E6 0%, ${b.bg}99 38%, ${b.bg}F2 100%)` }}
      />
    </AbsoluteFill>
  );
};

// ── chrome: wordmark, kicker, progress bar ────────────────────────────────
export const Chrome: React.FC<{ brand: Brand; progress: number; kicker?: string }> = ({
  brand,
  progress,
  kicker,
}) => {
  const b = BRANDS[brand];
  return (
    <>
      <div
        style={{
          position: "absolute",
          top: 64,
          left: 72,
          fontFamily: bodyStack,
          fontSize: 28,
          fontWeight: 700,
          letterSpacing: 6,
          color: b.text,
          opacity: 0.9,
        }}
      >
        {b.wordmark}
        <span style={{ color: b.accent }}>.</span>
      </div>
      {kicker ? (
        <div
          style={{
            position: "absolute",
            bottom: 96,
            left: 72,
            right: 72,
            fontFamily: bodyStack,
            fontSize: 24,
            fontWeight: 500,
            letterSpacing: 3,
            textTransform: "uppercase",
            color: b.muted,
          }}
        >
          {kicker}
        </div>
      ) : null}
      <div
        style={{
          position: "absolute",
          bottom: 70,
          left: 72,
          right: 72,
          height: 4,
          borderRadius: 4,
          backgroundColor: `${b.muted}33`,
          overflow: "hidden",
        }}
      >
        <div
          style={{
            width: `${Math.min(100, Math.max(0, progress * 100))}%`,
            height: "100%",
            backgroundColor: b.accent,
          }}
        />
      </div>
    </>
  );
};

// ── rising word-by-word reveal ────────────────────────────────────────────
export const RisingText: React.FC<{
  text: string;
  color: string;
  size: number;
  fontFamily: string;
  weight?: number;
  delay?: number;
  maxWidth?: number;
  align?: "flex-start" | "center";
  lineHeight?: number;
  italic?: boolean;
  /**
   * Frames of stagger between consecutive words. 0 = every word resolves
   * together, which is what the hook card requires.
   *
   * Why this is a prop and not a constant: at the default 3 frames/word the
   * last word of an N-word line starts at frame 3*(N-1). The intro scene is
   * INTRO_SECONDS (2.2s = 66f), so any hook past ~22 words is cut off
   * mid-sentence before it ever appears — 56% of the Auctus queue on
   * 2026-08-25, median 4 words never displayed, worst case 26. The format
   * spec's first non-negotiable ("all hook text appears at 0s, instantly")
   * was unsatisfiable in code regardless of what any author wrote.
   * Body cards keep the stagger; it reads well there and they are not the
   * scroll decision.
   */
  stagger?: number;
}> = ({
  text,
  color,
  size,
  fontFamily,
  weight = 700,
  delay = 0,
  maxWidth = 900,
  align = "flex-start",
  lineHeight = 1.06,
  italic = false,
  stagger = 3,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const words = text.split(" ");
  return (
    <div
      style={{
        display: "flex",
        flexWrap: "wrap",
        justifyContent: align,
        gap: `${size * 0.1}px ${size * 0.26}px`,
        maxWidth,
        fontFamily,
        fontSize: size,
        fontWeight: weight,
        fontStyle: italic ? "italic" : "normal",
        lineHeight,
        color,
        letterSpacing: -0.5,
        textAlign: align === "center" ? "center" : "left",
      }}
    >
      {words.map((w, i) => {
        const s = spring({ frame: frame - delay - i * stagger, fps, config: { damping: 200, stiffness: 120 } });
        return (
          <span key={i} style={{ display: "inline-block", transform: `translateY(${(1 - s) * 40}px)`, opacity: s }}>
            {w}
          </span>
        );
      })}
    </div>
  );
};

// ── scene wrapper: enter (rise+fade) / exit (rise+fade) ────────────────────
export const SceneWrap: React.FC<{
  durationInFrames: number;
  slide?: boolean;
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({ durationInFrames, slide = true, children, style }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = spring({ frame, fps, config: { damping: 200, stiffness: 110 } });
  const exit = interpolate(frame, [durationInFrames - TRANSITION, durationInFrames], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const opacity = Math.max(0, enter * (1 - exit));
  const y = slide ? (1 - enter) * 26 - exit * 34 : 0;
  return (
    <AbsoluteFill style={{ transform: `translateY(${y}px)`, opacity, ...style }}>{children}</AbsoluteFill>
  );
};

// ── audio ─────────────────────────────────────────────────────────────────
// The brand ambient bed spans the whole reel (looped for long ones) with soft
// fades at the head/tail. Volume is a function of the *global* frame.
export const AudioBed: React.FC<{ brand: Brand; totalFrames: number }> = ({ brand, totalFrames }) => {
  const src = staticFile(brand === "auctus" ? "audio/auctus-bed.mp3" : "audio/altego-bed.mp3");
  return (
    <Audio
      src={src}
      loop
      volume={(f) =>
        interpolate(f, [0, 22, totalFrames - 28, totalFrames], [0, 0.3, 0.3, 0], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      }
    />
  );
};

/** A soft riser placed at a scene boundary. Rendered inside that scene's
 *  Sequence so it plays from the scene's local frame 0. */
export const TransitionSfx: React.FC = () => (
  <Audio src={staticFile("audio/whoosh.mp3")} volume={0.32} />
);
