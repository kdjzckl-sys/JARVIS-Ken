import Link from "next/link";
import type { AgentActivity } from "@/lib/agentsActivity";

const STATE_LABEL: Record<AgentActivity["state"], string> = {
  idle: "idle",
  thinking: "working",
  error: "error",
};

/** "2026-06-03T11:33:09.7" or "2026-06-03 11:33" → "Jun 3, 11:33". */
function fmtRun(raw: string | null): string | null {
  if (!raw) return null;
  const m = /^(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{2}:\d{2}))?/.exec(raw);
  if (!m) return raw;
  const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const mon = months[Number(m[2]) - 1] ?? m[2];
  const day = Number(m[3]);
  return m[4] ? `${mon} ${day}, ${m[4]}` : `${mon} ${day}`;
}

function dotColor(state: AgentActivity["state"], color: string): string {
  if (state === "error") return "#ff5050";
  if (state === "thinking") return color;
  return "rgba(229,231,235,0.28)";
}

/**
 * One agent's card on a business dashboard: identity, current state, and the
 * recent dispatch history pulled from its vault state.md. Pure presentational —
 * the parent (DashboardClient) owns polling.
 */
export function AgentCard({ a }: { a: AgentActivity }) {
  const dot = dotColor(a.state, a.color);
  return (
    <div
      className="flex flex-col gap-3 rounded-lg border p-4"
      style={{
        background: "var(--bg-raised)",
        borderColor:
          a.state === "thinking"
            ? `color-mix(in srgb, ${a.color} 55%, transparent)`
            : "var(--accent-edge)",
      }}
    >
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2">
          <span
            className="inline-block h-2.5 w-2.5 rounded-full"
            style={{
              background: dot,
              boxShadow:
                a.state !== "idle" ? `0 0 8px ${dot}` : "none",
            }}
          />
          <span
            className="text-[13px] font-medium uppercase tracking-wide2"
            style={{ color: a.color }}
          >
            {a.label}
          </span>
        </div>
        <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
          {STATE_LABEL[a.state]}
        </span>
      </div>

      <div className="flex items-baseline justify-between gap-2">
        <span className="text-[11px] text-[var(--text-dim)]">{a.role}</span>
        {fmtRun(a.lastRun) ? (
          <span className="shrink-0 text-[10px] text-[var(--text-faint)]">
            {fmtRun(a.lastRun)}
          </span>
        ) : null}
      </div>

      {a.state === "error" && a.lastError ? (
        <div className="rounded border border-red-500/40 bg-red-950/40 px-2 py-1 text-[11px] text-red-300">
          {a.lastError}
        </div>
      ) : null}

      {a.lastBrief ? (
        <Link
          href={`/brief?path=${encodeURIComponent(a.lastBrief)}`}
          className="text-[11px] text-[var(--text-dim)] hover:text-accent"
          style={{ color: a.color }}
        >
          latest brief ›
        </Link>
      ) : null}

      <div className="flex flex-col gap-1.5">
        <div className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
          recent
        </div>
        {a.recent.length === 0 ? (
          <div className="text-[12px] text-[var(--text-faint)]">
            no runs yet
          </div>
        ) : (
          a.recent.map((r, i) => (
            <div key={`${r.ts}-${i}`} className="flex flex-col">
              <span className="truncate text-[12px] text-[var(--text)]">
                {r.task}
              </span>
              <span className="text-[10px] text-[var(--text-faint)]">
                {r.ts}
              </span>
            </div>
          ))
        )}
      </div>
    </div>
  );
}
