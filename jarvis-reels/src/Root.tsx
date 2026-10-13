import React from "react";
import { Composition } from "remotion";
import { Reel } from "./Reel";
import { CdReel, cdDuration } from "./CdReel";
import { CD_CLOCK, CD_NOAPI, CD_EARLYWARNING } from "./cdReels";
import {
  JarvisDemo,
  DEMO_FPS,
  DEMO_W,
  DEMO_H,
  DEMO_DURATION,
} from "./JarvisDemo";
import {
  reelSchema,
  durationInFramesFor,
  FPS,
  WIDTH,
  HEIGHT,
  type ReelSpec,
} from "./schema";

const defaultSpec: ReelSpec = {
  brand: "auctus",
  template: "points",
  hook: "Your team loses 9 hours a week to copy-paste.",
  cards: [
    { text: "Every quote re-typed by hand.", sub: "Same data, three systems." },
    { text: "Follow-ups that never get sent.", sub: "The lead goes cold." },
    { text: "A report nobody has time to build.", sub: "So the decision waits." },
  ],
  outro: "We wire the agent that does it while you sleep.",
  secondsPerCard: 2.6,
  music: "brand",
  caption: "",
  hashtags: [],
};

export const RemotionRoot: React.FC = () => {
  return (
    <>
      {/* The JARVIS demo reel — real captured footage, no spec/props. Rendered by
          bin/demo-video/build.mjs, not by render.mjs (which targets PointsReel). */}
      <Composition
        id="JarvisDemo"
        component={JarvisDemo}
        fps={DEMO_FPS}
        width={DEMO_W}
        height={DEMO_H}
        durationInFrames={DEMO_DURATION}
      />
    <Composition
      id="PointsReel"
      component={Reel}
      schema={reelSchema}
      defaultProps={defaultSpec}
      fps={FPS}
      width={WIDTH}
      height={HEIGHT}
      durationInFrames={durationInFramesFor(defaultSpec)}
      calculateMetadata={({ props }: { props: ReelSpec }) => ({
        durationInFrames: durationInFramesFor(props),
      })}
    />
      {([["CdClock", CD_CLOCK], ["CdNoApi", CD_NOAPI], ["CdEarlyWarning", CD_EARLYWARNING]] as const).map(([id, p]) => (
        <Composition key={id} id={id} component={CdReel} fps={30} width={1080} height={1920} defaultProps={p} durationInFrames={cdDuration(p)} />
      ))}
    </>
  );
};
