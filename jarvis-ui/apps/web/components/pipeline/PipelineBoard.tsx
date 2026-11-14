"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { DealCard } from "./DealCard";
import { LAMBO_COLOR, type OutboundChannelKey } from "./channels";
import type { LeadVerdict } from "@/lib/outbound-engine.mjs";
import {
  autoPriorityScore,
  todayStr,
  type Deal,
  type Priority,
  type PipelineConfig,
} from "@/config/pipelines";
// The ranking tiers themselves, shared with the dial queue. `priorityRank` is
// no longer imported here because the comparator owns that tier now — importing
// it back is how the two orders would start to drift again.
import { sortLeads } from "@/lib/leadOrder.mjs";
import { openRank } from "@/lib/openToday.mjs";
import { fmtMoney } from "@/lib/pipelineStats.mjs";

/** Does a lead's verdict match the active channel filter? spark = the follow-up flag. */
function matchesChannel(verdict: LeadVerdict | undefined, filter: OutboundChannelKey): boolean {
  if (!verdict) return false;
  if (filter === "spark") return verdict.followup;
  return verdict.channels.includes(filter);
}

/** Normalized company key — mirrors `lib/leads.ts` so the BMW phone join matches
 * the dashboard's own dedupe. */
function companyKey(name: string): string {
  return name
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

/**
 * Sort within a column: disqualified sink to the bottom; then Kenneth's manual
 * priority (green → yellow → unset → red); then the work order. Manual priority
 * is his override; everything he hasn't flagged is ordered by qualification and
 * work-rank, recomputed every render.
 *
 * A lead with no phone can't be worked on the pipeline, so it sinks to the bottom
 * of its priority tier — just above disqualified — regardless of how it scores.
 * Kenneth's manual R/Y/G flag still wins above that (an explicit green stays up).
 *
 * The rest of the work order is stage-aware. In the two outbound stages —
 * **Sourced** and **Contacted** — Lambo organizes by **qualification first** (the
 * Fit×Intent score), so the best buyers top the column. In Sourced that's
 * effectively Fit (intent is 0 pre-contact); in Contacted the work-rank tiebreak
 * folds in the note signals (momentum / objections) — qualification *and* notes.
 * Later stages (replied → meeting → proposal) stay work-rank-led, where urgency
 * to act on a live deal should drive the list over raw buyer-fit.
 */
/*
 * The comparator itself lives in lib/leadOrder.mjs, shared with the dial queue.
 * It used to live here alone, which is how the two screens ended up ranking the
 * same book differently: the dialer's own sort never read `priority` at all, so
 * a lead flagged RED on this board sorted like any other on the surface that
 * decides which number gets called.
 *
 * ALL THREE INPUTS ARE NOW THE SAME ON BOTH SURFACES, which is what makes the
 * orders identical by construction rather than by coincidence:
 *   - hasPhone     both join bosch's enrichment sidecar (see `phoneFor`)
 *   - attemptsOf   both read `call` rows from the same append-only log
 *   - rankOf       the same autoPriorityScore on the same ET day
 * Each was a real divergence when it was missing here. The last one to fall was
 * attempts: the one lead in the book with a logged call sat at position 545 on
 * this board and 641 on the handset, and nothing on either screen said why.
 *
 * The qual-led rule also moved into the comparator, keyed on the STAGE rather
 * than on a column index — same two stages (Sourced, Contacted), stated in a
 * way a second caller can't get wrong.
 */
function sortDeals(
  deals: Deal[],
  _stageIndex: number,
  hasPhone: (d: Deal) => boolean,
  attemptsOf: (d: Deal) => number,
  openRankOf?: (d: Deal) => number,
): Deal[] {
  const today = todayStr();
  return sortLeads(deals, {
    hasPhone,
    attemptsOf,
    rankOf: (d) => autoPriorityScore(d, today),
    openRankOf,
  });
}

/**
 * Cards mounted per column before scrolling asks for more. Measured 2026-11-12
 * with every card mounted (1,501 cards, 51,294 DOM nodes): a 2.4 s main-thread
 * freeze on load and ~500 ms on every search keystroke. `content-visibility`
 * saves layout and paint, not React's own work of building and diffing each
 * card. Kenneth works the top of each column, the sort puts the right leads
 * there, and the column header still counts the whole column.
 */
const FIRST_PAGE = 60;
const NEXT_PAGE = 120;

/**
 * Sits after a column's last mounted card and asks for the next page when the
 * column is scrolled to within ~2 screens of it. A plain button too, for a
 * browser where the observer never fires.
 */
function MoreCards({ shown, total, onMore }: { shown: number; total: number; onMore: () => void }) {
  const ref = useRef<HTMLButtonElement | null>(null);
  const more = useRef(onMore);
  useEffect(() => {
    more.current = onMore;
  });
  useEffect(() => {
    const el = ref.current;
    if (!el || typeof IntersectionObserver === "undefined") return;
    const io = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting)) more.current();
      },
      { root: el.parentElement, rootMargin: "0px 0px 1200px 0px" },
    );
    io.observe(el);
    return () => io.disconnect();
  }, [shown]);
  return (
    <button
      ref={ref}
      onClick={onMore}
      className="rounded px-1 py-2 text-center text-[10px] text-[var(--text-faint)] hover:text-accent"
    >
      showing {shown} of {total} · more
    </button>
  );
}

/**
 * The Kanban: one column per stage, cards sorted by qualification. Native HTML5
 * drag-and-drop — drop a card on a column to move it (optimistic, persisted via
 * onMove). Each column header shows count and, where it matters, summed ACV.
 */
export function PipelineBoard({
  config,
  deals,
  onMove,
  onEdit,
  onPriority,
  onScript,
  interactive = true,
  phoneByCompany,
  enrichedPhones,
  callAttempts,
  openToday,
  dialableByStage,
  perLead,
  channelFilter,
  onReply,
}: {
  config: PipelineConfig;
  deals: Deal[];
  onMove: (id: string, toStage: string) => void;
  onEdit: (deal: Deal) => void;
  onPriority: (id: string, priority: Priority) => void;
  onScript?: (deal: Deal) => void;
  interactive?: boolean;
  phoneByCompany?: Record<string, { phone: string; confidence: string }>;
  /** bosch's sidecar, keyed by lead id — the same join the dial queue makes. */
  enrichedPhones?: Record<string, { phone: string; confidence: string }>;
  /** lead id -> logged call attempts, from the same log the dial lane reads. */
  callAttempts?: Record<string, number>;
  /**
   * lead id -> open-today status + badge, the same map the dial queue sorts by.
   * Kenneth 11-14: leads open today go to the top of each column.
   */
  openToday?: Record<string, { s: string; b: string | null }>;
  /**
   * stage key -> how many of that column can be DIALED right now, from
   * /api/dial/stages. The column count and this differ by 334 across the two
   * cold stages, 302 of which is leads with no phone number at all. Both are
   * shown in the header, and the handset shows the identical pair, so neither
   * screen can look like it is under-reporting the other.
   */
  dialableByStage?: Record<string, number>;
  /** dyno per-lead verdicts (Auctus) — drives the cards' dots + routed chips. */
  perLead?: Record<string, LeadVerdict>;
  /** Active channel-band filter: dims cards not routed to this channel. */
  channelFilter?: OutboundChannelKey | null;
  /** reply → lambo, on a Contacted card. */
  onReply?: (deal: Deal) => void;
}) {
  const [draggingId, setDraggingId] = useState<string | null>(null);
  const [overStage, setOverStage] = useState<string | null>(null);
  // Cards mounted per column (see FIRST_PAGE). Every card still carries CSS
  // `content-visibility:auto`, so the mounted ones skip off-screen layout too.
  const [limits, setLimits] = useState<Record<string, number>>({});
  const showMore = useCallback(
    (stageKey: string) => setLimits((l) => ({ ...l, [stageKey]: (l[stageKey] ?? FIRST_PAGE) + NEXT_PAGE })),
    [],
  );

  // The phone shown on a card. The deal's own `channels.phone` is canonical — BMW
  // enriched it from ALL its CSVs into the deal, so it covers every lead, not just
  // the two files the `phoneByCompany` join reads. We still take the confidence
  // label from that join when the company matches. Falls back to the join for any
  // deal without channels.
  const phoneFor = useCallback(
    (d: Deal): { phone: string; confidence: string } | null => {
      const fromJoin = phoneByCompany ? phoneByCompany[companyKey(d.title)] : undefined;
      if (d.channels?.phone) {
        return { phone: d.channels.phone, confidence: fromJoin?.confidence ?? "" };
      }
      if (fromJoin) return fromJoin;
      // Last: bosch's sidecar, keyed by id. deals.json is never written by
      // enrichment, so this read is the only path from a harvested number to
      // this card — and to `hasPhone`, which decides where the card sorts. The
      // dial queue has always made this join; the board did not, which is why a
      // handful of leads sat at the bottom of a column here and near the top of
      // the call list. Same data, same order, both screens.
      return enrichedPhones?.[d.id] ?? null;
    },
    [phoneByCompany, enrichedPhones],
  );

  // Sorted columns, recomputed only when the leads or a sort input changes. A
  // drag crossing into another column sets `overStage`, and that used to re-sort
  // the whole book on every crossing.
  const columns = useMemo(() => {
    // "Has a phone" for the sort — exactly what the card resolves, so a "no
    // phone" card and a bottom-sorted card always agree.
    const hasPhone = (d: Deal) => phoneFor(d) !== null;
    const attemptsOf = (d: Deal) => callAttempts?.[d.id] ?? 0;
    const openRankOf = openToday ? (d: Deal) => openRank(openToday[d.id]) : undefined;
    const byStage: Record<string, Deal[]> = {};
    for (const s of config.stages) byStage[s.key] = [];
    for (const d of deals) byStage[d.stage]?.push(d);
    const out: Record<string, Deal[]> = {};
    config.stages.forEach((s, idx) => {
      out[s.key] = sortDeals(byStage[s.key], idx, hasPhone, attemptsOf, openRankOf);
    });
    return out;
  }, [deals, config.stages, phoneFor, callAttempts, openToday]);

  return (
    <div className="flex h-full gap-3 overflow-x-auto pb-2">
      {config.stages.map((stage, stageIdx) => {
        const col = columns[stage.key] ?? [];
        const limit = limits[stage.key] ?? FIRST_PAGE;
        const shownCards = col.length > limit ? col.slice(0, limit) : col;
        const acvSum = col.reduce((s, d) => s + (d.acv || 0), 0);
        const dialable = dialableByStage?.[stage.key];
        const isOver = overStage === stage.key;
        // Outbound zone = the first two stages (Sourced, Contacted) when dyno
        // data is present; Replied is where lambo takes over.
        const outboundZone = perLead !== undefined && (stageIdx === 0 || stageIdx === 1);
        const isReplied = stage.key === "replied";
        return (
          <div
            key={stage.key}
            onDragOver={(e) => {
              e.preventDefault();
              e.dataTransfer.dropEffect = "move";
              if (overStage !== stage.key) setOverStage(stage.key);
            }}
            onDragLeave={() => setOverStage((s) => (s === stage.key ? null : s))}
            onDrop={(e) => {
              e.preventDefault();
              const id = e.dataTransfer.getData("text/plain") || draggingId;
              setOverStage(null);
              setDraggingId(null);
              if (id) onMove(id, stage.key);
            }}
            className="flex w-60 shrink-0 flex-col rounded-lg border transition-colors"
            style={{
              borderColor: isOver ? "var(--accent)" : "var(--accent-edge)",
              background: isOver ? "color-mix(in srgb, var(--accent) 7%, transparent)" : "transparent",
            }}
          >
            <div
              className="flex items-center justify-between px-3 py-2"
              style={
                outboundZone
                  ? { borderTop: "2px solid var(--accent)", borderTopLeftRadius: 8, borderTopRightRadius: 8 }
                  : isReplied
                    ? { borderTop: `2px solid ${LAMBO_COLOR}`, borderTopLeftRadius: 8, borderTopRightRadius: 8 }
                    : undefined
              }
            >
              <span className="flex items-center gap-1.5">
                <span
                  className="text-[11px] font-medium uppercase tracking-wide2"
                  style={{ color: stage.terminal === "lost" ? "var(--text-faint)" : "var(--text-dim)" }}
                >
                  {stage.label}
                </span>
                {outboundZone ? (
                  <span
                    className="rounded px-1 py-0.5 text-[8.5px] font-semibold uppercase tracking-wide2"
                    style={{ color: "var(--accent)", background: "color-mix(in srgb, var(--accent) 14%, transparent)" }}
                    title="dyno's outbound window"
                  >
                    outbound
                  </span>
                ) : isReplied ? (
                  <span
                    className="rounded px-1 py-0.5 text-[8.5px] font-semibold uppercase tracking-wide2"
                    style={{ color: LAMBO_COLOR, background: `color-mix(in srgb, ${LAMBO_COLOR} 14%, transparent)` }}
                    title="lambo owns replies"
                  >
                    lambo
                  </span>
                ) : null}
              </span>
              <span className="text-[10px] tabular-nums text-[var(--text-faint)]">
                {col.length}
                {/* Dialable-now, beside the column count and never instead of
                    it. Same pair the handset's stage chip shows. */}
                {dialable !== undefined && dialable !== col.length ? (
                  <span
                    className="text-emerald-400/70"
                    title={`${dialable} of these ${col.length} can be dialed now — the rest have no number, are enterprise targets, or share a switchboard with a higher-ranked lead`}
                  >
                    {" · "}
                    {dialable} dialable
                  </span>
                ) : null}
                {acvSum > 0 ? ` · ${fmtMoney(acvSum)}` : ""}
              </span>
            </div>
            <div
              className="flex flex-1 flex-col gap-2 overflow-y-auto px-2 pb-2"
              role="list"
              aria-label={`${stage.label} — ${col.length} lead${col.length === 1 ? "" : "s"}`}
            >
              {shownCards.map((d) => (
                <DealCard
                  key={d.id}
                  deal={d}
                  config={config}
                  onEdit={onEdit}
                  onDragStart={setDraggingId}
                  onPriority={onPriority}
                  onScript={onScript}
                  interactive={interactive}
                  phone={phoneByCompany ? phoneFor(d) : undefined}
                  verdict={perLead?.[d.id]}
                  showOutbound={outboundZone}
                  dim={channelFilter ? !matchesChannel(perLead?.[d.id], channelFilter) : false}
                  onReply={stage.key === "contacted" ? onReply : undefined}
                  openBadge={openToday?.[d.id]}
                />
              ))}
              {shownCards.length < col.length ? (
                <MoreCards shown={shownCards.length} total={col.length} onMore={() => showMore(stage.key)} />
              ) : null}
              {col.length === 0 ? (
                <div className="px-1 py-3 text-center text-[10px] text-[var(--text-faint)]">—</div>
              ) : null}
            </div>
          </div>
        );
      })}
    </div>
  );
}
