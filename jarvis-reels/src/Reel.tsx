import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import {
  FPS,
  INTRO_SECONDS,
  outroSeconds,
  STAT_SECONDS,
  QUOTE_SECONDS,
  cardSeconds,
  readableSeconds,
  type ReelSpec,
} from "./schema";
import { Background, Chrome, AudioBed, TransitionSfx } from "./shared";
import { Intro, Outro, PointsCard, StatScene, QuoteScene } from "./templates";
import { ensureFonts } from "./fonts";

// Kick off font loading at module eval so the render is held until the faces
// are ready (no first-frame flash in the fallback font).
ensureFonts();

type Scene = { d: number; node: React.ReactNode };

/**
 * Reel — the single composition. Dispatches on `spec.template`, lays the scenes
 * on a shared timeline over a persistent background, and layers chrome + audio.
 * Registered under the id "PointsReel" for renderer back-compat.
 */
export const Reel: React.FC<ReelSpec> = (spec) => {
  const { durationInFrames } = useVideoConfig();
  const frame = useCurrentFrame();
  const progress = frame / durationInFrames;

  const introF = Math.round(INTRO_SECONDS * FPS);

  // Body scenes per template.
  const body: Scene[] = [];
  // Whether the FIRST body scene enters on a hard cut. The intro has to know,
  // because a cut needs both sides: if the hook fades out and the first card
  // hard-enters, the boundary is still a dip through the background and ffmpeg
  // scores it near zero. The hook -> first card boundary is also the single
  // most valuable cut in the reel — it is the first pattern interrupt after
  // the scroll-stopper.
  const firstHardIn =
    spec.template === "stat"
      ? Boolean(spec.stat?.hardCut)
      : spec.template === "quote"
        ? Boolean(spec.quote?.hardCut)
        : Boolean((spec.cards ?? [])[0]?.hardCut);
  // Scene lengths come from readableSeconds(), so a scene grows to fit the time
  // its own text needs to be read. Must stay in lockstep with bodySeconds() in
  // schema.ts, which computes the composition length the same way — if these two
  // disagree the scene track over- or under-fills the composition.
  if (spec.template === "stat") {
    const d = Math.round(readableSeconds(spec.stat?.label, STAT_SECONDS) * FPS);
    body.push({ d, node: <StatScene spec={spec} durationInFrames={d} /> });
  } else if (spec.template === "quote") {
    const d = Math.round(QUOTE_SECONDS * FPS);
    body.push({ d, node: <QuoteScene spec={spec} durationInFrames={d} /> });
  } else {
    const cards = spec.cards ?? [];
    cards.forEach((card, i) => {
      const d = Math.round(cardSeconds(spec, card) * FPS);
      // A cut needs BOTH sides: this scene leaves without a fade whenever the
      // next one enters on a hard cut. Fading out into the background and then
      // hard-entering still reads as a dip, not a cut.
      const hardOut = Boolean(cards[i + 1]?.hardCut);
      body.push({
        d,
        node: <PointsCard spec={spec} card={card} index={i} durationInFrames={d} hardOut={hardOut} />,
      });
    });
  }

  const bodyF = body.reduce((n, s) => n + s.d, 0);
  // Absorb rounding into the outro so the scene track fills the composition exactly.
  const outroF = Math.max(Math.round(outroSeconds(spec) * FPS), durationInFrames - introF - bodyF);

  const scenes: Scene[] = [
    { d: introF, node: <Intro spec={spec} durationInFrames={introF} hardOut={firstHardIn} /> },
    ...body,
    { d: outroF, node: <Outro spec={spec} durationInFrames={outroF} /> },
  ];

  const withAudio = spec.music !== "none";
  let cursor = 0;
  return (
    <AbsoluteFill>
      <Background brand={spec.brand} />
      {scenes.map((s, i) => {
        const from = cursor;
        cursor += s.d;
        return (
          <Sequence key={i} from={from} durationInFrames={s.d}>
            {i > 0 && withAudio ? <TransitionSfx /> : null}
            {s.node}
          </Sequence>
        );
      })}
      <Chrome brand={spec.brand} progress={progress} kicker={spec.kicker} />
      {withAudio ? <AudioBed brand={spec.brand} totalFrames={durationInFrames} /> : null}
    </AbsoluteFill>
  );
};
