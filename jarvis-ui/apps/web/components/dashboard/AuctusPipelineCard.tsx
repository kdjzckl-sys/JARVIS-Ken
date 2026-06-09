"use client";

import { useState } from "react";
import {
  PIPELINES,
  BAND_COLOR,
  PRIORITY_COLOR,
  type Deal,
} from "@/config/pipelines";
import type { AuctusDashboard } from "@/lib/dashboards";

/**
 * The Auctus pipeline card on the agent dashboard — live from Lambo's
 * `deals.json` (via /api/dashboards/auctus), not the rendered board.md. Reuses
 * KpiPanel's card chrome (no restyle). Each stage row is hoverable + clickable:
 * clicking expands an inline drill-down of every deal in that stage, so the
 * leads live HERE on the dashboard instead of bouncing to the /pipeline board.
 */

// Rows shown in the funnel: every stage except the terminal "lost". "won"
// renders as "Closed-won" to match the pipeline's vocabulary.
const STAGE_ROWS = PIPELINES.auctus.stages
  .filter((s) => s.key !== "lost")
  .map((s) => ({ key: s.key, label: s.key === "won" ? "Closed-won" : s.label }));

function money(n: number): string {
  if (n >= 10000) return `$${Math.round(n / 1000)}k`;
  if (n >= 1000) return `$${(n / 1000).toFixed(1)}k`;
  return `$${n.toLocaleString()}`;
}

function acvLabel(acv: number | null): string {
  return typeof acv === "number" ? money(acv) : "— (ACV unset)";
}

export function AuctusPipelineCard({ dashboard }: { dashboard: AuctusDashboard }) {
  const [openStage, setOpenStage] = useState<string | null>(null);
  const [deals, setDeals] = useState<Deal[] | null>(null);
  const [loading, setLoading] = useState(false);

  const counts = STAGE_ROWS.map((r) => dashboard.stages[r.key] ?? 0);
  const max = Math.max(1, ...counts);

  // Drill-down: lazy-load the deal list the first time a row is opened, and
  // refresh it on each open so the expanded view stays live. The aggregate
  // counts already arrive via the dashboard poll; this only powers the detail.
  async function toggleStage(key: string, count: number) {
    const next = openStage === key ? null : key;
    setOpenStage(next);
    if (next === null || count === 0) return;
    setLoading(true);
    try {
      const res = await fetch("/api/lambo/deals", { cache: "no-store" });
      if (res.ok) {
        const d = (await res.json()) as {
          pipelines?: { auctus?: { deals?: Deal[] } };
        };
        setDeals(d.pipelines?.auctus?.deals ?? []);
      }
    } catch {
      // keep whatever we had; the row still shows the count from the aggregate
    } finally {
      setLoading(false);
    }
  }

  const pipelineDisplay =
    dashboard.pipelineValue > 0
      ? money(dashboard.pipelineValue)
      : dashboard.acvUnsetCount > 0
        ? "— (ACV unset)"
        : "—";
  const wonDisplay = dashboard.wonValue > 0 ? money(dashboard.wonValue) : "—";

  const drillDeals =
    openStage && deals ? deals.filter((d) => d.stage === openStage) : [];

  return (
    <div
      className="flex flex-col gap-4 rounded-lg border p-5"
      style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
    >
      <div className="flex items-baseline justify-between gap-3">
        <span className="text-[13px] font-medium uppercase tracking-wide2 text-accent">
          Auctus Pipeline
        </span>
        {!dashboard.hasData ? (
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            no data yet
          </span>
        ) : (
          <span className="text-[10px] text-[var(--text-faint)]">click a stage to view leads</span>
        )}
      </div>

      <div className="flex flex-col gap-1.5">
        {STAGE_ROWS.map((s, i) => {
          const count = counts[i];
          const pct = Math.round((count / max) * 100);
          const isOpen = openStage === s.key;
          return (
            <button
              key={s.key}
              type="button"
              onClick={() => toggleStage(s.key, count)}
              disabled={count === 0}
              aria-expanded={isOpen}
              className="flex items-center gap-3 rounded-sm px-1 py-0.5 text-left transition-colors enabled:hover:bg-[color-mix(in_srgb,var(--accent)_9%,transparent)] disabled:cursor-default"
              style={{
                background: isOpen ? "color-mix(in srgb, var(--accent) 12%, transparent)" : undefined,
                cursor: count > 0 ? "pointer" : "default",
              }}
            >
              <span className="flex w-28 shrink-0 items-center gap-1 truncate text-[11px] text-[var(--text-dim)]">
                <span
                  className="inline-block w-2 shrink-0 text-[9px] text-[var(--text-faint)]"
                  style={{ visibility: count > 0 ? "visible" : "hidden" }}
                >
                  {isOpen ? "▾" : "▸"}
                </span>
                {s.label}
              </span>
              <div className="relative h-4 flex-1 overflow-hidden rounded-sm bg-[color-mix(in_srgb,var(--text-faint)_18%,transparent)]">
                <div
                  className="h-full rounded-sm transition-all"
                  style={{
                    width: `${dashboard.hasData ? Math.max(pct, count > 0 ? 6 : 0) : 0}%`,
                    background: "var(--accent)",
                    opacity: 0.55,
                  }}
                />
              </div>
              <span className="w-8 shrink-0 text-right text-[12px] tabular-nums text-[var(--text)]">
                {count}
              </span>
            </button>
          );
        })}
      </div>

      {/* Inline drill-down — the "better view" of all leads in the open stage. */}
      {openStage ? (
        <div className="flex flex-col gap-1.5 border-t pt-3" style={{ borderColor: "var(--accent-edge)" }}>
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            {STAGE_ROWS.find((r) => r.key === openStage)?.label} · {drillDeals.length} lead
            {drillDeals.length === 1 ? "" : "s"}
          </span>
          {loading && deals === null ? (
            <span className="py-2 text-[11px] text-[var(--text-faint)]">loading…</span>
          ) : drillDeals.length === 0 ? (
            <span className="py-2 text-[11px] text-[var(--text-faint)]">no leads in this stage</span>
          ) : (
            drillDeals.map((d) => (
              <div
                key={d.id}
                className="flex items-center justify-between gap-3 rounded-md border px-2.5 py-1.5"
                style={{
                  background: "var(--bg)",
                  borderColor: "var(--accent-edge)",
                  borderLeft: d.priority ? `3px solid ${PRIORITY_COLOR[d.priority]}` : undefined,
                  opacity: d.qual.disqualified ? 0.5 : 1,
                }}
              >
                <div className="min-w-0">
                  <div
                    className="truncate text-[12px] text-[var(--text)]"
                    style={d.qual.disqualified ? { textDecoration: "line-through" } : undefined}
                  >
                    {d.title || "—"}
                  </div>
                  {d.subtitle ? (
                    <div className="truncate text-[10px] text-[var(--text-faint)]">{d.subtitle}</div>
                  ) : null}
                </div>
                <div className="flex shrink-0 items-center gap-2.5 text-[10px] tabular-nums">
                  <span
                    style={{ color: typeof d.acv === "number" ? "var(--text-dim)" : "var(--text-faint)" }}
                  >
                    {acvLabel(d.acv)}
                  </span>
                  <span
                    className="rounded px-1.5 py-0.5 font-semibold"
                    style={{
                      color: BAND_COLOR[d.qual.band],
                      background: `color-mix(in srgb, ${BAND_COLOR[d.qual.band]} 14%, transparent)`,
                    }}
                    title={`${d.qual.band} · fit ${d.qual.fit} / intent ${d.qual.intent}`}
                  >
                    {d.qual.score}
                  </span>
                </div>
              </div>
            ))
          )}
        </div>
      ) : null}

      <div className="grid grid-cols-2 gap-x-4 gap-y-1.5">
        <div className="flex flex-col">
          <span className="truncate text-[10px] text-[var(--text-faint)]">Pipeline value (open)</span>
          <span className="text-[13px] tabular-nums text-[var(--text)]">{pipelineDisplay}</span>
        </div>
        <div className="flex flex-col">
          <span className="truncate text-[10px] text-[var(--text-faint)]">Won value</span>
          <span className="text-[13px] tabular-nums text-[var(--text)]">{wonDisplay}</span>
        </div>
      </div>
    </div>
  );
}
