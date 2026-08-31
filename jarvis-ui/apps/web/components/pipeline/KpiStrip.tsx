"use client";

import { useEffect, useRef, useState } from "react";
import { LAMBO_COLOR, BLOCKED_COLOR } from "./channels";
import { fmtMoney } from "@/lib/pipelineStats.mjs";

export interface KpiData {
  openDeals: number;
  verified: number;
  routed: number;
  blocked: number;
  handedToLambo: number;
  pipelineAcv: number;
}

const fmtInt = (n: number) => Math.round(n).toLocaleString();
// Money formatting is shared with the handset and the board columns — see
// fmtMoney in lib/pipelineStats.mjs for why it is not defined locally.
const fmtAcv = fmtMoney;

/** Animate a number from its previous value to the new one; instant under
 *  prefers-reduced-motion. Cubic ease-out over ~450ms. */
function useCountUp(value: number, ms = 450): number {
  const [display, setDisplay] = useState(value);
  const fromRef = useRef(value);
  useEffect(() => {
    const reduce =
      typeof window !== "undefined" &&
      window.matchMedia &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const from = fromRef.current;
    if (reduce || from === value) {
      setDisplay(value);
      fromRef.current = value;
      return;
    }
    let raf = 0;
    const start = performance.now();
    const step = (now: number) => {
      const t = Math.min(1, (now - start) / ms);
      const eased = 1 - Math.pow(1 - t, 3);
      setDisplay(from + (value - from) * eased);
      if (t < 1) raf = requestAnimationFrame(step);
      else fromRef.current = value;
    };
    raf = requestAnimationFrame(step);
    return () => cancelAnimationFrame(raf);
  }, [value, ms]);
  return display;
}

function Cell({
  label,
  value,
  format,
  color,
  loading,
}: {
  label: string;
  value: number;
  format: (n: number) => string;
  color?: string;
  loading?: boolean;
}) {
  const shown = useCountUp(value);
  return (
    <div className="px-5 py-3" style={{ background: "var(--bg-raised)" }}>
      <div className="text-[10px] font-medium uppercase tracking-wide2 text-[var(--text-faint)]">{label}</div>
      {loading ? (
        <div className="mt-1.5 h-6 w-12 animate-pulse rounded" style={{ background: "var(--accent-edge)" }} />
      ) : (
        <div className="mt-0.5 text-2xl font-semibold tabular-nums" style={{ color: color ?? "var(--text)" }}>
          {format(shown)}
        </div>
      )}
    </div>
  );
}

/**
 * The six-cell command strip: Open deals · Verified · Routed · Blocked · → lambo ·
 * Pipeline (proj.). Accent only where it carries meaning — Verified teal, Blocked
 * red, → lambo coral. Tabular numerics, count-up on change (reduced-motion safe),
 * 6 → 3 columns on narrow, skeletons while loading.
 */
export function KpiStrip({ data, loading }: { data: KpiData; loading?: boolean }) {
  const cells: { label: string; value: number; format: (n: number) => string; color?: string }[] = [
    { label: "Open deals", value: data.openDeals, format: fmtInt },
    { label: "Verified", value: data.verified, format: fmtInt, color: "var(--accent)" },
    { label: "Routed", value: data.routed, format: fmtInt },
    { label: "Blocked", value: data.blocked, format: fmtInt, color: data.blocked > 0 ? BLOCKED_COLOR : undefined },
    { label: "→ lambo", value: data.handedToLambo, format: fmtInt, color: data.handedToLambo > 0 ? LAMBO_COLOR : undefined },
    { label: "Pipeline (proj.)", value: data.pipelineAcv, format: fmtAcv },
  ];
  return (
    <div
      className="grid grid-cols-3 gap-px border-y lg:grid-cols-6"
      style={{ background: "var(--accent-edge)", borderColor: "var(--accent-edge)" }}
      role="group"
      aria-label="Outbound KPIs"
    >
      {cells.map((c) => (
        <Cell key={c.label} label={c.label} value={c.value} format={c.format} color={c.color} loading={loading} />
      ))}
    </div>
  );
}
