import React from "react";
import { AbsoluteFill, Sequence } from "remotion";
import { FONT_CSS } from "./fonts.gen";
import { C, SceneFade } from "./theme";
import { S1Agents } from "./scenes/S1Agents";
import { S2Speed } from "./scenes/S2Speed";
import { S3Coverage } from "./scenes/S3Coverage";
import { S4Controls } from "./scenes/S4Controls";
import { S5Ledger } from "./scenes/S5Ledger";
import { S6Standard } from "./scenes/S6Standard";
import { S7Mark } from "./scenes/S7Mark";

/** Frame ranges at 30fps; 1500 frames = 50s. */
export const SCENES: [number, number, React.FC][] = [
  [0, 150, S1Agents],
  [150, 330, S2Speed],
  [330, 570, S3Coverage],
  [570, 750, S4Controls],
  [750, 1170, S5Ledger],
  [1170, 1350, S6Standard],
  [1350, 1500, S7Mark],
];
export const TOTAL_FRAMES = 1500;

export const Warrant: React.FC = () => (
  <AbsoluteFill style={{ background: C.bg }}>
    <style>{FONT_CSS}</style>
    {SCENES.map(([from, to, Scene]) => (
      <Sequence key={from} from={from} durationInFrames={to - from}>
        <SceneFade dur={to - from}>
          <Scene />
        </SceneFade>
      </Sequence>
    ))}
  </AbsoluteFill>
);
