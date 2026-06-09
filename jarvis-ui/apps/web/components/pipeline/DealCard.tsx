"use client";

import { BAND_COLOR, type Deal, type PipelineConfig } from "@/config/pipelines";

/** YYYY-MM-DD string for "today" in local time. */
function todayStr(): string {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

function fmtAcv(acv: number | null): string | null {
  if (acv === null || acv === undefined || Number.isNaN(acv)) return null;
  return `$${acv.toLocaleString()}`;
}

/**
 * One deal card in the Kanban. Draggable; click to edit. Surfaces the
 * qualification at a glance: score badge band-colored, the BANT/D2D checklist as
 * filled/empty dots, ACV, and an overdue next-touch in rose. Disqualified deals
 * render struck-through and dimmed — visibly out of the active funnel.
 */
export function DealCard({
  deal,
  config,
  onEdit,
  onDragStart,
}: {
  deal: Deal;
  config: PipelineConfig;
  onEdit: (deal: Deal) => void;
  onDragStart: (id: string) => void;
}) {
  const acv = fmtAcv(deal.acv);
  const overdue = deal.next_touch !== "" && deal.next_touch < todayStr();
  const band = deal.qual.band;
  const dq = deal.qual.disqualified;

  return (
    <div
      draggable
      onDragStart={(e) => {
        e.dataTransfer.setData("text/plain", deal.id);
        e.dataTransfer.effectAllowed = "move";
        onDragStart(deal.id);
      }}
      onClick={() => onEdit(deal)}
      className="group cursor-pointer rounded-md border p-2.5 transition-colors hover:border-[var(--accent)]"
      style={{
        background: "var(--bg-raised)",
        borderColor: "var(--accent-edge)",
        opacity: dq ? 0.5 : 1,
      }}
    >
      <div className="flex items-start justify-between gap-2">
        <div className="min-w-0">
          <div
            className="truncate text-[12.5px] font-medium text-[var(--text)]"
            style={dq ? { textDecoration: "line-through" } : undefined}
          >
            {deal.title || "—"}
          </div>
          {deal.subtitle ? (
            <div className="truncate text-[10.5px] text-[var(--text-faint)]">{deal.subtitle}</div>
          ) : null}
        </div>
        <span
          className="shrink-0 rounded px-1.5 py-0.5 text-[10px] font-semibold tabular-nums"
          style={{ color: BAND_COLOR[band], background: `color-mix(in srgb, ${BAND_COLOR[band]} 14%, transparent)` }}
          title={`${band} · fit ${deal.qual.fit} / intent ${deal.qual.intent}`}
        >
          {deal.qual.score}
        </span>
      </div>

      <div className="mt-2 flex items-center justify-between gap-2">
        <div className="flex items-center gap-1" title={config.checklist.map((c) => c.label).join(" · ")}>
          {config.checklist.map((c) => (
            <span
              key={c.key}
              className="h-1.5 w-1.5 rounded-full"
              style={{
                background: deal.qual.checklist[c.key] ? "var(--accent)" : "transparent",
                border: deal.qual.checklist[c.key] ? "none" : "1px solid var(--text-faint)",
              }}
              title={c.label}
            />
          ))}
        </div>
        <div className="flex items-center gap-2 text-[10px] tabular-nums">
          {acv ? <span className="text-[var(--text-dim)]">{acv}</span> : null}
          {deal.next_touch ? (
            <span style={{ color: overdue ? BAND_COLOR.hot : "var(--text-faint)" }} title="next touch">
              {overdue ? "⚠ " : ""}
              {deal.next_touch.slice(5)}
            </span>
          ) : null}
        </div>
      </div>
    </div>
  );
}
