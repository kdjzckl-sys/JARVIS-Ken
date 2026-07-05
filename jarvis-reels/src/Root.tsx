import React from "react";
import { Composition } from "remotion";
import { Reel } from "./Reel";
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
  );
};
