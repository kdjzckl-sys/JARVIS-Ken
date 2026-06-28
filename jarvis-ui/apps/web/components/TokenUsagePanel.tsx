"use client";

import { useEffect, useState } from "react";
import type { UsageSummary } from "@/lib/usage";

/**
 * AI OPS · SPEND — today's agent token cost, parsed from agent-usage.log. Total
 * for the day + the top agents by spend with relative bars. Polls /api/usage.
 */
export function TokenUsagePanel() {
  const [usage, setUsage] = useState<UsageSummary | null>(null);

  useEffect(() => {
    let cancel = false;
    const tick = async () => {
      try {
        const r = await fetch("/api/usage", { cache: "no-store" });
        if (r.ok) {
          const d = (await r.json()) as UsageSummary & { ok: boolean };
          if (!cancel) setUsage(d);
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

  if (!usage) return null;
  const max = Math.max(0.01, ...usage.perAgent.map((a) => a.cost));

  return (
    <div className="cmd-panel p-3">
      <div className="mb-2 flex items-center justify-between">
        <span className="cmd-head flex items-center gap-2">
          <span className="live-dot" /> AI Ops · Spend
        </span>
        <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">today</span>
      </div>
      <div className="mb-2 flex items-baseline gap-2">
        <span
          className="text-[22px] font-semibold tabular-nums text-accent"
          style={{ textShadow: "0 0 14px rgba(232,179,74,0.35)" }}
        >
          ${usage.totalCost.toFixed(2)}
        </span>
        <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
          {usage.totalRuns} runs
        </span>
      </div>
      <div className="flex flex-col gap-1">
        {usage.perAgent.map((a) => (
          <div key={a.agent} className="flex items-center gap-2">
            <span className="w-16 shrink-0 truncate text-[10px] uppercase tracking-wide2 text-[var(--text-dim)]">
              {a.agent}
            </span>
            <div
              className="h-1 flex-1 overflow-hidden rounded-full"
              style={{ background: "rgba(232,179,74,0.10)" }}
            >
              <div
                className="h-full rounded-full"
                style={{ width: `${(a.cost / max) * 100}%`, background: "var(--accent)" }}
              />
            </div>
            <span className="w-10 shrink-0 text-right text-[10px] tabular-nums text-[var(--text-faint)]">
              ${a.cost.toFixed(2)}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}
