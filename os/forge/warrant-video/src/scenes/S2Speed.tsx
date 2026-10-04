import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { C, Column, Reveal, SANS, Source, ramp, useLayout } from "../theme";

/** 150–330. Offense moves in seconds: 8 hours (2022) struck, 22 seconds (2026). */
export const S2Speed: React.FC = () => {
  const f = useCurrentFrame();
  const { u, vertical } = useLayout();
  const strike = ramp(f, 46, 22);
  const big = (vertical ? 150 : 190) * u;
  const secs = Math.round(interpolate(ramp(f, 72, 40), [0, 1], [0, 22]));
  return (
    <>
      <Column>
        <Reveal at={6}>
          <div style={{ fontFamily: SANS, fontSize: 36 * u, color: C.dim, maxWidth: 900 * u, lineHeight: 1.3 }}>
            Time from a break-in to handing access to a second attacker group
          </div>
        </Reveal>
        <div style={{ marginTop: 40 * u, display: "flex", flexDirection: vertical ? "column" : "row", alignItems: vertical ? "flex-start" : "baseline", gap: (vertical ? 24 : 96) * u }}>
          <Reveal at={18}>
            <div>
              <div style={{ position: "relative", display: "inline-block", whiteSpace: "nowrap", fontFamily: SANS, fontWeight: 700, fontSize: big * 0.55, color: C.dim, letterSpacing: -2 * u, lineHeight: 1, fontVariantNumeric: "tabular-nums" }}>
                8+ hours
                <div style={{ position: "absolute", left: -6 * u, top: "50%", height: 6 * u, width: `calc(${strike * 100}% + ${12 * strike * u}px)`, background: C.amber }} />
              </div>
              <div style={{ fontFamily: SANS, fontSize: 26 * u, color: C.dim, marginTop: 6 * u }}>2022</div>
            </div>
          </Reveal>
          <div style={{ opacity: ramp(f, 72, 14) }}>
            <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: big, whiteSpace: "nowrap", color: C.ink, letterSpacing: -5 * u, lineHeight: 1, fontVariantNumeric: "tabular-nums" }}>
              {secs} seconds
            </div>
            <div style={{ fontFamily: SANS, fontSize: 26 * u, color: C.amber, marginTop: 12 * u }}>2026 median</div>
          </div>
        </div>
        <Reveal at={124}>
          <div style={{ fontFamily: SANS, fontSize: 40 * u, color: C.ink, marginTop: 56 * u }}>No human approves anything that fast.</div>
        </Reveal>
      </Column>
      <Source at={90}>Source: Mandiant M-Trends 2026</Source>
    </>
  );
};
