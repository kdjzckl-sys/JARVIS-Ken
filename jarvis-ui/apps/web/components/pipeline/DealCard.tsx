"use client";

import { memo, useEffect, useRef, useState } from "react";
import {
  BAND_COLOR,
  PRIORITY_COLOR,
  PRIORITY_LABEL,
  autoPriorityScore,
  workRankTier,
  WORK_RANK_COLOR,
  todayStr,
  type Deal,
  type Priority,
  type PipelineConfig,
} from "@/config/pipelines";
import type { LeadVerdict } from "@/lib/outbound-engine.mjs";
import { VerificationDots } from "./VerificationDots";
import { RoutedChips } from "./RoutedChips";
import { LAMBO_COLOR } from "./channels";
import { OPEN_COLOR } from "@/lib/openToday.mjs";
import { focusRank, stateOf } from "@/lib/market.mjs";

const PRIORITY_OPTIONS: Array<"green" | "yellow" | "red"> = ["green", "yellow", "red"];

/** Swallow card-level click/drag so interacting with the control never opens the
 *  editor or starts a card drag. */
function swallow(e: { stopPropagation: () => void }): void {
  e.stopPropagation();
}

/**
 * The R/Y/G priority control. The dot shows the current flag (hollow when
 * unset); clicking opens a tiny traffic-light picker. Picking a color sets it
 * (clicking the active color again clears it); × clears. Kenneth's override —
 * it beats the computed band for sort order.
 */
function PriorityControl({
  value,
  onChange,
}: {
  value: Priority;
  onChange: (p: Priority) => void;
}) {
  const [open, setOpen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!open) return;
    const onDoc = (e: MouseEvent) => {
      if (ref.current && !ref.current.contains(e.target as Node)) setOpen(false);
    };
    document.addEventListener("mousedown", onDoc);
    return () => document.removeEventListener("mousedown", onDoc);
  }, [open]);

  const color = value ? PRIORITY_COLOR[value] : null;

  return (
    <div
      ref={ref}
      className="relative shrink-0"
      draggable={false}
      onMouseDown={swallow}
      onClick={swallow}
    >
      <button
        type="button"
        aria-label={value ? `Priority: ${PRIORITY_LABEL[value]} — change` : "Set priority"}
        title={value ? `${PRIORITY_LABEL[value]} — click to change` : "Set priority"}
        onClick={(e) => {
          swallow(e);
          setOpen((o) => !o);
        }}
        className="grid h-3.5 w-3.5 place-items-center rounded-full transition-transform hover:scale-110"
        style={{
          background: color ?? "transparent",
          border: color ? "none" : "1px solid var(--text-faint)",
          boxShadow: color ? `0 0 6px ${color}` : "none",
        }}
      />
      {open ? (
        <div
          className="absolute left-0 top-5 z-20 flex items-center gap-1.5 rounded-md border p-1.5 shadow-lg"
          style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
        >
          {PRIORITY_OPTIONS.map((opt) => (
            <button
              key={opt}
              type="button"
              title={PRIORITY_LABEL[opt]}
              aria-label={PRIORITY_LABEL[opt]}
              onClick={(e) => {
                swallow(e);
                onChange(value === opt ? null : opt);
                setOpen(false);
              }}
              className="h-4 w-4 rounded-full transition-transform hover:scale-110"
              style={{
                background: PRIORITY_COLOR[opt],
                outline: value === opt ? "2px solid var(--text)" : "none",
                outlineOffset: "1px",
              }}
            />
          ))}
          <button
            type="button"
            title="Clear priority"
            aria-label="Clear priority"
            onClick={(e) => {
              swallow(e);
              onChange(null);
              setOpen(false);
            }}
            className="grid h-4 w-4 place-items-center rounded-full text-[11px] leading-none text-[var(--text-faint)] hover:text-[var(--text)]"
            style={{ border: "1px solid var(--text-faint)" }}
          >
            ×
          </button>
        </div>
      ) : null}
    </div>
  );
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
 *
 * `interactive` gates the click-to-edit + hover affordance. Both boards now run
 * interactive: click a card to open the editor and reassign its stage (or any
 * field) regardless of which stage it's in. The Auctus board additionally
 * surfaces the lead's `phone` inline. Drag-to-move and the priority control stay
 * live in both modes.
 */
function DealCardImpl({
  deal,
  config,
  onEdit,
  onDragStart,
  onPriority,
  onScript,
  interactive = true,
  phone,
  verdict,
  showOutbound = false,
  dim = false,
  onReply,
  openBadge,
}: {
  deal: Deal;
  config: PipelineConfig;
  onEdit: (deal: Deal) => void;
  onDragStart: (id: string) => void;
  onPriority: (id: string, priority: Priority) => void;
  onScript?: (deal: Deal) => void;
  interactive?: boolean;
  phone?: { phone: string; confidence: string } | null;
  /** dyno verdict for this lead (Auctus outbound) — drives dots + routed chips. */
  verdict?: LeadVerdict;
  /** Render the outbound row (verification dots + routed chips) — outbound zone only. */
  showOutbound?: boolean;
  /** Dimmed because a channel-band filter is active and this lead isn't in it. */
  dim?: boolean;
  /** reply → lambo (Contacted cards only). */
  onReply?: (deal: Deal) => void;
  /** Open-today status + badge text (lib/openTodayServer.ts). Absent = hours unknown. */
  openBadge?: { s: string; b: string | null };
}) {
  const today = todayStr();
  const acv = fmtAcv(deal.acv);
  const overdue = deal.next_touch !== "" && deal.next_touch < today;
  const band = deal.qual.band;
  const dq = deal.qual.disqualified;
  const touches = deal.touchpoints ?? 0;
  const lastContacted = deal.last_contacted || "";
  // Lambo's live work-rank — what drives the sort. Surface it so "top of the list
  // = high priority" is legible on the card itself. Hidden for terminal/dq deals.
  const rank = autoPriorityScore(deal, today);
  const rankTier = workRankTier(rank);
  const showRank = !dq && rank > 0;

  return (
    <div
      draggable
      onDragStart={(e) => {
        e.dataTransfer.setData("text/plain", deal.id);
        e.dataTransfer.effectAllowed = "move";
        onDragStart(deal.id);
      }}
      onClick={interactive ? () => onEdit(deal) : undefined}
      role="listitem"
      tabIndex={interactive ? 0 : undefined}
      aria-label={`${deal.title || "deal"} — open`}
      onKeyDown={
        interactive
          ? (e) => {
              if (e.key === "Enter" || e.key === " ") {
                e.preventDefault();
                onEdit(deal);
              }
            }
          : undefined
      }
      className={`group rounded-md border p-2.5 transition-colors ${
        interactive ? "cursor-pointer hover:border-[var(--accent)]" : ""
      }`}
      style={{
        background: "var(--bg-raised)",
        borderColor: "var(--accent-edge)",
        borderLeft: deal.priority
          ? `3px solid ${PRIORITY_COLOR[deal.priority]}`
          : showRank
            ? `3px solid ${WORK_RANK_COLOR[rankTier]}`
            : undefined,
        opacity: dq ? 0.5 : dim ? 0.35 : 1,
        // Native list virtualization: the browser skips layout/paint for cards
        // off-screen, so a 1,000-card column scrolls without jank and no JS
        // windowing / dependency. The intrinsic size keeps the scrollbar honest.
        contentVisibility: "auto",
        containIntrinsicSize: "0 104px",
      }}
    >
      <div className="flex items-start justify-between gap-2">
        <div className="flex min-w-0 items-start gap-1.5">
          <div className="mt-0.5">
            <PriorityControl
              value={deal.priority}
              onChange={(p) => onPriority(deal.id, p)}
            />
          </div>
          <div className="min-w-0">
            <div className="flex items-center gap-1.5">
              <span
                className="truncate text-[12.5px] font-medium text-[var(--text)]"
                style={dq ? { textDecoration: "line-through" } : undefined}
              >
                {deal.title || "—"}
              </span>
              {deal.segment === "franchisee" ? (
                <span
                  className="shrink-0 rounded px-1 py-px text-[8.5px] font-semibold uppercase leading-none tracking-wide"
                  style={{ color: "#fbbf24", background: "color-mix(in srgb, #fbbf24 14%, transparent)" }}
                  title={`Franchisee-owned (${deal.brand}) — independently owned under a brand license. Kept in the dial pool.`}
                >
                  {deal.brand || "franchise"}
                </span>
              ) : deal.segment === "corporate" ? (
                <span
                  className="shrink-0 rounded px-1 py-px text-[8.5px] font-semibold uppercase leading-none tracking-wide"
                  style={{ color: "#fb7185", background: "color-mix(in srgb, #fb7185 14%, transparent)" }}
                  title={`Corporate-owned (${deal.brand}) — company runs the office (central ops/procurement). Off-target for Auctus.`}
                >
                  corp · {deal.brand}
                </span>
              ) : null}
            </div>
            {deal.subtitle ? (
              <div className="truncate text-[10.5px] text-[var(--text-faint)]">{deal.subtitle}</div>
            ) : null}
            {phone !== undefined ? (
              <div className="truncate text-[10.5px] tabular-nums text-[var(--text-dim)]">
                {phone ? (
                  <>
                    {phone.phone}
                    {phone.confidence ? (
                      <span className="text-[var(--text-faint)]"> · {phone.confidence}</span>
                    ) : null}
                  </>
                ) : (
                  <span className="text-[var(--text-faint)]">no phone</span>
                )}
              </div>
            ) : null}
            {focusRank(deal) === 0 ? (
              <span
                className="mr-1 mt-0.5 inline-block rounded px-1 py-px text-[9.5px] font-semibold leading-tight"
                style={{ color: "#fbbf24", border: "1px solid color-mix(in srgb, #fbbf24 45%, transparent)" }}
                title="Focus market (Kenneth, 2026-11-16): California leads sort to the top of every column and the dial queue. Pacific time."
              >
                {stateOf(deal)} · PT
              </span>
            ) : null}
            {openBadge?.b ? (
              <span
                className="mt-0.5 inline-block rounded px-1 py-px text-[9.5px] font-medium leading-tight"
                style={{
                  color: OPEN_COLOR[openBadge.s] ?? "var(--text-faint)",
                  background: `color-mix(in srgb, ${OPEN_COLOR[openBadge.s] ?? "#9ca3af"} 13%, transparent)`,
                  border: openBadge.s === "likely-open" ? "1px dashed currentColor" : "1px solid transparent",
                }}
                title={
                  openBadge.s === "likely-open"
                    ? "No posted hours. Weekend norm for this industry, so it sorts below verified hours."
                    : "From the business's own posted hours, checked against its local clock."
                }
              >
                {openBadge.b}
              </span>
            ) : null}
          </div>
        </div>
        <span
          className="shrink-0 rounded px-1.5 py-0.5 text-[10px] font-semibold tabular-nums"
          style={{ color: BAND_COLOR[band], background: `color-mix(in srgb, ${BAND_COLOR[band]} 14%, transparent)` }}
          title={`${band} · fit ${deal.qual.fit} / intent ${deal.qual.intent}`}
        >
          {deal.qual.score}
        </span>
      </div>

      {showOutbound ? (
        <div className="mt-1.5 flex flex-col gap-1">
          <VerificationDots checks={verdict?.checks} />
          <RoutedChips verdict={verdict} />
        </div>
      ) : null}

      <div className="mt-2 flex items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          {showRank ? (
            <span
              className="shrink-0 rounded px-1 py-0.5 text-[9.5px] font-semibold tabular-nums leading-none"
              style={{
                color: WORK_RANK_COLOR[rankTier],
                background: `color-mix(in srgb, ${WORK_RANK_COLOR[rankTier]} 14%, transparent)`,
              }}
              title={`Lambo work-rank ${rank}/100 — stage + notes + overdue + intent. Drives the sort within each priority tier.`}
            >
              ▲{rank}
            </span>
          ) : null}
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
          {touches > 0 ? (
            <span
              className="text-[10px] tabular-nums text-[var(--text-dim)]"
              title={`${touches} logged touch${touches === 1 ? "" : "es"}${lastContacted ? ` · last contacted ${lastContacted}` : ""}`}
            >
              {touches}×{lastContacted ? ` · ${lastContacted.slice(5)}` : ""}
            </span>
          ) : null}
        </div>
        <div className="flex items-center gap-2 text-[10px] tabular-nums">
          {onReply && !dq ? (
            <button
              type="button"
              aria-label="Reply — hand to lambo"
              title="Mark replied — hands the lead to lambo (leaves the outbound window)"
              draggable={false}
              onMouseDown={swallow}
              onClick={(e) => {
                swallow(e);
                onReply(deal);
              }}
              className="rounded px-1 py-0.5 text-[10px] leading-none transition-colors"
              style={{ border: `1px solid ${LAMBO_COLOR}55`, color: LAMBO_COLOR }}
            >
              reply → lambo
            </button>
          ) : null}
          {onScript && !dq ? (
            <button
              type="button"
              aria-label="Draft call script"
              title="Draft call script"
              draggable={false}
              onMouseDown={swallow}
              onClick={(e) => {
                swallow(e);
                onScript(deal);
              }}
              className="rounded px-1 py-0.5 text-[10px] leading-none text-[var(--text-faint)] transition-colors hover:text-accent"
              style={{ border: "1px solid var(--accent-edge)" }}
            >
              ☎ script
            </button>
          ) : null}
          {acv ? <span className="text-[var(--text-dim)]">{acv}</span> : null}
          {deal.next_touch ? (
            <span style={{ color: overdue ? BAND_COLOR.hot : "var(--text-faint)" }} title="next touch">
              {overdue ? "⚠ " : ""}
              {deal.next_touch.slice(5)}
            </span>
          ) : deal.updated ? (
            <span className="text-[var(--text-faint)]" title="last touch">
              {deal.updated.slice(5)}
            </span>
          ) : null}
        </div>
      </div>
    </div>
  );
}

/** Cheap deep-ish compare of a lead's verdict so a dyno tick only re-renders the
 *  cards whose verdict actually changed, not the whole board. */
function sameVerdict(a?: LeadVerdict, b?: LeadVerdict): boolean {
  if (a === b) return true;
  if (!a || !b) return false;
  return (
    a.verified === b.verified &&
    a.followup === b.followup &&
    a.blocked_reason === b.blocked_reason &&
    a.referral === b.referral &&
    a.channels.join() === b.channels.join() &&
    a.checks.icp === b.checks.icp &&
    a.checks.email === b.checks.email &&
    a.checks.phone === b.checks.phone &&
    a.checks.social === b.checks.social &&
    a.checks.compliance === b.checks.compliance
  );
}

/**
 * Memoized: re-render only when this card's own data changes. Callback props are
 * treated as behaviorally stable (ignored here), so a parent re-render — a dyno
 * tick, a search keystroke, a drag on another card — doesn't re-render every card.
 */
export const DealCard = memo(DealCardImpl, (p, n) => {
  return (
    p.deal === n.deal &&
    p.dim === n.dim &&
    p.showOutbound === n.showOutbound &&
    p.interactive === n.interactive &&
    p.phone?.phone === n.phone?.phone &&
    p.phone?.confidence === n.phone?.confidence &&
    p.openBadge?.s === n.openBadge?.s &&
    p.openBadge?.b === n.openBadge?.b &&
    sameVerdict(p.verdict, n.verdict)
  );
});
