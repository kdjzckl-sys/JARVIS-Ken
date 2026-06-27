"use client";

import type { Goal } from "@/lib/goals";

function fmtAgo(iso: string | null): string {
  if (!iso) return "—";
  const diff = Date.now() - new Date(iso).getTime();
  const h = Math.floor(diff / 3.6e6);
  if (h < 1) return "just now";
  if (h < 24) return `${h}h ago`;
  return `${Math.floor(h / 24)}d ago`;
}

const STATUS_COLOR: Record<string, string> = {
  active: "var(--accent)",
  "blocked-pending-gate": "#f59e0b",
  blocked: "#f59e0b",
  paused: "var(--text-faint)",
  done: "#34d399",
};

/**
 * The morning surface's lead block: every goal-stream the loops are grinding on,
 * with checklist progress (what they advanced overnight), owner, gate type, and
 * when it last moved. Reads the repo-root goals/ layer via /api/goals.
 */
export function GoalsBoard({ goals }: { goals: Goal[] }) {
  if (!goals.length) return null;
  return (
    <div className="mb-6">
      <h2 className="mb-3 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
        goals · what the loops are grinding on
      </h2>
      <div className="grid grid-cols-1 gap-3 lg:grid-cols-2">
        {goals.map((g) => {
          const pct = Math.round(g.progress * 100);
          const color = STATUS_COLOR[g.status] ?? "var(--text-dim)";
          return (
            <div
              key={g.slug}
              className="flex flex-col gap-2 rounded-lg border p-4"
              style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
            >
              <div className="flex items-baseline justify-between gap-3">
                <span className="text-[13px] leading-tight text-[var(--text)]">{g.title}</span>
                <span
                  className="shrink-0 text-[10px] uppercase tracking-wide2"
                  style={{ color }}
                >
                  {g.status}
                </span>
              </div>
              <div className="flex items-center gap-2">
                <div
                  className="h-1.5 flex-1 overflow-hidden rounded-full"
                  style={{ background: "var(--accent-edge)" }}
                >
                  <div
                    className="h-full rounded-full transition-all"
                    style={{ width: `${pct}%`, background: color }}
                  />
                </div>
                <span className="shrink-0 text-[11px] tabular-nums text-[var(--text-dim)]">
                  {g.done}/{g.total}
                </span>
              </div>
              <div className="flex items-baseline justify-between text-[10px] text-[var(--text-faint)]">
                <span className="uppercase tracking-wide2">
                  {g.owner ? `owner ${g.owner}` : "no owner"} · {g.gateMode} gate
                </span>
                <span>moved {fmtAgo(g.lastModified)}</span>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
