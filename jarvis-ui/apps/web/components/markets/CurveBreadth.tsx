"use client";

import { CURVE_POINTS, type Quote } from "@/config/markets";

/**
 * Left-rail header block: the live UST yield curve (read straight off the rates
 * quotes — no extra fetch), the two spreads a desk watches for recession risk
 * (2s10s, 3m10y), and a quick breadth read across the terminal's watchlist.
 */
export function CurveBreadth({ quotes }: { quotes: Quote[] }) {
  const byKey = new Map(quotes.map((q) => [q.key, q]));
  const pts = CURVE_POINTS.map((p) => ({
    ...p,
    y: byKey.get(p.key)?.value ?? null,
  })).filter((p): p is typeof p & { y: number } => p.y !== null);

  const y10 = byKey.get("UST10Y")?.value ?? null;
  const y2 = byKey.get("UST2Y")?.value ?? null;
  const y3m = byKey.get("UST3M")?.value ?? null;
  const s2s10 = y10 !== null && y2 !== null ? (y10 - y2) * 100 : null; // bps
  const s3m10 = y10 !== null && y3m !== null ? (y10 - y3m) * 100 : null; // bps

  return (
    <div className="flex flex-col gap-2">
      <h3 className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">yield curve</h3>
      <Curve pts={pts} />
      <div className="flex justify-between text-[11px]">
        <Spread label="2s10s" bps={s2s10} />
        <Spread label="3m10y" bps={s3m10} />
      </div>
      <Breadth quotes={quotes} />
    </div>
  );
}

/** SVG line of the curve over a log-spaced tenor axis. */
function Curve({ pts }: { pts: Array<{ label: string; years: number; y: number }> }) {
  if (pts.length < 2) {
    return <div className="h-[68px] text-[11px] text-[var(--text-faint)]">curve unavailable</div>;
  }
  const W = 240;
  const H = 60;
  const padX = 6;
  const padTop = 6;
  const padBot = 14;

  const lx = (yrs: number) => Math.log(yrs);
  const xs = pts.map((p) => lx(p.years));
  const xMin = Math.min(...xs);
  const xMax = Math.max(...xs);
  const ys = pts.map((p) => p.y);
  const yMin = Math.min(...ys);
  const yMax = Math.max(...ys);
  const yPad = (yMax - yMin) * 0.25 || 0.1;

  const X = (yrs: number) => padX + ((lx(yrs) - xMin) / (xMax - xMin || 1)) * (W - 2 * padX);
  const Y = (v: number) =>
    padTop + (1 - (v - (yMin - yPad)) / (yMax + yPad - (yMin - yPad) || 1)) * (H - padTop - padBot);

  const path = pts.map((p, i) => `${i === 0 ? "M" : "L"}${X(p.years).toFixed(1)},${Y(p.y).toFixed(1)}`).join(" ");
  // Inverted front end (2Y above 10Y) tints the line amber as a fast visual cue.
  const inverted = (pts.find((p) => p.label === "10Y")?.y ?? Infinity) < (pts.find((p) => p.label === "2Y")?.y ?? -Infinity);
  const stroke = inverted ? "#fbbf24" : "var(--accent)";

  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="h-[60px] w-full" preserveAspectRatio="none">
      <path d={path} fill="none" stroke={stroke} strokeWidth={1.5} strokeLinejoin="round" />
      {pts.map((p) => (
        <g key={p.label}>
          <circle cx={X(p.years)} cy={Y(p.y)} r={2} fill={stroke} />
          <text x={X(p.years)} y={H - 3} textAnchor="middle" className="fill-[var(--text-faint)]" fontSize={7}>
            {p.label}
          </text>
        </g>
      ))}
    </svg>
  );
}

function Spread({ label, bps }: { label: string; bps: number | null }) {
  const inverted = bps !== null && bps < 0;
  const txt = bps === null ? "—" : `${bps > 0 ? "+" : bps < 0 ? "−" : ""}${Math.abs(Math.round(bps))}`;
  return (
    <span className="flex items-baseline gap-1 tabular-nums">
      <span className="text-[9px] uppercase tracking-wide2 text-[var(--text-faint)]">{label}</span>
      <span className={inverted ? "text-amber-400" : "text-[var(--text-dim)]"}>
        {txt} bps{inverted ? " ⚠" : ""}
      </span>
    </span>
  );
}

/**
 * Watchlist breadth — how much of the live tape is green. Honestly scoped to
 * the terminal's own instruments (not exchange-wide A/D), it's still a fast
 * risk-on / risk-off read across everything on screen.
 */
function Breadth({ quotes }: { quotes: Quote[] }) {
  const moved = quotes.filter((q) => q.change !== null && q.value !== null);
  const up = moved.filter((q) => (q.change ?? 0) > 0).length;
  const down = moved.filter((q) => (q.change ?? 0) < 0).length;
  const total = up + down;
  const pctUp = total ? (up / total) * 100 : 0;

  return (
    <div className="flex flex-col gap-1 border-t pt-2" style={{ borderColor: "var(--accent-edge)" }}>
      <div className="flex items-baseline justify-between text-[10px]">
        <span className="uppercase tracking-wide2 text-[var(--text-faint)]">breadth</span>
        <span className="tabular-nums">
          <span className="text-emerald-400">{up}▲</span>
          <span className="px-1 text-[var(--text-faint)]">/</span>
          <span className="text-red-400">{down}▼</span>
        </span>
      </div>
      <div className="h-1.5 w-full overflow-hidden rounded-sm bg-red-400/30">
        <div className="h-full bg-emerald-400" style={{ width: `${pctUp}%` }} />
      </div>
    </div>
  );
}
