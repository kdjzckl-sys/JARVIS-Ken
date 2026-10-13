import React from "react";
import {
  AbsoluteFill,
  Sequence,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { ensureFonts } from "./fonts";

/**
 * CdReel: cyber/defense founder-page faceless reels (WARRANT et al).
 * Data-driven: scenes are plain props, every on-screen claim carries a source.
 * Additive file; does not touch the Reel/PointsReel pipeline.
 */
export type CdStop = { label: string; text: string };
export type CdScene =
  | { kind: "text"; big: string; sub?: string; seconds: number; tag?: string }
  | { kind: "stat"; value: string; label: string; source: string; seconds: number }
  | { kind: "timeline"; stops: CdStop[]; source: string; seconds: number };
export type CdReelProps = {
  scenes: CdScene[];
  wordmark: string;
  footer: string;
};

const BG = "#07090D";
const PANEL = "#0F141C";
const ACCENT = "#FFB020";
const TEXT = "#F3F1EA";
const MUTED = "#8C95A6";
const DISPLAY = `"Space Grotesk", "Helvetica Neue", Arial, sans-serif`;
const BODY = `"Inter", "Helvetica Neue", Arial, sans-serif`;
const FPS = 30;

export const cdDuration = (p: CdReelProps) =>
  Math.round(p.scenes.reduce((a, s) => a + s.seconds, 0) * FPS);

const useIn = (delay = 0) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f - delay, fps, config: { damping: 200 } });
  return { o: s, y: (1 - s) * 40 };
};

const Source: React.FC<{ text: string }> = ({ text }) => {
  const { o } = useIn(10);
  return (
    <div
      style={{
        position: "absolute",
        left: 90,
        right: 90,
        bottom: 330,
        opacity: o,
        fontFamily: BODY,
        fontSize: 30,
        lineHeight: 1.35,
        color: MUTED,
        borderTop: `2px solid ${ACCENT}55`,
        paddingTop: 18,
      }}
    >
      Source: {text}
    </div>
  );
};

const TextScene: React.FC<Extract<CdScene, { kind: "text" }>> = ({ big, sub, tag }) => {
  const a = useIn(0);
  const b = useIn(10);
  return (
    <AbsoluteFill style={{ padding: "0 90px", justifyContent: "center" }}>
      {tag ? (
        <div style={{ fontFamily: BODY, fontSize: 34, letterSpacing: 6, color: ACCENT, marginBottom: 36, opacity: a.o }}>
          {tag}
        </div>
      ) : null}
      <div
        style={{
          fontFamily: DISPLAY,
          fontWeight: 700,
          fontSize: 100,
          lineHeight: 1.08,
          color: TEXT,
          opacity: a.o,
          transform: `translateY(${a.y}px)`,
        }}
      >
        {big}
      </div>
      {sub ? (
        <div
          style={{
            marginTop: 44,
            fontFamily: BODY,
            fontSize: 44,
            lineHeight: 1.3,
            color: MUTED,
            opacity: b.o,
            transform: `translateY(${b.y}px)`,
          }}
        >
          {sub}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

const StatScene: React.FC<Extract<CdScene, { kind: "stat" }>> = ({ value, label, source }) => {
  const a = useIn(0);
  const b = useIn(14);
  return (
    <AbsoluteFill style={{ padding: "0 90px", justifyContent: "center" }}>
      <div
        style={{
          fontFamily: DISPLAY,
          fontWeight: 700,
          fontSize: 260,
          lineHeight: 1,
          color: ACCENT,
          opacity: a.o,
          transform: `scale(${0.9 + 0.1 * a.o})`,
          transformOrigin: "left center",
        }}
      >
        {value}
      </div>
      <div
        style={{
          marginTop: 40,
          fontFamily: DISPLAY,
          fontWeight: 700,
          fontSize: 66,
          lineHeight: 1.15,
          color: TEXT,
          opacity: b.o,
          transform: `translateY(${b.y}px)`,
        }}
      >
        {label}
      </div>
      <Source text={source} />
    </AbsoluteFill>
  );
};

const TimelineScene: React.FC<Extract<CdScene, { kind: "timeline" }>> = ({ stops, source, seconds }) => {
  const f = useCurrentFrame();
  const per = (seconds * FPS - 20) / stops.length;
  return (
    <AbsoluteFill style={{ padding: "0 90px", justifyContent: "center" }}>
      <div style={{ position: "relative", paddingLeft: 70 }}>
        <div style={{ position: "absolute", left: 17, top: 20, bottom: 20, width: 6, background: `${MUTED}44` }} />
        <div
          style={{
            position: "absolute",
            left: 17,
            top: 20,
            width: 6,
            background: ACCENT,
            height: interpolate(f, [0, seconds * FPS - 20], [0, 100], { extrapolateRight: "clamp" }) + "%",
            maxHeight: "calc(100% - 40px)",
          }}
        />
        {stops.map((s, i) => {
          const start = i * per;
          const o = interpolate(f, [start, start + 12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          const y = (1 - o) * 30;
          return (
            <div key={i} style={{ position: "relative", marginBottom: i === stops.length - 1 ? 0 : 70, opacity: o, transform: `translateY(${y}px)` }}>
              <div
                style={{
                  position: "absolute",
                  left: -70,
                  top: 24,
                  width: 40,
                  height: 40,
                  borderRadius: 20,
                  background: ACCENT,
                  boxShadow: `0 0 30px ${ACCENT}88`,
                }}
              />
              <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 120, lineHeight: 1, color: ACCENT }}>{s.label}</div>
              <div style={{ marginTop: 14, fontFamily: BODY, fontSize: 40, lineHeight: 1.3, color: TEXT }}>{s.text}</div>
            </div>
          );
        })}
      </div>
      <Source text={source} />
    </AbsoluteFill>
  );
};

export const CdReel: React.FC<CdReelProps> = ({ scenes, wordmark, footer }) => {
  ensureFonts();
  const f = useCurrentFrame();
  let t = 0;
  const drift = interpolate(f, [0, 1500], [0, 120]);
  return (
    <AbsoluteFill style={{ background: BG }}>
      <AbsoluteFill
        style={{
          background: `radial-gradient(900px 900px at 80% ${20 + drift / 10}%, ${ACCENT}1F, transparent 70%), radial-gradient(1000px 800px at 0% 100%, ${PANEL}, transparent 70%)`,
        }}
      />
      <div style={{ position: "absolute", top: 130, left: 90, fontFamily: DISPLAY, fontWeight: 700, fontSize: 36, letterSpacing: 10, color: TEXT }}>
        {wordmark}
      </div>
      {scenes.map((s, i) => {
        const from = Math.round(t * FPS);
        t += s.seconds;
        const dur = Math.round(s.seconds * FPS);
        return (
          <Sequence key={i} from={from} durationInFrames={dur}>
            {s.kind === "text" ? <TextScene {...s} /> : s.kind === "stat" ? <StatScene {...s} /> : <TimelineScene {...s} />}
          </Sequence>
        );
      })}
      <div style={{ position: "absolute", left: 90, right: 90, bottom: 190, fontFamily: BODY, fontSize: 28, color: MUTED }}>
        {footer}
      </div>
    </AbsoluteFill>
  );
};
