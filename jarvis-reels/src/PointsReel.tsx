import React from "react";
import {
  AbsoluteFill,
  Sequence,
  Img,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import {
  BRANDS,
  FPS,
  INTRO_SECONDS,
  OUTRO_SECONDS,
  type ReelSpec,
} from "./schema";

const FONT =
  '"Helvetica Neue", Helvetica, Arial, "Segoe UI", system-ui, sans-serif';

// ── shared bits ──────────────────────────────────────────────────────────────

const Background: React.FC<{ brand: keyof typeof BRANDS; image?: string }> = ({
  brand,
  image,
}) => {
  const b = BRANDS[brand];
  const frame = useCurrentFrame();
  // Slow Ken-Burns drift on the still so static images feel alive.
  const scale = interpolate(frame, [0, 120], [1.08, 1.16], {
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill style={{ backgroundColor: b.bg }}>
      {image ? (
        <AbsoluteFill>
          <Img
            src={image}
            style={{
              width: "100%",
              height: "100%",
              objectFit: "cover",
              transform: `scale(${scale})`,
              filter: "saturate(0.9)",
            }}
          />
          {/* Darkening gradient so text always reads */}
          <AbsoluteFill
            style={{
              background: `linear-gradient(180deg, ${b.bg}E6 0%, ${b.bg}99 38%, ${b.bg}F2 100%)`,
            }}
          />
        </AbsoluteFill>
      ) : (
        <AbsoluteFill
          style={{
            background: `radial-gradient(120% 80% at 50% 18%, ${b.bgSoft} 0%, ${b.bg} 60%)`,
          }}
        />
      )}
    </AbsoluteFill>
  );
};

const Chrome: React.FC<{ brand: keyof typeof BRANDS; progress: number }> = ({
  brand,
  progress,
}) => {
  const b = BRANDS[brand];
  return (
    <>
      {/* wordmark */}
      <div
        style={{
          position: "absolute",
          top: 64,
          left: 72,
          fontFamily: FONT,
          fontSize: 30,
          fontWeight: 700,
          letterSpacing: 6,
          color: b.text,
          opacity: 0.92,
        }}
      >
        {b.wordmark}
        <span style={{ color: b.accent }}>.</span>
      </div>
      {/* progress bar */}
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

/** Word-by-word rising reveal. */
const RisingText: React.FC<{
  text: string;
  color: string;
  size: number;
  weight?: number;
  delay?: number;
  maxWidth?: number;
}> = ({ text, color, size, weight = 800, delay = 0, maxWidth = 900 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const words = text.split(" ");
  return (
    <div
      style={{
        display: "flex",
        flexWrap: "wrap",
        gap: `${size * 0.12}px ${size * 0.28}px`,
        maxWidth,
        fontFamily: FONT,
        fontSize: size,
        fontWeight: weight,
        lineHeight: 1.05,
        color,
        letterSpacing: -0.5,
      }}
    >
      {words.map((w, i) => {
        const s = spring({
          frame: frame - delay - i * 3,
          fps,
          config: { damping: 200, stiffness: 120 },
        });
        return (
          <span
            key={i}
            style={{
              display: "inline-block",
              transform: `translateY(${(1 - s) * 40}px)`,
              opacity: s,
            }}
          >
            {w}
          </span>
        );
      })}
    </div>
  );
};

// ── sections ─────────────────────────────────────────────────────────────────

const Intro: React.FC<{ spec: ReelSpec }> = ({ spec }) => {
  const b = BRANDS[spec.brand];
  return (
    <AbsoluteFill>
      <Background brand={spec.brand} />
      <AbsoluteFill
        style={{
          padding: "0 72px",
          justifyContent: "center",
          alignItems: "flex-start",
        }}
      >
        <div
          style={{
            width: 64,
            height: 6,
            backgroundColor: b.accent,
            marginBottom: 40,
            borderRadius: 6,
          }}
        />
        <RisingText text={spec.hook} color={b.text} size={104} weight={800} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Card: React.FC<{
  spec: ReelSpec;
  card: ReelSpec["cards"][number];
  index: number;
}> = ({ spec, card, index }) => {
  const b = BRANDS[spec.brand];
  return (
    <AbsoluteFill>
      <Background brand={spec.brand} image={card.image} />
      <AbsoluteFill
        style={{
          padding: "0 72px",
          justifyContent: "center",
          alignItems: "flex-start",
        }}
      >
        <div
          style={{
            fontFamily: FONT,
            fontSize: 40,
            fontWeight: 800,
            color: b.accent,
            marginBottom: 28,
          }}
        >
          {String(index + 1).padStart(2, "0")}
        </div>
        <RisingText text={card.text} color={b.text} size={82} weight={800} />
        {card.sub ? (
          <div style={{ marginTop: 28 }}>
            <RisingText
              text={card.sub}
              color={b.muted}
              size={42}
              weight={500}
              delay={6}
            />
          </div>
        ) : null}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Outro: React.FC<{ spec: ReelSpec }> = ({ spec }) => {
  const b = BRANDS[spec.brand];
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 200 } });
  return (
    <AbsoluteFill>
      <Background brand={spec.brand} />
      <AbsoluteFill
        style={{ justifyContent: "center", alignItems: "center", padding: "0 72px" }}
      >
        <div style={{ textAlign: "center", transform: `scale(${0.96 + s * 0.04})`, opacity: s }}>
          <RisingText text={spec.outro} color={b.text} size={76} weight={800} maxWidth={920} />
          <div
            style={{
              marginTop: 56,
              fontFamily: FONT,
              fontSize: 34,
              fontWeight: 700,
              letterSpacing: 8,
              color: b.accent,
            }}
          >
            {b.wordmark}
          </div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ── composition ──────────────────────────────────────────────────────────────

export const PointsReel: React.FC<ReelSpec> = (spec) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const introF = Math.round(INTRO_SECONDS * FPS);
  const outroF = Math.round(OUTRO_SECONDS * FPS);
  const cardF = Math.round((spec.secondsPerCard ?? 2.6) * FPS);
  const progress = frame / durationInFrames;

  let cursor = 0;
  return (
    <AbsoluteFill>
      <Sequence from={cursor} durationInFrames={introF}>
        <Intro spec={spec} />
      </Sequence>
      {(() => {
        cursor += introF;
        return spec.cards.map((card, i) => {
          const el = (
            <Sequence key={i} from={cursor} durationInFrames={cardF}>
              <Card spec={spec} card={card} index={i} />
            </Sequence>
          );
          cursor += cardF;
          return el;
        });
      })()}
      <Sequence from={cursor} durationInFrames={outroF}>
        <Outro spec={spec} />
      </Sequence>
      <Chrome brand={spec.brand} progress={progress} />
    </AbsoluteFill>
  );
};
