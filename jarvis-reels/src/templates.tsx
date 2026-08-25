import React from "react";
import { AbsoluteFill } from "remotion";
import { BRANDS, type ReelSpec } from "./schema";
import { RisingText, SceneWrap, ImageLayer, SAFE_TOP, SAFE_BOTTOM } from "./shared";
import { displayStack, bodyStack } from "./fonts";

/** Fraunces reads best at 600; Space Grotesk at 700. */
const displayWeight = (brand: ReelSpec["brand"]) => (brand === "auctus" ? 600 : 700);

/**
 * The text column. Centres content inside Instagram's SAFE AREA rather than
 * inside the raw 1080x1920 frame — the optical centre of what a viewer can
 * actually see sits ~135px above the geometric centre, because the bottom
 * fifth is under the caption block. A tall card centred on the raw frame runs
 * its last lines underneath Instagram's own UI.
 */
const LeftPad: React.FC<{ children: React.ReactNode; pad?: number }> = ({ children, pad = 72 }) => (
  <AbsoluteFill
    style={{
      padding: `${SAFE_TOP}px ${pad}px ${SAFE_BOTTOM}px`,
      justifyContent: "center",
      alignItems: "flex-start",
    }}
  >
    {children}
  </AbsoluteFill>
);

// ── intro (hook) — shared by every template ────────────────────────────────
export const Intro: React.FC<{ spec: ReelSpec; durationInFrames: number }> = ({ spec, durationInFrames }) => {
  const b = BRANDS[spec.brand];
  return (
    <SceneWrap durationInFrames={durationInFrames}>
      <LeftPad>
        <div style={{ width: 64, height: 6, backgroundColor: b.accent, marginBottom: 40, borderRadius: 6 }} />
        <RisingText
          text={spec.hook}
          color={b.text}
          size={100}
          fontFamily={displayStack(spec.brand)}
          weight={displayWeight(spec.brand)}
          // Format spec, first non-negotiable: the hook resolves at frame 0.
          // The 3-frame word stagger made that impossible and silently
          // truncated long hooks before the intro cut. See RisingText.stagger.
          stagger={0}
        />
      </LeftPad>
    </SceneWrap>
  );
};

// ── points: one numbered card ──────────────────────────────────────────────
export const PointsCard: React.FC<{
  spec: ReelSpec;
  card: NonNullable<ReelSpec["cards"]>[number];
  index: number;
  durationInFrames: number;
}> = ({ spec, card, index, durationInFrames }) => {
  const b = BRANDS[spec.brand];
  return (
    <>
      <ImageLayer brand={spec.brand} image={card.image} durationInFrames={durationInFrames} />
      <SceneWrap durationInFrames={durationInFrames}>
        <LeftPad>
          <div
            style={{
              fontFamily: bodyStack,
              fontSize: 38,
              fontWeight: 700,
              color: b.accent,
              marginBottom: 26,
              letterSpacing: 2,
            }}
          >
            {String(index + 1).padStart(2, "0")}
          </div>
          <RisingText
            text={card.text}
            color={b.text}
            size={80}
            fontFamily={displayStack(spec.brand)}
            weight={displayWeight(spec.brand)}
          />
          {card.sub ? (
            <div style={{ marginTop: 26 }}>
              <RisingText text={card.sub} color={b.muted} size={40} fontFamily={bodyStack} weight={500} delay={6} />
            </div>
          ) : null}
        </LeftPad>
      </SceneWrap>
    </>
  );
};

// ── stat: one big number punch ─────────────────────────────────────────────
export const StatScene: React.FC<{ spec: ReelSpec; durationInFrames: number }> = ({ spec, durationInFrames }) => {
  const b = BRANDS[spec.brand];
  const st = spec.stat!;
  return (
    <>
      <ImageLayer brand={spec.brand} image={st.image} durationInFrames={durationInFrames} />
      <SceneWrap durationInFrames={durationInFrames}>
        <LeftPad>
          <RisingText
            text={st.value}
            color={b.accent}
            size={200}
            fontFamily={displayStack(spec.brand)}
            weight={displayWeight(spec.brand)}
            lineHeight={0.98}
            maxWidth={936}
          />
          <div style={{ marginTop: 24 }}>
            <RisingText
              text={st.label}
              color={b.text}
              size={62}
              fontFamily={displayStack(spec.brand)}
              weight={displayWeight(spec.brand)}
              delay={8}
              maxWidth={880}
            />
          </div>
          {st.source ? (
            <div style={{ marginTop: 22 }}>
              <RisingText text={st.source} color={b.muted} size={32} fontFamily={bodyStack} weight={500} delay={14} />
            </div>
          ) : null}
        </LeftPad>
      </SceneWrap>
    </>
  );
};

// ── quote: a POV line ──────────────────────────────────────────────────────
export const QuoteScene: React.FC<{ spec: ReelSpec; durationInFrames: number }> = ({ spec, durationInFrames }) => {
  const b = BRANDS[spec.brand];
  const q = spec.quote!;
  return (
    <>
      <ImageLayer brand={spec.brand} image={q.image} durationInFrames={durationInFrames} />
      <SceneWrap durationInFrames={durationInFrames}>
        <LeftPad pad={84}>
          <div
            style={{
              fontFamily: displayStack(spec.brand),
              fontSize: 200,
              lineHeight: 0.5,
              fontWeight: displayWeight(spec.brand),
              color: b.accent,
              opacity: 0.55,
              marginBottom: 6,
            }}
          >
            &ldquo;
          </div>
          <RisingText
            text={q.text}
            color={b.text}
            size={72}
            fontFamily={displayStack(spec.brand)}
            weight={displayWeight(spec.brand)}
            maxWidth={900}
            lineHeight={1.16}
          />
          {q.attribution ? (
            <div style={{ marginTop: 40 }}>
              <RisingText text={`— ${q.attribution}`} color={b.muted} size={36} fontFamily={bodyStack} weight={500} delay={10} />
            </div>
          ) : null}
        </LeftPad>
      </SceneWrap>
    </>
  );
};

// ── outro (CTA) — shared by every template ─────────────────────────────────
export const Outro: React.FC<{ spec: ReelSpec; durationInFrames: number }> = ({ spec, durationInFrames }) => {
  const b = BRANDS[spec.brand];
  return (
    <SceneWrap durationInFrames={durationInFrames} slide={false}>
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", padding: "0 72px" }}>
        <div style={{ textAlign: "center" }}>
          <RisingText
            text={spec.outro}
            color={b.text}
            size={74}
            fontFamily={displayStack(spec.brand)}
            weight={displayWeight(spec.brand)}
            maxWidth={920}
            align="center"
          />
          <div
            style={{
              marginTop: 52,
              fontFamily: bodyStack,
              fontSize: 32,
              fontWeight: 700,
              letterSpacing: 8,
              color: b.accent,
            }}
          >
            {b.wordmark}
          </div>
        </div>
      </AbsoluteFill>
    </SceneWrap>
  );
};
