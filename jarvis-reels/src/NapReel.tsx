import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  OffthreadVideo,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";
import { CardBeat3D, PhotoBeat3D } from "./three";

/**
 * NapReel: Nap Time Network (ai-baby-reels venture) composition.
 * Additive: lives beside the other compositions and is registered only by NapRoot.tsx / napIndex.ts.
 * Data-only props, produced by os/forge/ventures/ai-baby-reels/pipeline/make.mjs. Assets are resolved with
 * staticFile() against a --public-dir that points at renders/<reel_id>/ (so no media enters this repo).
 * Burned-in word-highlight captions + an always-on "AI-generated" tag (compliance, STRATEGY section 6).
 */
export type NapWord = { w: string; from: number; to: number };
export type NapCaption = { from: number; to: number; words: NapWord[] };
export type NapBeat = {
  kind: "still" | "clip" | "card";
  src: string | null; // path relative to the public dir, e.g. "clips/1.png"
  from: number;
  frames: number;
  camera: string;
  topText: string | null;
  clipAudio?: boolean; // clip carries its own (native) voice
};
export type NapReelProps = {
  width: number;
  height: number;
  durationInFrames: number;
  beats: NapBeat[];
  voice: { src: string; from: number }[];
  captions: NapCaption[];
  captionPosition: "lower_third" | "center";
  music: { src: string; gainDb: number } | null;
  aiTag: string;
  /**
   * Optional, never written by pipeline/make.mjs, so existing props.json files render "3d":
   * stills become a 3D photo slab with multi-plane parallax, cards an extruded title. "2d" = the original Ken Burns.
   * Clips (real video) are identical in both modes.
   */
  fx?: "3d" | "2d";
};

export const NAP_FPS = 30;
const DISPLAY = `"Arial Black", Impact, "Helvetica Neue", Arial, sans-serif`;
const HILITE = "#FFD84A";

export const napDuration = (p: NapReelProps) => Math.max(1, p.durationInFrames);

// scale range + drift per camera move
const CAM: Record<string, { s0: number; s1: number; dx: number; dy: number }> = {
  static_medium: { s0: 1.02, s1: 1.06, dx: 0, dy: 0 },
  close_up: { s0: 1.1, s1: 1.18, dx: 0, dy: -10 },
  two_shot: { s0: 1.0, s1: 1.05, dx: 12, dy: 0 },
  slow_push_in: { s0: 1.04, s1: 1.16, dx: 0, dy: 0 },
  slow_pull_out: { s0: 1.16, s1: 1.04, dx: 0, dy: 0 },
  over_shoulder: { s0: 1.04, s1: 1.1, dx: -14, dy: 0 },
  wide_establishing: { s0: 1.0, s1: 1.06, dx: 16, dy: 0 },
  handheld_interview: { s0: 1.05, s1: 1.09, dx: 6, dy: 4 },
  insert_object: { s0: 1.12, s1: 1.2, dx: 0, dy: 0 },
};

const BeatView: React.FC<{ beat: NapBeat; W: number; H: number; fx: "3d" | "2d" }> = ({ beat, W, H, fx }) => {
  const f = useCurrentFrame();
  if (fx === "3d" && beat.kind === "card") return <CardBeat3D text={beat.topText ?? ""} W={W} H={H} f={f} frames={beat.frames} />;
  if (fx === "3d" && beat.kind === "still" && beat.src) return <PhotoBeat3D src={beat.src} W={W} H={H} f={f} frames={beat.frames} camera={beat.camera} />;
  const t = beat.frames > 1 ? f / (beat.frames - 1) : 0;
  const cam = CAM[beat.camera] ?? CAM.static_medium;
  const scale = interpolate(t, [0, 1], [cam.s0, cam.s1]);
  const tx = interpolate(t, [0, 1], [-cam.dx, cam.dx]);
  const ty = interpolate(t, [0, 1], [-cam.dy, cam.dy]);
  const pop = interpolate(f, [0, 5], [1.04, 1], { extrapolateRight: "clamp" });

  if (beat.kind === "card" || !beat.src) {
    return <AbsoluteFill style={{ background: "linear-gradient(160deg,#241a3a,#0b0814)" }} />;
  }
  if (beat.kind === "clip") {
    return (
      <AbsoluteFill style={{ background: "#000" }}>
        <OffthreadVideo
          src={staticFile(beat.src)}
          muted={!beat.clipAudio}
          style={{ width: W, height: H, objectFit: "cover" }}
        />
      </AbsoluteFill>
    );
  }
  // still: blurred full-bleed backdrop + the (square) still at full width with a Ken-Burns move
  // portrait: fit width over a blurred backdrop. landscape (16:9 long-form): fit height, pillar-boxed on the same blur,
  // so nothing in the square frame is cropped away.
  const wide = W > H;
  const side = wide ? H : W;
  const sideLeft = wide ? (W - side) / 2 : 0;
  const sideTop = wide ? 0 : (H - side) / 2 - 90;
  return (
    <AbsoluteFill style={{ background: "#0b0814", overflow: "hidden" }}>
      <Img
        src={staticFile(beat.src)}
        style={{
          position: "absolute", left: "50%", top: "50%", height: Math.max(W, H) * 1.25, width: Math.max(W, H) * 1.25,
          transform: "translate(-50%,-50%)", objectFit: "cover", filter: "blur(38px) brightness(0.55) saturate(1.2)",
        }}
      />
      <div style={{ position: "absolute", left: sideLeft, top: sideTop, width: side, height: side, overflow: "hidden", boxShadow: "0 20px 80px rgba(0,0,0,0.55)" }}>
        <Img
          src={staticFile(beat.src)}
          style={{ width: side, height: side, objectFit: "cover", transform: `translate(${tx}px,${ty}px) scale(${scale * pop})` }}
        />
      </div>
    </AbsoluteFill>
  );
};

const TopText: React.FC<{ text: string; wide?: boolean }> = ({ text, wide }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 6], [0, 1], { extrapolateRight: "clamp" });
  const y = interpolate(f, [0, 8], [24, 0], { extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: wide ? 420 : 60, right: wide ? 420 : 60, top: wide ? 36 : 250, opacity: o, transform: `translateY(${y}px)`, textAlign: "center", fontFamily: DISPLAY, fontSize: wide ? 50 : 74, lineHeight: 1.08, color: "#fff", textTransform: "uppercase", WebkitTextStroke: "3px #000", paintOrder: "stroke fill", textShadow: "0 6px 0 rgba(0,0,0,0.55)" }}>
      {text}
    </div>
  );
};

const Captions: React.FC<{ caps: NapCaption[]; position: "lower_third" | "center"; wide?: boolean; H: number }> = ({ caps, position, wide, H }) => {
  const f = useCurrentFrame();
  const line = caps.find((c) => f >= c.from && f < c.to);
  if (!line) return null;
  const top = wide ? (position === "center" ? Math.round(H * 0.42) : H - 240) : position === "center" ? 820 : 1490;
  return (
    <div style={{ position: "absolute", left: wide ? 160 : 50, right: wide ? 160 : 50, top, minHeight: wide ? 170 : 220, display: "flex", flexWrap: "wrap", justifyContent: "center", alignContent: "flex-start", gap: "6px 0.34em", fontFamily: DISPLAY, fontSize: wide ? 62 : 84, lineHeight: 1.1, textTransform: "uppercase", WebkitTextStroke: wide ? "3px #000" : "4px #000", paintOrder: "stroke fill", textShadow: "0 6px 0 rgba(0,0,0,0.6)" }}>
      {line.words.map((w, i) => (
        <span key={i} style={{ color: f >= w.from && f < w.to ? HILITE : "#fff", transform: f >= w.from && f < w.to ? "scale(1.06)" : "none" }}>
          {w.w}
        </span>
      ))}
    </div>
  );
};

export const NapReel: React.FC<NapReelProps> = (p) => {
  const gain = p.music ? Math.pow(10, p.music.gainDb / 20) : 0;
  const fx = p.fx ?? "3d";
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {p.beats.map((b, i) => (
        <Sequence key={i} from={b.from} durationInFrames={Math.max(1, b.frames)}>
          <BeatView beat={b} W={p.width} H={p.height} fx={fx} />
          {/* a 3D card draws its top text as the extruded title, so the flat copy is skipped there */}
          {b.topText && !(fx === "3d" && b.kind === "card") ? <TopText text={b.topText} wide={p.width > p.height} /> : null}
        </Sequence>
      ))}
      <Captions caps={p.captions} position={p.captionPosition} wide={p.width > p.height} H={p.height} />
      {/* AI disclosure tag: always on screen */}
      <div style={{ position: "absolute", left: 44, top: p.width > p.height ? 36 : 150, padding: p.width > p.height ? "6px 16px" : "10px 22px", borderRadius: 999, background: "rgba(0,0,0,0.55)", border: "2px solid rgba(255,255,255,0.6)", color: "#fff", fontFamily: DISPLAY, fontSize: p.width > p.height ? 26 : 34, letterSpacing: 1 }}>
        {p.aiTag}
      </div>
      {p.voice.map((v, i) => (
        <Sequence key={`v${i}`} from={v.from}>
          <Audio src={staticFile(v.src)} />
        </Sequence>
      ))}
      {p.music ? <Audio src={staticFile(p.music.src)} volume={gain} loop /> : null}
    </AbsoluteFill>
  );
};
