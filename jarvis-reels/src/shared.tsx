import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  OffthreadVideo,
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

/**
 * Instagram Reels safe area, in px on the 1080x1920 canvas.
 *
 * Instagram paints its own UI over the video: the username, caption, audio
 * line and CTA occupy roughly the bottom fifth, and the like/comment/share/save
 * rail occupies a strip down the right. Anything the reel draws underneath
 * those is simply not visible to a viewer.
 *
 * The chrome was sitting at bottom:70 / bottom:96 with right:72 — entirely
 * inside the caption block and partly under the action rail. The wordmark,
 * kicker and progress bar have therefore been rendering behind Instagram's
 * own interface on every reel produced so far.
 *
 * These are the widely-published working figures, not numbers Instagram
 * publishes as a spec, so they are named constants: adjust once here if a
 * real device check disagrees.
 */
export const SAFE_BOTTOM = 400; // caption / audio / CTA block
export const SAFE_TOP = 130;    // status bar + occasional top affordances
export const SAFE_RIGHT = 200;  // like / comment / share / save rail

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

/**
 * Scene-edge opacity for a background layer, honouring hard cuts.
 *
 * The two edges are computed SEPARATELY and combined. A single four-point
 * interpolate looks tidier but collapses to `[0, 0, ...]` when the in-edge is a
 * hard cut, and Remotion requires a strictly increasing input range — that
 * throws at render time, which typechecking cannot catch.
 */
function edgeOpacity(frame: number, durationInFrames: number, hardIn: boolean, hardOut: boolean) {
  const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
  const fadeIn = hardIn
    ? 1
    : interpolate(frame, [0, TRANSITION], [0, 1], clamp);
  const fadeOut = hardOut
    ? 1
    : interpolate(frame, [durationInFrames - TRANSITION, durationInFrames], [1, 0], clamp);
  return Math.min(fadeIn, fadeOut);
}

/**
 * The scrim ramp, as one definition instead of two identical literals.
 *
 * Stops: thin at the top and bottom thirds where only chrome lives, STRONGEST
 * through the middle band where LeftPad centres every text block. White display
 * type over an unpredictable generated photo is the worst contrast case in the
 * composition, and the middle is where 100% of the reading happens.
 *
 * `scrim` scales the whole ramp. It exists because the default is tuned for a
 * generated still — texture that should sit back — and a screen recording is
 * the opposite case: the footage IS the content. At the full ramp a demo is
 * erased, which would have made the proof-of-mechanism pillar unshippable even
 * after `video` landed.
 */
const SCRIM_STOPS: ReadonlyArray<readonly [number, number]> = [
  [0, 0xcc], [28, 0xd9], [50, 0xe6], [72, 0xd9], [100, 0xf2],
];

export function scrimGradient(bg: string, scrim = 1): string {
  const hex = (n: number) =>
    Math.round(Math.max(0, Math.min(255, n))).toString(16).padStart(2, "0");
  const stops = SCRIM_STOPS.map(([pct, a]) => `${bg}${hex(a * scrim)} ${pct}%`).join(", ");
  return `linear-gradient(180deg, ${stops})`;
}

// ── per-scene background still (optional) ─────────────────────────────────
// Crossfades in/out at the scene edges with a slow Ken-Burns push, layered
// over the persistent gradient. Absent image → nothing, gradient shows through.
export const ImageLayer: React.FC<{
  brand: Brand;
  image?: string;
  durationInFrames: number;
  hardCut?: boolean;
  hardOut?: boolean;
  scrim?: number;
}> = ({ brand, image, durationInFrames, hardCut = false, hardOut = false, scrim = 1 }) => {
  const b = BRANDS[brand];
  const frame = useCurrentFrame();
  if (!image) return null;
  const scale = interpolate(frame, [0, durationInFrames], [1.08, 1.18], { extrapolateRight: "clamp" });
  const opacity = edgeOpacity(frame, durationInFrames, hardCut, hardOut);
  return (
    <AbsoluteFill style={{ opacity }}>
      <Img
        src={image}
        style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${scale})`, filter: "saturate(0.9)" }}
      />
      {/*
        Scrim. The old ramp thinned to 99 (60%) at the 38% mark — and LeftPad
        centres every text block vertically, so the copy sat at the exact point
        where the image showed through most. White display type at 60% scrim
        over an unpredictable generated photo is the worst contrast case in the
        composition, and it is where 100% of the reading happens.

        Now the middle band is the STRONGEST part of the ramp (D9 = 85%), with
        the thinner region pushed to the top and bottom thirds where only the
        chrome lives. The image still reads — it is a texture behind the type,
        which is all it was ever doing.
      */}
      <AbsoluteFill
        style={{
          background:
            scrimGradient(b.bg, scrim),
        }}
      />
    </AbsoluteFill>
  );
};

// ── per-scene background CLIP ─────────────────────────────────────────────
/**
 * The route real motion takes into a reel: a screen recording, b-roll, or a
 * founder clip. Takes precedence over ImageLayer when a scene sets `video`.
 *
 * Deliberately NOT Ken-Burnsed. The still layer zooms because a static image
 * with no movement reads as dead; a clip already moves, and pushing in on it
 * both fights its own motion and crops it. Whatever the footage does is the
 * motion.
 *
 * The scrim matches ImageLayer's so display type stays legible over either
 * background — same ramp, strongest through the middle where the text sits.
 * Screen recordings are the worst case here (bright UI, fine text of their own),
 * so the scrim is not optional.
 */
export const VideoLayer: React.FC<{
  brand: Brand;
  video?: string;
  startFrom?: number;
  durationInFrames: number;
  hardCut?: boolean;
  hardOut?: boolean;
  scrim?: number;
}> = ({ brand, video, startFrom, durationInFrames, hardCut = false, hardOut = false, scrim = 1 }) => {
  const b = BRANDS[brand];
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!video) return null;
  const opacity = edgeOpacity(frame, durationInFrames, hardCut, hardOut);
  const src = video.startsWith("data:") || video.startsWith("http")
    ? video
    : staticFile(video);
  return (
    <AbsoluteFill style={{ opacity }}>
      <OffthreadVideo
        src={src}
        startFrom={startFrom ? Math.round(startFrom * fps) : undefined}
        muted
        style={{ width: "100%", height: "100%", objectFit: "cover" }}
      />
      <AbsoluteFill
        style={{
          background:
            scrimGradient(b.bg, scrim),
        }}
      />
    </AbsoluteFill>
  );
};

/** Whichever background a scene declares — clip wins over still. */
export const SceneBackground: React.FC<{
  brand: Brand;
  image?: string;
  video?: string;
  videoStartFrom?: number;
  durationInFrames: number;
  hardCut?: boolean;
  hardOut?: boolean;
  scrim?: number;
}> = ({ brand, image, video, videoStartFrom, durationInFrames, hardCut, hardOut, scrim }) =>
  video ? (
    <VideoLayer
      brand={brand} video={video} startFrom={videoStartFrom} scrim={scrim}
      durationInFrames={durationInFrames} hardCut={hardCut} hardOut={hardOut}
    />
  ) : (
    <ImageLayer
      brand={brand} image={image} scrim={scrim}
      durationInFrames={durationInFrames} hardCut={hardCut} hardOut={hardOut}
    />
  );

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
          top: SAFE_TOP,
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
            bottom: SAFE_BOTTOM + 26,
            left: 72,
            right: SAFE_RIGHT,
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
          bottom: SAFE_BOTTOM,
          left: 72,
          right: SAFE_RIGHT,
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
   * Why this is a prop and not a constant: at a flat 3 frames/word the last
   * word of an N-word line starts at frame 3*(N-1). The intro scene is
   * INTRO_SECONDS (2.2s = 66f), so any hook past ~22 words was cut off
   * mid-sentence before it ever appeared — 56% of the Auctus queue on
   * 2026-08-25, median 4 words never displayed, worst case 26. The format
   * spec's first non-negotiable ("all hook text appears at 0s, instantly")
   * was unsatisfiable in code regardless of what any author wrote.
   */
  stagger?: number;
  /**
   * Hard ceiling, in frames, on how long the whole line takes to finish
   * entering. The per-word step is shrunk to fit inside it.
   *
   * The flat 3-frame stagger was also eating the READING time on body cards,
   * which is a quieter version of the same bug. Measured 2026-08-25: a median
   * 17-word Auctus card in a 3.8s scene left **1.33s** to actually read once
   * the entrance and exit transitions were subtracted — 735 effective wpm,
   * against ~250 wpm for comfortable on-screen reading. 95% of Auctus scenes
   * and 97% of Alt. Ego scenes were over that line; 29% and 42% respectively
   * gave under one second.
   *
   * 12 frames = 0.4s: short lines keep the cascade that makes the motion feel
   * designed, long lines collapse toward simultaneous instead of stealing the
   * scene. This caps the cost of the effect instead of letting it scale with
   * word count.
   */
  maxEntranceFrames?: number;
  /**
   * Sweep emphasis across the line in time with the scene, so the eye has
   * something to track for the whole hold rather than type that settles in
   * 0.4s and then sits completely still. Requires `durationInFrames`.
   */
  karaoke?: boolean;
  /** How far an inactive word sits back. 1 = no effect. */
  karaokeDim?: number;
  /** Scene length in frames — only read when `karaoke` is on. */
  durationInFrames?: number;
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
  maxEntranceFrames = 12,
  karaoke = false,
  karaokeDim = 0.42,
  durationInFrames = 0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const words = text.split(" ");
  // Shrink the per-word step so the whole line finishes entering within
  // maxEntranceFrames. Fractional steps are fine — spring() takes a real frame
  // offset. A one-word line has no gap to distribute.
  const step =
    words.length > 1 ? Math.min(stagger, maxEntranceFrames / (words.length - 1)) : 0;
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
        const s = spring({ frame: frame - delay - i * step, fps, config: { damping: 200, stiffness: 120 } });
        // Karaoke: the active word is fully lit, the rest sit back. `read`
        // spreads the line across the scene's READING window (not its entrance),
        // so the eye is given something to track for the whole hold instead of
        // the type settling in 0.4s and then going completely static.
        //
        // This is the cheapest real movement available in this architecture —
        // no new asset, no model, no extra render cost — and it is what the
        // 2026 caption model asks for: a small number of words emphasised at a
        // time rather than a whole block held.
        //
        // It changes only WHEN emphasis lands. Scene duration is still set by
        // readableSeconds(), so the reading budget is untouched: re-run
        // bin/reels/audit.py and "FULLY READABLE" must not move.
        let lit = 1;
        if (karaoke && words.length > 1) {
          const per = (durationInFrames - delay) / words.length;
          const active = (frame - delay) / Math.max(per, 1);
          const dist = Math.abs(active - i);
          lit = interpolate(dist, [0, 1.6], [1, karaokeDim], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          });
        }
        return (
          <span
            key={i}
            style={{
              display: "inline-block",
              transform: `translateY(${(1 - s) * 40}px)`,
              opacity: s * lit,
            }}
          >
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
  /**
   * Enter on a HARD CUT — full opacity at frame 0, no spring, no slide.
   *
   * The default blend is why ffmpeg detected ZERO visual cuts across the whole
   * rendered corpus on 2026-08-25: an 8-frame cross-fade between two text cards
   * over the same background never moves frame-to-frame difference past even a
   * 2% threshold, so a 14-second reel with five scenes registers as one
   * continuous shot. A blend is not a cut, to a detector or to a viewer.
   *
   * A pattern interrupt is a hard discontinuity. Set this on the scenes that
   * should be one — the short-form model is roughly one per 10-15s of runtime.
   */
  hardCut?: boolean;
  /**
   * Leave on a hard cut — no exit fade. Set by Reel.tsx on the scene BEFORE a
   * hardCut scene. Without it the outgoing scene still dips to the background
   * over 8 frames, so the boundary is a dip-to-black rather than a cut and the
   * discontinuity is softened away again.
   */
  hardOut?: boolean;
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({ durationInFrames, slide = true, hardCut = false, hardOut = false, children, style }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const spr = spring({ frame, fps, config: { damping: 200, stiffness: 110 } });
  const enter = hardCut ? 1 : spr;
  const exit = hardOut
    ? 0
    : interpolate(frame, [durationInFrames - TRANSITION, durationInFrames], [0, 1], {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
      });
  const opacity = Math.max(0, enter * (1 - exit));
  const y = slide && !hardCut ? (1 - enter) * 26 - exit * 34 : 0;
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
