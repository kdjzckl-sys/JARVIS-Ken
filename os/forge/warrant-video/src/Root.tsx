import React from "react";
import { Composition } from "remotion";
import { TOTAL_FRAMES, Warrant } from "./Warrant";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Warrant" component={Warrant} durationInFrames={TOTAL_FRAMES} fps={30} width={1920} height={1080} />
    <Composition id="WarrantVertical" component={Warrant} durationInFrames={TOTAL_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
