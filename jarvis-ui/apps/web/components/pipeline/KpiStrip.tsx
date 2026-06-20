import { LAMBO_COLOR, BLOCKED_COLOR } from "./channels";

export interface KpiData {
  openDeals: number;
  verified: number;
  routed: number;
  blocked: number;
  handedToLambo: number;
  pipelineAcv: number;
}

function fmt(n: number): string {
  return n.toLocaleString();
}
function fmtAcv(n: number): string {
  if (!n) return "$0";
  return n >= 1000 ? `$${Math.round(n / 1000)}k` : `$${n}`;
}

/**
 * The six-cell command-strip: Open deals · Verified · Routed · Blocked · → lambo ·
 * Pipeline (proj.). Accent color only where it carries meaning — Verified teal,
 * Blocked red, → lambo coral; the rest neutral. Tabular numerics so the row
 * aligns. Collapses 6 → 3 columns on narrow. Renders skeletons while loading.
 */
export function KpiStrip({ data, loading }: { data: KpiData; loading?: boolean }) {
  const cells: { label: string; value: string; color?: string }[] = [
    { label: "Open deals", value: fmt(data.openDeals) },
    { label: "Verified", value: fmt(data.verified), color: "var(--accent)" },
    { label: "Routed", value: fmt(data.routed) },
    { label: "Blocked", value: fmt(data.blocked), color: data.blocked > 0 ? BLOCKED_COLOR : undefined },
    { label: "→ lambo", value: fmt(data.handedToLambo), color: data.handedToLambo > 0 ? LAMBO_COLOR : undefined },
    { label: "Pipeline (proj.)", value: fmtAcv(data.pipelineAcv) },
  ];

  return (
    <div
      className="grid grid-cols-3 gap-px border-y lg:grid-cols-6"
      style={{ background: "var(--accent-edge)", borderColor: "var(--accent-edge)" }}
      role="group"
      aria-label="Outbound KPIs"
    >
      {cells.map((c) => (
        <div key={c.label} className="px-5 py-3" style={{ background: "var(--bg-raised)" }}>
          <div className="text-[10px] font-medium uppercase tracking-wide2 text-[var(--text-faint)]">
            {c.label}
          </div>
          {loading ? (
            <div
              className="mt-1.5 h-6 w-12 animate-pulse rounded"
              style={{ background: "var(--accent-edge)" }}
            />
          ) : (
            <div
              className="mt-0.5 text-2xl font-semibold tabular-nums"
              style={{ color: c.color ?? "var(--text)" }}
            >
              {c.value}
            </div>
          )}
        </div>
      ))}
    </div>
  );
}
