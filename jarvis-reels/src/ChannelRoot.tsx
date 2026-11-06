import React from "react";
import { Composition } from "remotion";
import { ChannelEpisode, CH_FPS, channelDuration, type ChannelProps } from "./ChannelEpisode";

const defaults: ChannelProps = {
  width: 1920,
  height: 1080,
  durationInFrames: 60,
  title: "Channel episode",
  sections: [{ id: "s1", pass: "intro", from: 0, frames: 60, audio: null, elements: [{ kind: "title_card", title: "Manual. AI. Both." }] }],
  disclosure: { label: "AI voice / AI-assisted" },
  synthetic: true,
};

// Separate root so the existing Root.tsx / NapRoot.tsx stay untouched.
export const ChannelRoot: React.FC = () => (
  <Composition
    id="ChannelEpisode"
    component={ChannelEpisode}
    fps={CH_FPS}
    width={1920}
    height={1080}
    durationInFrames={channelDuration(defaults)}
    defaultProps={defaults}
    calculateMetadata={({ props }: { props: ChannelProps }) => ({
      durationInFrames: channelDuration(props),
      width: props.width,
      height: props.height,
    })}
  />
);
