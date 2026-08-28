"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import type { KpiBoard } from "@/lib/kpis";

/** BUSINESS OPS · AUCTUS — Lambo funnel stages + headline KPIs from board.md. */
export function AuctusPipelinePanel() {
  const [board, setBoard] = useState<KpiBoard | null>(null);
  useEffect(() => {
    let cancel = false;
    const tick = async () => {
      try {
        const r = await fetch("/api/kpis?business=auctus", { cache: "no-store" });
        if (r.ok) {
          const d = (await r.json()) as { boards?: KpiBoard[] };
          const b = d.boards?.find((x) => x.key === "auctus") ?? d.boards?.[0] ?? null;
          if (!cancel) setBoard(b);
        }
      } catch {
        /* keep last */
      }
    };
    const id = window.setInterval(tick, 8000);
    tick();
    return () => {
      cancel = true;
      window.clearInterval(id);
    };
  }, []);
  if (!board) return null;

  return (
    <div className="cmd-panel p-3">
      <div className="mb-2 flex items-center justify-between">
        <span className="cmd-head flex items-center gap-2">
          <span className="live-dot" /> Ops · Auctus
        </span>
        <span className="flex items-center gap-3">
          <Link href="/dial" className="text-[10px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            dial ›
          </Link>
          <Link href="/pipeline" className="text-[10px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            pipeline ›
          </Link>
        </span>
      </div>
      {!board.hasData ? (
        <span className="text-[11px] text-[var(--text-faint)]">no pipeline data yet</span>
      ) : (
        <>
          <div className="flex flex-wrap gap-x-4 gap-y-1">
            {board.funnel.slice(0, 5).map((f) => (
              <div key={f.stage} className="flex items-baseline gap-1">
                <span className="text-[13px] font-semibold tabular-nums text-accent">{f.count}</span>
                <span className="text-[9px] uppercase tracking-wide2 text-[var(--text-faint)]">{f.stage}</span>
              </div>
            ))}
          </div>
          {board.kpis.length > 0 && (
            <div className="mt-2 flex flex-wrap gap-x-4 gap-y-0.5 border-t pt-2" style={{ borderColor: "var(--accent-edge)" }}>
              {board.kpis.slice(0, 3).map((k) => (
                <span key={k.label} className="text-[10px] text-[var(--text-dim)]">
                  {k.label} <span className="tabular-nums text-[var(--text)]">{k.value}</span>
                </span>
              ))}
            </div>
          )}
        </>
      )}
    </div>
  );
}
