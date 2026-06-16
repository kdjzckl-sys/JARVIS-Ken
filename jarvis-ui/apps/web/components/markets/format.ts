import type { Quote } from "@/config/markets";

export type Tone = "up" | "down" | "flat";

export interface Display {
  value: string;
  change: string;
  tone: Tone;
}

function toneOf(change: number | null): Tone {
  if (change === null || change === 0) return "flat";
  return change > 0 ? "up" : "down";
}

const n2 = (x: number) => x.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const sign = (x: number) => (x > 0 ? "+" : x < 0 ? "−" : "");

/**
 * Render a quote's value + change for the ticker, by kind:
 *   price  → 1,234.56   +12.34 (+1.01%)
 *   fx     → 1.0842      +0.0021 (+0.19%)
 *   yield  → 4.45%       +3 bps
 *   spread → 321 bps     −4 bps      (FRED OAS arrives in %, shown ×100 as bps)
 */
export function display(q: Quote): Display {
  if (q.value === null) return { value: "—", change: "", tone: "flat" };
  const tone = toneOf(q.change);

  if (q.kind === "yield") {
    const bps = q.change === null ? null : Math.round(q.change * 100);
    return {
      value: `${q.value.toFixed(2)}%`,
      change: bps === null ? "" : `${sign(bps)}${Math.abs(bps)} bps`,
      tone,
    };
  }

  if (q.kind === "spread") {
    const valBps = Math.round(q.value * 100);
    const bps = q.change === null ? null : Math.round(q.change * 100);
    return {
      value: `${valBps} bps`,
      change: bps === null ? "" : `${sign(bps)}${Math.abs(bps)} bps`,
      tone,
    };
  }

  if (q.kind === "fx") {
    const chg = q.change === null ? "" : `${sign(q.change)}${Math.abs(q.change).toFixed(4)}`;
    const pct = q.changePct === null ? "" : ` (${sign(q.changePct)}${Math.abs(q.changePct).toFixed(2)}%)`;
    return { value: q.value.toFixed(4), change: chg ? `${chg}${pct}` : "", tone };
  }

  // price
  const chg = q.change === null ? "" : `${sign(q.change)}${n2(Math.abs(q.change))}`;
  const pct = q.changePct === null ? "" : ` (${sign(q.changePct)}${Math.abs(q.changePct).toFixed(2)}%)`;
  return { value: n2(q.value), change: chg ? `${chg}${pct}` : "", tone };
}

export const TONE_CLASS: Record<Tone, string> = {
  up: "text-emerald-400",
  down: "text-red-400",
  flat: "text-[var(--text-dim)]",
};

/** "3m ago", "2h ago", "Jun 16" — compact relative time for headlines. */
export function ago(ts: number): string {
  const diff = Date.now() - ts;
  const m = Math.floor(diff / 60_000);
  if (m < 1) return "now";
  if (m < 60) return `${m}m`;
  const h = Math.floor(m / 60);
  if (h < 24) return `${h}h`;
  const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const d = new Date(ts);
  return `${months[d.getMonth()]} ${d.getDate()}`;
}
