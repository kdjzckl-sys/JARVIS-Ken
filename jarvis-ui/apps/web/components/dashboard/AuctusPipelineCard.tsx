"use client";

import { useEffect, useState } from "react";
import {
  PIPELINES,
  BAND_COLOR,
  PRIORITY_COLOR,
  type Deal,
} from "@/config/pipelines";
import type { AuctusDashboard } from "@/lib/dashboards";

/**
 * The Auctus pipeline card on the agent dashboard — live from Lambo's
 * `deals.json` (via /api/lambo/deals), not the rendered board.md. Reuses
 * KpiPanel's card chrome (no restyle). The funnel rows are static; every stage's
 * leads render inline beneath the funnel always — no hover, no click. Each lead
 * row shows its phone, joined in from BMW's lead list by company name (Lambo
 * deals don't carry a phone of their own).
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

/** Normalized company key — mirrors `lib/leads.ts` so the phone join matches the
 * dashboard's own dedupe. Inlined here to keep this client component fs-free. */
function companyKey(name: string): string {
  return name
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

export function AuctusPipelineCard({ dashboard }: { dashboard: AuctusDashboard }) {
  const [deals, setDeals] = useState<Deal[] | null>(null);
  const [phoneByCompany, setPhoneByCompany] = useState<
    Record<string, { phone: string; confidence: string }>
  >({});

  const counts = STAGE_ROWS.map((r) => dashboard.stages[r.key] ?? 0);
  const max = Math.max(1, ...counts);

  // Always-on details: load the deal list (for the per-stage breakdown) and the
  // BMW leads (for the phone join) on mount, then refresh on the same cadence as
  // the dashboard poll so the inline leads stay live. The aggregate funnel counts
  // already arrive via the dashboard prop; this powers the detail rows + phones.
  useEffect(() => {
    let cancelled = false;
    const load = async () => {
      try {
        const [dealsRes, leadsRes] = await Promise.all([
          fetch("/api/lambo/deals", { cache: "no-store" }),
          fetch("/api/leads", { cache: "no-store" }),
        ]);
        if (dealsRes.ok) {
          const d = (await dealsRes.json()) as {
            pipelines?: { auctus?: { deals?: Deal[] } };
          };
          if (!cancelled) setDeals(d.pipelines?.auctus?.deals ?? []);
        }
        if (leadsRes.ok) {
          const l = (await leadsRes.json()) as {
            leads?: { company: string; phone: string; phoneConfidence: string }[];
          };
          const map: Record<string, { phone: string; confidence: string }> = {};
          for (const lead of l.leads ?? []) {
            if (lead.company && lead.phone) {
              map[companyKey(lead.company)] = {
                phone: lead.phone,
                confidence: lead.phoneConfidence ?? "",
              };
            }
          }
          if (!cancelled) setPhoneByCompany(map);
        }
      } catch {
        // keep whatever we had; the funnel still shows counts from the aggregate
      }
    };
    load();
    const id = window.setInterval(load, 30000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, []);

  const pipelineDisplay =
    dashboard.pipelineValue > 0
      ? money(dashboard.pipelineValue)
      : dashboard.acvUnsetCount > 0
        ? "— (ACV unset)"
        : "—";
  const wonDisplay = dashboard.wonValue > 0 ? money(dashboard.wonValue) : "—";

  // Group the loaded deals by stage for the always-on inline breakdown.
  const dealsByStage: Record<string, Deal[]> = {};
  if (deals) {
    for (const d of deals) (dealsByStage[d.stage] ??= []).push(d);
  }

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
        ) : null}
      </div>

      <div className="flex flex-col gap-1.5">
        {STAGE_ROWS.map((s, i) => {
          const count = counts[i];
          const pct = Math.round((count / max) * 100);
          return (
            <div key={s.key} className="flex items-center gap-3 px-1 py-0.5">
              <span className="w-28 shrink-0 truncate text-[11px] text-[var(--text-dim)]">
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
            </div>
          );
        })}
      </div>

      {/* Always-on lead details — every stage with deals, listed inline. */}
      {deals && deals.length > 0 ? (
        <div className="flex flex-col gap-3 border-t pt-3" style={{ borderColor: "var(--accent-edge)" }}>
          {STAGE_ROWS.map((s) => {
            const stageDeals = dealsByStage[s.key] ?? [];
            if (stageDeals.length === 0) return null;
            return (
              <div key={s.key} className="flex flex-col gap-1.5">
                <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                  {s.label} · {stageDeals.length} lead{stageDeals.length === 1 ? "" : "s"}
                </span>
                {stageDeals.map((d) => {
                  const ph = phoneByCompany[companyKey(d.title)];
                  return (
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
                        <div className="text-[10px] tabular-nums text-[var(--text-dim)]">
                          {ph ? (
                            <>
                              {ph.phone}
                              {ph.confidence ? (
                                <span className="text-[var(--text-faint)]"> · {ph.confidence}</span>
                              ) : null}
                            </>
                          ) : (
                            <span className="text-[var(--text-faint)]">no phone</span>
                          )}
                        </div>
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
                  );
                })}
              </div>
            );
          })}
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
