import React from "react";
import { useCurrentFrame } from "remotion";
import { C, Column, MONO, Reveal, SANS, Source, ramp, useLayout } from "../theme";

/** 330–570. Insurance excludes AI as of 2026-01-01. */
export const S3Coverage: React.FC = () => {
  const f = useCurrentFrame();
  const { u, vertical } = useLayout();
  const forms = ["CG 40 47", "CG 40 48"];
  return (
    <>
      <Column>
        <Reveal at={6}>
          <div style={{ fontFamily: SANS, fontSize: 36 * u, color: C.dim }}>Since January 1, 2026</div>
        </Reveal>
        <Reveal at={18}>
          <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: (vertical ? 66 : 80) * u, lineHeight: 1.1, letterSpacing: -1.5 * u, color: C.ink, marginTop: 20 * u, maxWidth: 1400 * u }}>
            Insurers can now write AI
            <br />
            out of business policies.
          </div>
        </Reveal>
        <div style={{ display: "flex", gap: 24 * u, marginTop: 48 * u }}>
          {forms.map((form, i) => {
            const p = ramp(f, 60 + i * 12, 16);
            return (
              <div
                key={form}
                style={{
                  opacity: p,
                  transform: `scale(${0.94 + 0.06 * p})`,
                  border: `${2 * u}px solid ${C.amber}`,
                  color: C.amber,
                  padding: `${14 * u}px ${26 * u}px`,
                  borderRadius: 6 * u,
                  fontFamily: MONO,
                  fontWeight: 500,
                  fontSize: 32 * u,
                }}
              >
                ISO {form}
              </div>
            );
          })}
        </div>
        <Reveal at={120}>
          <div style={{ fontFamily: SANS, fontSize: 38 * u, lineHeight: 1.35, color: C.ink, marginTop: 56 * u, maxWidth: 1180 * u }}>
            Getting coverage back takes proof of controls.
          </div>
        </Reveal>
        <Reveal at={160}>
          <div style={{ fontFamily: SANS, fontSize: 38 * u, lineHeight: 1.35, color: C.dim, marginTop: 10 * u, maxWidth: 1180 * u }}>
            That proof doesn’t exist yet.
          </div>
        </Reveal>
      </Column>
      <Source at={70}>Source: ISO optional AI exclusion endorsements CG 40 47 / CG 40 48, effective 2026-01-01</Source>
    </>
  );
};
