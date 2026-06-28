"use client";

import { useEffect, useState } from "react";
import type { Fundamentals } from "@/config/markets";

/**
 * Slide-over research card for a single ticker. Opens when a watchlist equity is
 * clicked; fetches /api/markets/fundamentals on symbol change. Valuation,
 * margins, 52-week range, analyst target, next earnings, and the last four
 * quarters' actual-vs-estimate — Fincept's equity-research module, lightweight.
 */
export function TickerDetail({ symbol, onClose }: { symbol: string | null; onClose: () => void }) {
  const [data, setData] = useState<Fundamentals | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!symbol) return;
    let cancelled = false;
    setData(null);
    setLoading(true);
    (async () => {
      try {
        const r = await fetch(`/api/markets/fundamentals?symbol=${encodeURIComponent(symbol)}`, { cache: "no-store" });
        const d = (await r.json()) as { fundamentals?: Fundamentals };
        if (!cancelled) setData(d.fundamentals ?? null);
      } catch {
        if (!cancelled) setData(null);
      } finally {
        if (!cancelled) setLoading(false);
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [symbol]);

  // Close on Escape while open.
  useEffect(() => {
    if (!symbol) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [symbol, onClose]);

  if (!symbol) return null;

  return (
    <div className="fixed inset-0 z-50 flex justify-end" role="dialog" aria-modal="true">
      <button aria-label="close" className="absolute inset-0 bg-black/60" onClick={onClose} />
      <aside
        className="relative flex h-full w-full max-w-[420px] flex-col overflow-y-auto border-l px-6 py-5"
        style={{ borderColor: "var(--accent-edge)", background: "var(--bg, #0a0a0a)" }}
      >
        <div className="mb-4 flex items-start justify-between">
          <div>
            <h2 className="text-accent text-[18px] font-medium tracking-wide2">{symbol}</h2>
            {data?.name && <p className="text-[12px] text-[var(--text-dim)]">{data.name}</p>}
          </div>
          <button onClick={onClose} className="text-[20px] leading-none text-[var(--text-dim)] hover:text-accent">
            ×
          </button>
        </div>

        {loading && <p className="text-[12px] text-[var(--text-faint)]">loading…</p>}
        {!loading && data?.error && (
          <p className="text-[12px] text-[var(--text-faint)]">
            {data.error}. {data.error.includes("unavailable") ? "Yahoo quote service didn't respond — try again." : ""}
          </p>
        )}
        {!loading && data && !data.error && <Card d={data} />}
      </aside>
    </div>
  );
}

function Card({ d }: { d: Fundamentals }) {
  const pct = (x: number | null, dp = 1) => (x === null ? "—" : `${x.toFixed(dp)}%`);
  const num = (x: number | null, dp = 2) =>
    x === null ? "—" : x.toLocaleString(undefined, { minimumFractionDigits: dp, maximumFractionDigits: dp });

  const changeTone = d.changePct === null ? "text-[var(--text-dim)]" : d.changePct >= 0 ? "text-emerald-400" : "text-red-400";

  return (
    <div className="flex flex-col gap-5">
      {/* Price line */}
      <div className="flex items-baseline gap-3">
        <span className="text-[24px] tabular-nums text-[var(--text)]">{num(d.price)}</span>
        <span className={`text-[13px] tabular-nums ${changeTone}`}>
          {d.changePct === null ? "" : `${d.changePct >= 0 ? "+" : "−"}${Math.abs(d.changePct).toFixed(2)}%`}
        </span>
      </div>

      {/* Valuation grid */}
      <Grid
        rows={[
          ["Mkt Cap", bigUsd(d.marketCap)],
          ["P/E (ttm)", num(d.trailingPE, 1)],
          ["Fwd P/E", num(d.forwardPE, 1)],
          ["EPS (ttm)", num(d.eps)],
          ["Beta", num(d.beta)],
          ["Div Yield", pct(d.dividendYield)],
        ]}
      />

      {/* Fundamentals grid */}
      <Section title="fundamentals">
        <Grid
          rows={[
            ["Revenue", bigUsd(d.revenue)],
            ["Rev Growth", pct(d.revenueGrowth)],
            ["Gross Margin", pct(d.grossMargin)],
            ["Profit Margin", pct(d.profitMargin)],
          ]}
        />
      </Section>

      {/* 52-week range bar */}
      {d.fiftyTwoWeekLow !== null && d.fiftyTwoWeekHigh !== null && d.price !== null && (
        <Section title="52-week range">
          <RangeBar low={d.fiftyTwoWeekLow} high={d.fiftyTwoWeekHigh} cur={d.price} />
        </Section>
      )}

      {/* Analyst */}
      {(d.targetMeanPrice !== null || d.recommendationKey) && (
        <Section title="street">
          <Grid
            rows={[
              ["Target", num(d.targetMeanPrice)],
              ["Upside", d.targetMeanPrice !== null && d.price ? pct(((d.targetMeanPrice - d.price) / d.price) * 100) : "—"],
              ["Rating", d.recommendationKey ? d.recommendationKey.replace(/_/g, " ") : "—"],
            ]}
          />
        </Section>
      )}

      {/* Earnings */}
      <Section title="earnings">
        <div className="mb-2 flex items-baseline justify-between text-[12px]">
          <span className="text-[var(--text-dim)]">next report</span>
          <span className="tabular-nums text-accent">{d.nextEarningsDate ?? "—"}</span>
        </div>
        {d.earningsHistory.length > 0 ? (
          <div className="flex flex-col">
            <div className="flex justify-between border-b pb-1 text-[9px] uppercase tracking-wide2 text-[var(--text-faint)]" style={{ borderColor: "var(--accent-edge)" }}>
              <span className="flex-1">quarter</span>
              <span className="w-16 text-right">actual</span>
              <span className="w-16 text-right">est</span>
              <span className="w-16 text-right">surprise</span>
            </div>
            {d.earningsHistory.map((e, i) => {
              const tone = e.surprisePct === null ? "text-[var(--text-dim)]" : e.surprisePct >= 0 ? "text-emerald-400" : "text-red-400";
              return (
                <div key={`${e.quarter}-${i}`} className="flex justify-between border-b py-1 text-[11px] tabular-nums" style={{ borderColor: "var(--accent-edge)" }}>
                  <span className="flex-1 text-[var(--text-dim)]">{e.quarter || "—"}</span>
                  <span className="w-16 text-right text-[var(--text)]">{e.epsActual === null ? "—" : e.epsActual.toFixed(2)}</span>
                  <span className="w-16 text-right text-[var(--text-faint)]">{e.epsEstimate === null ? "—" : e.epsEstimate.toFixed(2)}</span>
                  <span className={`w-16 text-right ${tone}`}>
                    {e.surprisePct === null ? "—" : `${e.surprisePct >= 0 ? "+" : "−"}${Math.abs(e.surprisePct).toFixed(1)}%`}
                  </span>
                </div>
              );
            })}
          </div>
        ) : (
          <p className="text-[11px] text-[var(--text-faint)]">no recent earnings history</p>
        )}
      </Section>

      <p className="pt-2 text-[9px] text-[var(--text-faint)]">data: Yahoo Finance · informational only</p>
    </div>
  );
}

function Section({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <div>
      <h3 className="mb-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">{title}</h3>
      {children}
    </div>
  );
}

function Grid({ rows }: { rows: Array<[string, string]> }) {
  return (
    <div className="grid grid-cols-2 gap-x-6 gap-y-1.5">
      {rows.map(([k, v]) => (
        <div key={k} className="flex items-baseline justify-between border-b py-0.5 text-[12px]" style={{ borderColor: "var(--accent-edge)" }}>
          <span className="text-[var(--text-dim)]">{k}</span>
          <span className="tabular-nums text-[var(--text)]">{v}</span>
        </div>
      ))}
    </div>
  );
}

function RangeBar({ low, high, cur }: { low: number; high: number; cur: number }) {
  const span = high - low || 1;
  const pos = Math.max(0, Math.min(1, (cur - low) / span)) * 100;
  return (
    <div className="flex flex-col gap-1">
      <div className="relative h-1.5 w-full rounded-sm bg-[var(--accent-edge)]">
        <div className="absolute top-1/2 h-3 w-[2px] -translate-y-1/2 bg-accent" style={{ left: `${pos}%` }} />
      </div>
      <div className="flex justify-between text-[10px] tabular-nums text-[var(--text-faint)]">
        <span>{low.toFixed(2)}</span>
        <span>{high.toFixed(2)}</span>
      </div>
    </div>
  );
}

/** $4.17T / $812.4B / $342.5M — compact USD for caps + revenue. */
function bigUsd(x: number | null): string {
  if (x === null) return "—";
  const a = Math.abs(x);
  if (a >= 1e12) return `$${(x / 1e12).toFixed(2)}T`;
  if (a >= 1e9) return `$${(x / 1e9).toFixed(1)}B`;
  if (a >= 1e6) return `$${(x / 1e6).toFixed(1)}M`;
  return `$${x.toLocaleString()}`;
}
