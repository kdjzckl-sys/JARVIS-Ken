import React from "react";
import { useCurrentFrame } from "remotion";
import { C, SANS, ramp, useLayout } from "../theme";

/** 1350-1500. Wordmark: the only centered element in the film. */
export const S7Mark: React.FC = () => {
  const f = useCurrentFrame();
  const { u, vertical } = useLayout();
  const track = (vertical ? 10 : 18) * u;
  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
      }}
    >
      <div
        style={{
          opacity: ramp(f, 6, 24),
          fontFamily: SANS,
          fontWeight: 800,
          fontSize: (vertical ? 150 : 180) * u,
          letterSpacing: track,
          paddingLeft: track,
          color: C.ink,
        }}
      >
        WARRANT
      </div>
      <div
        style={{
          height: 5 * u,
          width: (vertical ? 560 : 720) * u,
          background: C.amber,
          transform: `scaleX(${ramp(f, 24, 28)})`,
          marginTop: 18 * u,
        }}
      />
      <div
        style={{
          opacity: ramp(f, 46, 20),
          fontFamily: SANS,
          fontWeight: 500,
          fontSize: 40 * u,
          color: C.ink,
          marginTop: 44 * u,
          textAlign: "center",
          padding: `0 ${60 * u}px`,
        }}
      >
        The insurability layer for AI agents.
      </div>
      <div
        style={{
          position: "absolute",
          bottom: 72 * u,
          opacity: ramp(f, 72, 20) * 0.9,
          fontFamily: SANS,
          fontSize: 24 * u,
          color: C.dim,
        }}
      >
        Concept stage. Not a product yet.
      </div>
    </div>
  );
};
