/**
 * JarvisDemo.tsx — the JARVIS demo reel.
 *
 * 1080x1350 (4:5, the tallest LinkedIn renders in-feed), 30fps, ~42s.
 *
 * Every moving frame is real footage of the live local surfaces, captured by
 * bin/demo-video/capture.mjs. Nothing here is mocked, re-created or generated —
 * if a surface wasn't running, it isn't in the film.
 *
 * The footage is shown cover-cropped and slightly over-scaled rather than fit to
 * width: a 1920px dashboard letterboxed into a 1080px frame renders its 13px UI text
 * at ~4px on a phone, which is a picture of a dashboard rather than a demo of one.
 * The captions carry the argument; the footage carries the proof.
 */
import React from "react";
import {
  AbsoluteFill,
  OffthreadVideo,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { DEMO_FONT_CSS } from "./demoFonts";
import { CLIPS, type ClipName } from "./demoClips";

export const DEMO_FPS = 30;
export const DEMO_W = 1080;
export const DEMO_H = 1350;

/** Scene lengths in frames. Sum = total runtime. */
const S = {
  open: 160,
  turn: 110,
  orb: 300,
  dash: 280,
  markets: 200,
  close: 210,
} as const;

export const DEMO_DURATION =
  S.open + S.turn + S.orb + S.dash + S.markets + S.close; // 1260 = 42.0s

// Palette lifted from the JARVIS UI itself so the film and the product match.
const C = {
  bg: "#08070a",
  ink: "#f4efe6",
  amber: "#e9b03e",
  dim: "#8b8378",
};

const DISPLAY = `"Space Grotesk", "Segoe UI", system-ui, sans-serif`;
const BODY = `"Inter", "Segoe UI", system-ui, sans-serif`;

// ---------- primitives ----------

/** Fade + rise, spring-eased. `delay` is in frames from the sequence start. */
const Rise: React.FC<{
  delay?: number;
  y?: number;
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({ delay = 0, y = 20, children, style }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({
    frame: frame - delay,
    fps,
    config: { damping: 200, mass: 0.7 },
  });
  return (
    <div
      style={{ opacity: s, transform: `translateY(${(1 - s) * y}px)`, ...style }}
    >
      {children}
    </div>
  );
};

/** Holds children, then fades them out over the last `out` frames of `dur`. */
const HoldOut: React.FC<{
  dur: number;
  out?: number;
  children: React.ReactNode;
}> = ({ dur, out = 18, children }) => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [dur - out, dur], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return <div style={{ opacity: o }}>{children}</div>;
};

const Kicker: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <div
    style={{
      fontFamily: BODY,
      fontSize: 21,
      fontWeight: 500,
      letterSpacing: "0.34em",
      textTransform: "uppercase",
      color: C.amber,
      marginBottom: 22,
    }}
  >
    {children}
  </div>
);

/**
 * Real footage, cover-cropped into the 4:5 frame with a slow drift.
 * `dur` must be passed explicitly: useVideoConfig().durationInFrames reports the
 * whole composition inside a <Sequence>, not the sequence's own length.
 */
const Footage: React.FC<{
  clip: ClipName;
  dur: number;
  focus?: [number, number]; // horizontal pan, -1 = hard left … 1 = hard right
  zoom?: [number, number];
}> = ({ clip, dur, focus = [0, 0], zoom = [1.04, 1.12] }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const p = dur > 1 ? Math.min(1, frame / (dur - 1)) : 0;

  const z = interpolate(p, [0, 1], zoom);
  const fx = interpolate(p, [0, 1], focus);

  const cover = DEMO_H / 1080; // 1.25 — fill the frame height from a 1080p source
  const vw = 1920 * cover * z;
  const vh = 1080 * cover * z;
  const dx = (-fx * Math.max(0, vw - DEMO_W)) / 2;

  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: C.bg }}>
      <OffthreadVideo
        src={staticFile(CLIPS[clip].src)}
        trimBefore={Math.round(CLIPS[clip].startAt * fps)}
        muted
        style={{
          position: "absolute",
          width: vw,
          height: vh,
          left: DEMO_W / 2,
          top: DEMO_H / 2,
          transform: `translate(-50%, -50%) translateX(${dx}px)`,
        }}
      />
    </AbsoluteFill>
  );
};

/** Top and bottom gradients so caption type stays legible over a busy dashboard. */
const Scrim: React.FC = () => (
  <AbsoluteFill
    style={{
      // The lower stop has to reach effectively opaque by ~72%: the caption block
      // sits at 78–92% of frame height, and dashboard text bleeding through display
      // type is the single thing that makes a screen-recording reel look amateur.
      background: `linear-gradient(to bottom,
        rgba(8,7,10,0.94) 0%,
        rgba(8,7,10,0.55) 13%,
        rgba(8,7,10,0.00) 30%,
        rgba(8,7,10,0.00) 42%,
        rgba(8,7,10,0.86) 62%,
        rgba(8,7,10,0.98) 72%,
        ${C.bg} 80%,
        ${C.bg} 100%)`,
    }}
  />
);

/** A hairline amber rule that draws itself. */
const Rule: React.FC<{ delay?: number; w?: number }> = ({
  delay = 0,
  w = 88,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - delay, fps, config: { damping: 200 } });
  return (
    <div
      style={{
        width: w * s,
        height: 2,
        backgroundColor: C.amber,
        opacity: 0.85,
        marginBottom: 26,
      }}
    />
  );
};

// ---------- scenes ----------

const TitleCard: React.FC<{
  lines: string[];
  dur: number;
  size?: number;
  delay?: number;
  rule?: boolean;
}> = ({ lines, dur, size = 62, delay = 0, rule = true }) => (
  <AbsoluteFill
    style={{
      backgroundColor: C.bg,
      justifyContent: "center",
      alignItems: "flex-start",
      padding: "0 96px",
    }}
  >
    <HoldOut dur={dur}>
      {rule && <Rule delay={delay} />}
      {lines.map((l, i) => (
        <Rise key={l} delay={delay + 10 + i * 13}>
          <div
            style={{
              fontFamily: DISPLAY,
              fontWeight: 700,
              fontSize: size,
              lineHeight: 1.22,
              letterSpacing: "-0.018em",
              color: C.ink,
              marginBottom: 12,
            }}
          >
            {l}
          </div>
        </Rise>
      ))}
    </HoldOut>
  </AbsoluteFill>
);

/** Caption block pinned to the lower third, over the scrim. */
const Caption: React.FC<{
  kicker?: string;
  lines: string[];
  dur: number;
  delay?: number;
  size?: number;
}> = ({ kicker, lines, dur, delay = 0, size = 46 }) => (
  <AbsoluteFill
    style={{
      justifyContent: "flex-end",
      alignItems: "flex-start",
      padding: "0 84px 104px",
    }}
  >
    <HoldOut dur={dur}>
      {kicker && (
        <Rise delay={delay}>
          <Kicker>{kicker}</Kicker>
        </Rise>
      )}
      {lines.map((l, i) => (
        <Rise key={l} delay={delay + 9 + i * 11}>
          <div
            style={{
              fontFamily: DISPLAY,
              fontWeight: 700,
              fontSize: size,
              lineHeight: 1.24,
              letterSpacing: "-0.015em",
              color: C.ink,
            }}
          >
            {l}
          </div>
        </Rise>
      ))}
    </HoldOut>
  </AbsoluteFill>
);

/** One counting stat. Numbers are measured off the repo, not rounded for effect. */
const Stat: React.FC<{ value: number; label: string; delay: number }> = ({
  value,
  label,
  delay,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({
    frame: frame - delay,
    fps,
    config: { damping: 200, mass: 0.9 },
  });
  const n = Math.round(interpolate(s, [0, 1], [0, value]));
  return (
    <div style={{ opacity: s, transform: `translateY(${(1 - s) * 14}px)` }}>
      <div
        style={{
          fontFamily: DISPLAY,
          fontWeight: 700,
          fontSize: 62,
          lineHeight: 1,
          color: C.ink,
          letterSpacing: "-0.02em",
        }}
      >
        {n.toLocaleString("en-US")}
      </div>
      <div
        style={{
          fontFamily: BODY,
          fontWeight: 500,
          fontSize: 19,
          letterSpacing: "0.22em",
          textTransform: "uppercase",
          color: C.dim,
          marginTop: 10,
        }}
      >
        {label}
      </div>
    </div>
  );
};

const StatGrid: React.FC<{ dur: number; delay: number }> = ({ dur, delay }) => (
  <AbsoluteFill
    style={{
      justifyContent: "flex-end",
      alignItems: "flex-start",
      padding: "0 84px 96px",
    }}
  >
    <HoldOut dur={dur}>
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "1fr 1fr",
          rowGap: 44,
          columnGap: 40,
          width: 780,
        }}
      >
        <Stat value={1451} label="commits" delay={delay} />
        <Stat value={34} label="agents" delay={delay + 8} />
        <Stat value={15} label="autonomous loops" delay={delay + 16} />
        <Stat value={115} label="days" delay={delay + 24} />
      </div>
    </HoldOut>
  </AbsoluteFill>
);

// ---------- the film ----------

export const JarvisDemo: React.FC = () => {
  let at = 0;
  const cue = (len: number) => {
    const from = at;
    at += len;
    return from;
  };

  const openAt = cue(S.open);
  const turnAt = cue(S.turn);
  const orbAt = cue(S.orb);
  const dashAt = cue(S.dash);
  const marketsAt = cue(S.markets);
  const closeAt = cue(S.close);

  return (
    <AbsoluteFill style={{ backgroundColor: C.bg }}>
      <style>{DEMO_FONT_CSS}</style>

      {/* 1 — the problem, in his own words */}
      <Sequence from={openAt} durationInFrames={S.open}>
        <TitleCard
          dur={S.open}
          size={54}
          lines={[
            "Two companies.",
            "A 3.9. An internship.",
            "The ones I wasn't touching",
            "kept running as tabs in my head.",
          ]}
        />
      </Sequence>

      {/* 2 — the turn */}
      <Sequence from={turnAt} durationInFrames={S.turn}>
        <TitleCard
          dur={S.turn}
          size={60}
          rule={false}
          lines={["So I built the thing", "that closes them."]}
        />
      </Sequence>

      {/* 3 — the command bridge. A slow pull-back on the orb.
          NOT a pan to the fleet roster on the left: at cover scale a 4:5 window only
          ever sees ~45% of a 16:9 source, so panning between the roster and the orb
          spends its middle seconds crossing empty background. Hold the hero instead. */}
      <Sequence from={orbAt} durationInFrames={S.orb}>
        <Footage clip="orb" dur={S.orb} focus={[0.02, -0.06]} zoom={[1.28, 1.06]} />
        <Scrim />
        <AbsoluteFill style={{ padding: "78px 84px 0" }}>
          <Rise delay={8}>
            <Kicker>JARVIS · command bridge</Kicker>
          </Rise>
        </AbsoluteFill>
        <StatGrid dur={S.orb} delay={46} />
      </Sequence>

      {/* 4 — what it actually does, and where it stops */}
      <Sequence from={dashAt} durationInFrames={S.dash}>
        {/* Held hard-left so the goal cards start at their own left edge — a crop
            that slices titles mid-sentence reads as broken, not as depth. */}
        <Footage clip="dash" dur={S.dash} focus={[-0.92, -0.84]} zoom={[1.05, 1.14]} />
        <Scrim />
        <Sequence durationInFrames={140}>
          <Caption
            dur={140}
            kicker="the fleet"
            lines={["Fifteen loops, grinding on", "goals I set once."]}
          />
        </Sequence>
        <Sequence from={140} durationInFrames={S.dash - 140}>
          <Caption
            dur={S.dash - 140}
            kicker="the gate"
            lines={["Every one of them", "stops at a human."]}
          />
        </Sequence>
      </Sequence>

      {/* 5 — grounded, not guessing */}
      <Sequence from={marketsAt} durationInFrames={S.markets}>
        {/* Push in on the right column — Kenny's written market read. The centre of
            this page is a news tape, and a crop of a news tape is just truncated
            headlines; the agent's own written analysis is the thing worth showing. */}
        <Footage
          clip="markets"
          dur={S.markets}
          focus={[1, 1]}
          zoom={[1.4, 1.62]}
        />
        <Scrim />
        <Caption
          dur={S.markets}
          kicker="context"
          lines={["It reads the tape", "before it answers."]}
        />
      </Sequence>

      {/* 6 — the honest close */}
      <Sequence from={closeAt} durationInFrames={S.close}>
        <TitleCard
          dur={S.close}
          size={64}
          lines={["Autonomy is easy to demo.", "It's expensive to trust."]}
        />
        <AbsoluteFill
          style={{
            justifyContent: "flex-end",
            alignItems: "flex-start",
            padding: "0 96px 104px",
          }}
        >
          <Rise delay={92}>
            <div
              style={{
                fontFamily: BODY,
                fontWeight: 500,
                fontSize: 21,
                letterSpacing: "0.34em",
                textTransform: "uppercase",
                color: C.dim,
              }}
            >
              JARVIS · September 2026
            </div>
          </Rise>
        </AbsoluteFill>
      </Sequence>
    </AbsoluteFill>
  );
};
