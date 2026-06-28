"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import type { PlaygroundState } from "@/lib/playground";

/** BUSINESS OPS · LEARNING — today's reps from the /learn deck. */
export function LearningPanel() {
  const [s, setS] = useState<PlaygroundState | null>(null);
  useEffect(() => {
    let cancel = false;
    const tick = async () => {
      try {
        const r = await fetch("/api/playground", { cache: "no-store" });
        if (r.ok) {
          const d = (await r.json()) as PlaygroundState & { ok: boolean };
          if (!cancel) setS(d);
        }
      } catch {
        /* keep last */
      }
    };
    const id = window.setInterval(tick, 10000);
    tick();
    return () => {
      cancel = true;
      window.clearInterval(id);
    };
  }, []);
  if (!s) return null;
  const pct = Math.round(s.stats.retention * 100);

  return (
    <div className="cmd-panel p-3">
      <div className="mb-2 flex items-center justify-between">
        <span className="cmd-head flex items-center gap-2">
          <span className="live-dot" /> Ops · Learning
        </span>
        <Link href="/learn" className="text-[10px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
          learn ›
        </Link>
      </div>
      <div className="flex items-baseline gap-3">
        <span className="text-[20px] font-semibold tabular-nums text-accent">{s.stats.due}</span>
        <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">due now</span>
        <span className="ml-auto text-[11px] tabular-nums text-[var(--text-dim)]">{pct}% ret · {s.stats.total} cards</span>
      </div>
      <div className="mt-1 truncate text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
        {s.currentTrack ?? "no track"}
      </div>
    </div>
  );
}
