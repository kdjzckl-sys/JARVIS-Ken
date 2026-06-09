import Link from "next/link";
import type { KpiBoard } from "@/lib/kpis";

/** Largest funnel count, for proportional bar widths (min 1 to avoid /0). */
function peak(board: KpiBoard): number {
  return Math.max(1, ...board.funnel.map((s) => s.count));
}

/**
 * One Lambo funnel: a proportional-bar funnel + a KPI grid. Honors the
 * "Lambo owns the numbers" rule — pure presentation of board.md, no recompute.
 * Empty boards render a muted "no data yet" state, never faked figures.
 */
export function KpiPanel({ board }: { board: KpiBoard }) {
  const max = peak(board);
  // When the board is on its template, the KPI list is all "— (no data)" —
  // surface the funnel skeleton + one honest line rather than six dashes.
  const liveKpis = board.hasData
    ? board.kpis
    : board.kpis.filter((k) => !/no data/i.test(k.value));

  return (
    <div
      className="flex flex-col gap-4 rounded-lg border p-5"
      style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
    >
      <div className="flex items-baseline justify-between gap-3">
        <Link
          href="/pipeline"
          className="text-[13px] font-medium uppercase tracking-wide2 text-accent hover:underline"
          title="Open the interactive pipeline board"
        >
          {board.title} ›
        </Link>
        {!board.hasData ? (
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            no data yet
          </span>
        ) : null}
      </div>

      <div className="flex flex-col gap-1.5">
        {board.funnel.map((s) => {
          const pct = Math.round((s.count / max) * 100);
          return (
            <div key={s.stage} className="flex items-center gap-3">
              <span className="w-28 shrink-0 truncate text-[11px] text-[var(--text-dim)]">
                {s.stage}
              </span>
              <div className="relative h-4 flex-1 overflow-hidden rounded-sm bg-[color-mix(in_srgb,var(--text-faint)_18%,transparent)]">
                <div
                  className="h-full rounded-sm transition-all"
                  style={{
                    width: `${board.hasData ? Math.max(pct, s.count > 0 ? 6 : 0) : 0}%`,
                    background: "var(--accent)",
                    opacity: 0.55,
                  }}
                />
              </div>
              <span className="w-8 shrink-0 text-right text-[12px] tabular-nums text-[var(--text)]">
                {s.count}
              </span>
              <span className="w-10 shrink-0 text-right text-[10px] tabular-nums text-[var(--text-faint)]">
                {s.conversion === "—" ? "" : s.conversion}
              </span>
            </div>
          );
        })}
      </div>

      {liveKpis.length > 0 ? (
        <div className="grid grid-cols-2 gap-x-4 gap-y-1.5 sm:grid-cols-3">
          {liveKpis.map((k) => (
            <div key={k.label} className="flex flex-col">
              <span className="truncate text-[10px] text-[var(--text-faint)]">
                {k.label.replace(/\s*\([^)]*\)\s*$/, "")}
              </span>
              <span className="text-[13px] tabular-nums text-[var(--text)]">
                {k.value.replace(/\s*\(no data\)\s*/i, "—")}
              </span>
            </div>
          ))}
        </div>
      ) : null}

      {board.needsAction.length > 0 &&
      !/nothing logged/i.test(board.needsAction[0]) ? (
        <div className="flex flex-col gap-1 border-t pt-3" style={{ borderColor: "var(--accent-edge)" }}>
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            needs action
          </span>
          {board.needsAction.slice(0, 4).map((n, i) => (
            <span key={i} className="text-[11px] text-[var(--text-dim)]">
              {n}
            </span>
          ))}
        </div>
      ) : null}
    </div>
  );
}
