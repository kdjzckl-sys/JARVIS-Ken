import React from "react";
import { useCurrentFrame } from "remotion";
import { C, Column, Reveal, SANS, ramp, useLayout } from "../theme";

const ACTS = ["Pay an invoice.", "Email a customer.", "Change a record."];

/** 0–150. Agents now act, not just answer. */
export const S1Agents: React.FC = () => {
  const f = useCurrentFrame();
  const { u, vertical } = useLayout();
  return (
    <Column>
      <Reveal at={8}>
        <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: (vertical ? 70 : 84) * u, lineHeight: 1.08, letterSpacing: -1.5 * u, color: C.ink }}>
          AI agents stopped
          <br />
          answering questions.
        </div>
      </Reveal>
      <Reveal at={34}>
        <div style={{ fontFamily: SANS, fontSize: 40 * u, color: C.dim, marginTop: 36 * u }}>Now they take actions.</div>
      </Reveal>
      <div style={{ marginTop: 44 * u, display: "flex", flexDirection: vertical ? "column" : "row", gap: (vertical ? 18 : 44) * u }}>
        {ACTS.map((a, i) => {
          const p = ramp(f, 58 + i * 14, 16);
          return (
            <div key={a} style={{ display: "flex", alignItems: "center", gap: 16 * u, opacity: p }}>
              <div style={{ width: 12 * u, height: 12 * u, borderRadius: 99, background: C.amber, transform: `scale(${p})` }} />
              <div style={{ fontFamily: SANS, fontWeight: 500, fontSize: 36 * u, color: C.ink }}>{a}</div>
            </div>
          );
        })}
      </div>
    </Column>
  );
};
