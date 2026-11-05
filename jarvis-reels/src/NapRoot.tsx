import React from "react";
import { Composition } from "remotion";
import { NapReel, NAP_FPS, napDuration, type NapReelProps } from "./NapReel";

const defaults: NapReelProps = {
  width: 1080,
  height: 1920,
  durationInFrames: 90,
  beats: [{ kind: "card", src: null, from: 0, frames: 90, camera: "static_medium", topText: "NAP TIME NETWORK" }],
  voice: [],
  captions: [],
  captionPosition: "lower_third",
  music: null,
  aiTag: "AI-generated",
};

// Separate root so the existing Root.tsx (Reel / CdReel / JarvisDemo) is untouched.
export const NapRoot: React.FC = () => (
  <Composition
    id="NapReel"
    component={NapReel}
    fps={NAP_FPS}
    width={1080}
    height={1920}
    durationInFrames={napDuration(defaults)}
    defaultProps={defaults}
    calculateMetadata={({ props }: { props: NapReelProps }) => ({
      durationInFrames: napDuration(props),
      width: props.width,
      height: props.height,
    })}
  />
);
