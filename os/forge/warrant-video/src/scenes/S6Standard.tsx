import React from "react";
import { useCurrentFrame } from "remotion";
import { C, Column, Reveal, SANS, ramp, useLayout } from "../theme";

const STEPS = [
  "Every deployment adds to a shared record of which agent actions led to losses.",
  "Insurers price against that record.",
  "The goal: “WARRANT-attested” becomes what coverage asks for.",
];

/** 1170-1350. The moat: deployment data becomes the underwriting standard. */
export const S6Standard: React.FC = () => {
  const f = useCurrentFrame();
  const { u, vertical } = useLayout();
  return (
    <Column>
      {STEPS.map((s, i) => {
        const at = 8 + i * 44;
        const p = ramp(f, at, 18);
        const last = i === STEPS.length - 1;
        return (
          <div key={s} style={{ display: "flex", gap: 32 * u, alignItems: "stretch", marginTop: i ? 36 * u : 0 }}>
            <div
              style={{
                flex: "none",
                width: 4 * u,
                background: last ? C.amber : C.faint,
                transform: `scaleY(${p})`,
                transformOrigin: "top",
              }}
            />
            <Reveal at={at}>
              <div
                style={{
                  fontFamily: SANS,
                  fontWeight: last ? 600 : 500,
                  fontSize: (last ? 50 : 42) * u * (vertical ? 0.92 : 1),
                  lineHeight: 1.25,
                  color: last ? C.ink : C.dim,
                  maxWidth: (last ? 1560 : 1300) * u,
                  padding: `${4 * u}px 0`,
                }}
              >
                {s}
              </div>
            </Reveal>
          </div>
        );
      })}
    </Column>
  );
};
