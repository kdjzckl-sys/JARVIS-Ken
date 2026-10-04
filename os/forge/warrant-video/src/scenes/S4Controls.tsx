import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { C, Column, Reveal, SANS, Source, ramp, useLayout } from "../theme";

/** 570–750. IBM: 97% of orgs with an AI-model incident had no AI access controls. */
export const S4Controls: React.FC = () => {
  const f = useCurrentFrame();
  const { u, vertical } = useLayout();
  const n = Math.round(interpolate(ramp(f, 10, 46), [0, 1], [0, 97]));
  return (
    <>
      <Column>
        <div style={{ display: "flex", flexDirection: vertical ? "column" : "row", alignItems: vertical ? "flex-start" : "center", gap: (vertical ? 20 : 72) * u }}>
          <div style={{ opacity: ramp(f, 6, 12), fontFamily: SANS, fontWeight: 800, fontSize: (vertical ? 240 : 280) * u, lineHeight: 0.9, letterSpacing: -10 * u, color: C.amber, fontVariantNumeric: "tabular-nums", minWidth: vertical ? undefined : 560 * u }}>
            {n}%
          </div>
          <Reveal at={40}>
            <div style={{ fontFamily: SANS, fontWeight: 500, fontSize: 44 * u, lineHeight: 1.25, color: C.ink, maxWidth: 820 * u }}>
              of organizations hit by an AI-model incident had no access controls on their AI.
            </div>
          </Reveal>
        </div>
        <Reveal at={104}>
          <div style={{ fontFamily: SANS, fontSize: 38 * u, color: C.dim, marginTop: 64 * u }}>Nobody checked what the agent was allowed to do.</div>
        </Reveal>
      </Column>
      <Source at={60}>Source: IBM, 2025</Source>
    </>
  );
};
