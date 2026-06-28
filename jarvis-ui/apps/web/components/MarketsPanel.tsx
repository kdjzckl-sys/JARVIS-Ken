"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import type { Quote } from "@/config/markets";

function fmtVal(q: Quote): string {
  if (q.value == null) return "·";
  return q.value >= 100 ? q.value.toFixed(0) : q.value.toFixed(2);
}
function pct(q: Quote): { txt: string; tone: string } {
  if (q.changePct == null) return { txt: "", tone: "var(--text-faint)" };
  const up = q.changePct >= 0;
  return {
    txt: `${up ? "+" : ""}${q.changePct.toFixed(2)}%`,
    tone: up ? "var(--ok)" : "var(--urgent)",
  };
}

/** BUSINESS OPS · MARKETS — a compact slice of Kenny's watchlist tape. */
export function MarketsPanel() {
  const [quotes, setQuotes] = useState<Quote[]>([]);
  useEffect(() => {
    let cancel = false;
    const tick = async () => {
      try {
        const r = await fetch("/api/markets/quotes", { cache: "no-store" });
        if (r.ok) {
          const d = (await r.json()) as { quotes?: Quote[] };
          if (!cancel && d.quotes) setQuotes(d.quotes);
        }
      } catch {
        /* keep last */
      }
    };
    const id = window.setInterval(tick, 20000);
    tick();
    return () => {
      cancel = true;
      window.clearInterval(id);
    };
  }, []);
  if (quotes.length === 0) return null;
  const top = quotes.filter((q) => q.value != null).slice(0, 5);

  return (
    <div className="cmd-panel p-3">
      <div className="mb-2 flex items-center justify-between">
        <span className="cmd-head flex items-center gap-2">
          <span className="live-dot" /> Ops · Markets
        </span>
        <Link href="/markets" className="text-[10px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
          terminal ›
        </Link>
      </div>
      <div className="flex flex-col gap-1">
        {top.map((q) => {
          const p = pct(q);
          return (
            <div key={q.key} className="flex items-baseline justify-between gap-2">
              <span className="truncate text-[11px] uppercase tracking-wide2 text-[var(--text-dim)]">{q.label}</span>
              <span className="flex shrink-0 items-baseline gap-2">
                <span className="tabular-nums text-[11px] text-[var(--text)]">{fmtVal(q)}</span>
                <span className="w-14 text-right tabular-nums text-[10px]" style={{ color: p.tone }}>{p.txt}</span>
              </span>
            </div>
          );
        })}
      </div>
    </div>
  );
}
