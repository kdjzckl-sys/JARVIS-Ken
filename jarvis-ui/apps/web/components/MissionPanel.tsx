"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import type { Goal } from "@/lib/goals";

function label(slug: string): string {
  return slug.replace(/-/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
}

/**
 * Compact goals rail for the orb command center. Same /api/goals source as /dash,
 * trimmed to glanceable progress rows so it sits alongside the orb without
 * crowding it. Glassy translucent panels for the "live OS" feel.
 */
export function MissionPanel() {
  const [goals, setGoals] = useState<Goal[]>([]);

  useEffect(() => {
    let cancel = false;
    const tick = async () => {
      try {
        const r = await fetch("/api/goals", { cache: "no-store" });
        if (r.ok) {
          const d = (await r.json()) as { goals?: Goal[] };
          if (!cancel && d.goals) setGoals(d.goals);
        }
      } catch {
        /* keep last */
      }
    };
    const id = window.setInterval(tick, 4000);
    tick();
    return () => {
      cancel = true;
      window.clearInterval(id);
    };
  }, []);

  const active = goals.filter((g) => g.status === "active");
  if (active.length === 0) return null;

  return (
    <div className="pointer-events-auto w-[320px]">
      <div className="mb-2 flex items-center justify-between">
        <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
          mission · goals
        </span>
        <Link
          href="/dash"
          className="text-[10px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
        >
          dash ›
        </Link>
      </div>
      <div className="flex flex-col gap-2">
        {active.map((g) => {
          const pct = Math.round(g.progress * 100);
          return (
            <div
              key={g.slug}
              className="rounded-lg border px-3 py-2 backdrop-blur-md"
              style={{ background: "rgba(14,16,20,0.55)", borderColor: "var(--accent-edge)" }}
            >
              <div className="flex items-baseline justify-between gap-2">
                <span className="truncate text-[12px] text-[var(--text)]">{label(g.slug)}</span>
                <span className="shrink-0 text-[10px] tabular-nums text-[var(--text-dim)]">
                  {g.done}/{g.total}
                </span>
              </div>
              <div
                className="mt-1.5 h-1 overflow-hidden rounded-full"
                style={{ background: "var(--accent-edge)" }}
              >
                <div
                  className="h-full rounded-full transition-all"
                  style={{ width: `${pct}%`, background: "var(--accent)" }}
                />
              </div>
              <div className="mt-1 text-[9px] uppercase tracking-wide2 text-[var(--text-faint)]">
                {g.owner ?? "—"}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
