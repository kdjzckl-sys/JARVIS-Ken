import React from "react";
import { useCurrentFrame } from "remotion";
import { C, MONO, Reveal, SANS, ramp, useLayout } from "../theme";

type Row = { agent: string; action: string; allowed: boolean };

const ROWS: Row[] = [
  { agent: "Billing agent", action: "Pay vendor invoice, $4,200", allowed: true },
  { agent: "Support agent", action: "Reply to one customer email", allowed: true },
  { agent: "Support agent", action: "Export 8,400 customer records", allowed: false },
  { agent: "CRM agent", action: "Update one contact record", allowed: true },
];

/** FNV-1a 32-bit. Real chaining: each entry hashes the previous hash plus its own content. */
const fnv = (s: string) => {
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  return h.toString(16).padStart(8, "0");
};
const chain = (rows: Row[]) => {
  let prev = "00000000";
  return rows.map((r) => (prev = fnv(prev + r.agent + r.action + String(r.allowed))));
};

const ROW_AT = [70, 112, 154, 196];
const TAMPER_AT = 290; // entry 1 gets quietly edited after the fact
const TAMPERED: Row[] = ROWS.map((r, i) => (i === 0 ? { ...r, action: "Pay vendor invoice, $42,000" } : r));
const GOOD = chain(ROWS);
const BAD = chain(TAMPERED);

/** 750-1170. The product: authorize each action, chain it into a log, show tampering is visible. */
export const S5Ledger: React.FC = () => {
  const f = useCurrentFrame();
  const { u, vertical, margin } = useLayout();
  const tampered = f >= TAMPER_AT;
  // Fingerprints flip to their recomputed values one row at a time, top to bottom.
  const flipAt = (i: number) => TAMPER_AT + 14 + i * 8;
  const rows = tampered ? TAMPERED : ROWS;

  return (
    <div style={{ position: "absolute", left: margin, right: margin, top: (vertical ? 200 : 120) * u }}>
      <Reveal at={4}>
        <div
          style={{
            fontFamily: SANS,
            fontWeight: 600,
            fontSize: (vertical ? 54 : 60) * u,
            lineHeight: 1.12,
            letterSpacing: -1 * u,
            color: C.ink,
            maxWidth: 1500 * u,
          }}
        >
          WARRANT checks every agent action before it runs, then writes it to a log nobody can quietly edit.
        </div>
      </Reveal>

      <div style={{ marginTop: (vertical ? 64 : 56) * u }}>
        {rows.map((r, i) => {
          const p = ramp(f, ROW_AT[i], 16);
          const verdict = ramp(f, ROW_AT[i] + 14, 10);
          const broken = tampered && GOOD[i] !== BAD[i] && f >= flipAt(i);
          const hash = broken ? BAD[i] : GOOD[i];
          const edited = tampered && i === 0;
          const verdictEl = (
            <div
              style={{
                opacity: verdict,
                fontFamily: SANS,
                fontWeight: 600,
                fontSize: 26 * u,
                color: r.allowed ? C.amber : C.deny,
                border: `${2 * u}px solid ${r.allowed ? C.amber : C.deny}`,
                borderRadius: 6 * u,
                padding: `${6 * u}px ${16 * u}px`,
                whiteSpace: "nowrap",
                justifySelf: "start",
              }}
            >
              {r.allowed ? "Allowed" : "Held for approval"}
            </div>
          );
          const hashEl = (
            <div
              style={{
                fontFamily: MONO,
                fontSize: 26 * u,
                color: broken ? C.deny : C.dim,
                opacity: verdict,
                display: "flex",
                alignItems: "baseline",
                gap: 14 * u,
                gridColumn: vertical ? "1 / span 2" : undefined,
              }}
            >
              <span>{hash}</span>
              {broken ? <span style={{ fontFamily: SANS, fontSize: 22 * u }}>no match</span> : null}
            </div>
          );
          const actionEl = (
            <div style={{ fontFamily: SANS, fontWeight: 500, fontSize: 32 * u, color: edited ? C.deny : C.ink }}>
              {r.action}
            </div>
          );
          return (
            <div
              key={i}
              style={{
                opacity: p,
                transform: `translateY(${(1 - p) * 10 * u}px)`,
                borderTop: `${1.5 * u}px solid ${C.faint}`,
                padding: `${(vertical ? 22 : 20) * u}px 0`,
                display: "grid",
                gridTemplateColumns: vertical ? "1fr auto" : `${300 * u}px 1fr ${290 * u}px ${300 * u}px`,
                rowGap: 10 * u,
                columnGap: 24 * u,
                alignItems: "center",
              }}
            >
              <div style={{ fontFamily: SANS, fontSize: 28 * u, color: C.dim }}>{r.agent}</div>
              {vertical ? verdictEl : actionEl}
              {vertical ? <div style={{ gridColumn: "1 / span 2" }}>{actionEl}</div> : verdictEl}
              {hashEl}
            </div>
          );
        })}
        <div style={{ borderTop: `${1.5 * u}px solid ${C.faint}`, opacity: ramp(f, ROW_AT[3], 16) }} />
      </div>

      <div style={{ marginTop: 48 * u }}>
        {!tampered ? (
          <Reveal at={226}>
            <div style={{ fontFamily: SANS, fontSize: 34 * u, color: C.dim, maxWidth: 1300 * u, lineHeight: 1.35 }}>
              Each entry is fingerprinted together with the one before it.
            </div>
          </Reveal>
        ) : (
          <>
            <Reveal at={TAMPER_AT + 44}>
              <div style={{ fontFamily: SANS, fontSize: 34 * u, color: C.ink, maxWidth: 1300 * u, lineHeight: 1.35 }}>
                Change one entry after the fact, and every fingerprint after it stops matching.
              </div>
            </Reveal>
            <Reveal at={TAMPER_AT + 80}>
              <div
                style={{ fontFamily: SANS, fontSize: 34 * u, color: C.amber, marginTop: 14 * u, maxWidth: 1300 * u, lineHeight: 1.35 }}
              >
                That record is evidence an insurer can price.
              </div>
            </Reveal>
          </>
        )}
      </div>
    </div>
  );
};
