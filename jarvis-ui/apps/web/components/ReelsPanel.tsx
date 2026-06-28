"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import type { Reel } from "@/lib/reels";

/** BUSINESS OPS · REELS — reels waiting on review from the reel factory. */
export function ReelsPanel() {
  const [reels, setReels] = useState<Reel[] | null>(null);
  useEffect(() => {
    let cancel = false;
    const tick = async () => {
      try {
        const r = await fetch("/api/reels", { cache: "no-store" });
        if (r.ok) {
          const d = (await r.json()) as { ok: boolean; reels: Reel[] };
          if (!cancel && d.ok) setReels(d.reels);
        }
      } catch {
        /* keep last */
      }
    };
    const id = window.setInterval(tick, 15000);
    tick();
    return () => {
      cancel = true;
      window.clearInterval(id);
    };
  }, []);
  if (!reels) return null;

  const review = reels.filter((r) => r.status === "rendered").length;
  const approved = reels.filter((r) => r.status === "approved").length;

  return (
    <div className="cmd-panel p-3">
      <div className="mb-2 flex items-center justify-between">
        <span className="cmd-head flex items-center gap-2">
          <span className="live-dot" /> Ops · Reels
        </span>
        <Link href="/reels" className="text-[10px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
          reels ›
        </Link>
      </div>
      <div className="flex items-baseline gap-3">
        <span className="text-[20px] font-semibold tabular-nums text-accent">{review}</span>
        <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">to review</span>
        <span className="ml-auto text-[11px] tabular-nums text-[var(--text-dim)]">
          {approved} approved · {reels.length} total
        </span>
      </div>
    </div>
  );
}
