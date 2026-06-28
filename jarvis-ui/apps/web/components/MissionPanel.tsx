"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import type { Goal } from "@/lib/goals";

const TOKEN: Record<string, string> = { sl: "SL", altego: "Alt. Ego", ai: "AI" };
function label(slug: string): string {
  return slug
    .split("-")
    .map((w) => TOKEN[w] ?? w.charAt(0).toUpperCase() + w.slice(1))
    .join(" ");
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
        <span className="cmd-head flex items-center gap-2">
          <span className="live-dot" /> AI Ops · Mission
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
            <div key={g.slug} className="cmd-panel px-3 py-2">
              <div className="flex items-baseline justify-between gap-2">
                <span className="truncate text-[12px] text-[var(--text)]">{label(g.slug)}</span>
                <span className="shrink-0 text-[10px] tabular-nums text-accent">
                  {g.done}/{g.total}
                </span>
              </div>
              <div
                className="mt-1.5 h-1 overflow-hidden rounded-full"
                style={{ background: "rgba(34,211,238,0.12)" }}
              >
                <div
                  className="h-full rounded-full transition-all"
                  style={{
                    width: `${pct}%`,
                    background: "var(--accent)",
                    boxShadow: "0 0 8px var(--accent)",
                  }}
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
