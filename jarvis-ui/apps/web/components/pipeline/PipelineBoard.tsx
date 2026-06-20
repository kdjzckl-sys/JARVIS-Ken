"use client";

import { useState } from "react";
import { DealCard } from "./DealCard";
import { LAMBO_COLOR, type OutboundChannelKey } from "./channels";
import type { LeadVerdict } from "@/lib/outbound-engine.mjs";
import {
  priorityRank,
  autoPriorityScore,
  todayStr,
  type Deal,
  type Priority,
  type PipelineConfig,
} from "@/config/pipelines";

/** Does a lead's verdict match the active channel filter? spark = the follow-up flag. */
function matchesChannel(verdict: LeadVerdict | undefined, filter: OutboundChannelKey): boolean {
  if (!verdict) return false;
  if (filter === "spark") return verdict.followup;
  return verdict.channels.includes(filter);
}

/** Max cards rendered per column before the "show more" expander kicks in. */
const CARD_CAP = 50;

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
function sortDeals(
  deals: Deal[],
  stageIndex: number,
  hasPhone: (d: Deal) => boolean,
): Deal[] {
  const today = todayStr();
  const qualLed = stageIndex === 0 || stageIndex === 1; // Sourced or Contacted
  return [...deals].sort((a, b) => {
    if (a.qual.disqualified !== b.qual.disqualified) return a.qual.disqualified ? 1 : -1;
    const pr = priorityRank(a.priority) - priorityRank(b.priority);
    if (pr !== 0) return pr;
    // No phone → bottom of the tier (can't dial it, can't work it).
    const ph = (hasPhone(a) ? 0 : 1) - (hasPhone(b) ? 0 : 1);
    if (ph !== 0) return ph;
    if (qualLed) {
      const qd = (b.qual.score || 0) - (a.qual.score || 0);
      if (qd !== 0) return qd;
    }
    const rb = autoPriorityScore(b, today) - autoPriorityScore(a, today);
    if (rb !== 0) return rb;
    const at = a.next_touch || "9999-99-99";
    const bt = b.next_touch || "9999-99-99";
    return at.localeCompare(bt);
  });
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
  /** dyno per-lead verdicts (Auctus) — drives the cards' dots + routed chips. */
  perLead?: Record<string, LeadVerdict>;
  /** Active channel-band filter: dims cards not routed to this channel. */
  channelFilter?: OutboundChannelKey | null;
  /** reply → lambo, on a Contacted card. */
  onReply?: (deal: Deal) => void;
}) {
  const [draggingId, setDraggingId] = useState<string | null>(null);
  const [overStage, setOverStage] = useState<string | null>(null);
  // Per-column render cap: a stage with hundreds of leads (e.g. Sourced) would
  // mount hundreds of cards and bog the board. Render the top CARD_CAP by sort
  // and let the user expand a column on demand. Header count stays the true total.
  const [expanded, setExpanded] = useState<Set<string>>(new Set());

  function toggleExpanded(stageKey: string) {
    setExpanded((cur) => {
      const next = new Set(cur);
      if (next.has(stageKey)) next.delete(stageKey);
      else next.add(stageKey);
      return next;
    });
  }

  // The phone shown on a card. The deal's own `channels.phone` is canonical — BMW
  // enriched it from ALL its CSVs into the deal, so it covers every lead, not just
  // the two files the `phoneByCompany` join reads. We still take the confidence
  // label from that join when the company matches. Falls back to the join for any
  // deal without channels.
  function phoneFor(d: Deal): { phone: string; confidence: string } | null {
    const fromJoin = phoneByCompany ? phoneByCompany[companyKey(d.title)] : undefined;
    if (d.channels?.phone) {
      return { phone: d.channels.phone, confidence: fromJoin?.confidence ?? "" };
    }
    return fromJoin ?? null;
  }

  // "Has a phone" for the sort — exactly what the card resolves, so a "no phone"
  // card and a bottom-sorted card always agree.
  function hasPhone(d: Deal): boolean {
    return phoneFor(d) !== null;
  }

  function dealsIn(stageKey: string): Deal[] {
    const idx = config.stages.findIndex((s) => s.key === stageKey);
    return sortDeals(
      deals.filter((d) => d.stage === stageKey),
      idx,
      hasPhone,
    );
  }

  return (
    <div className="flex h-full gap-3 overflow-x-auto pb-2">
      {config.stages.map((stage, stageIdx) => {
        const col = dealsIn(stage.key);
        const acvSum = col.reduce((s, d) => s + (d.acv || 0), 0);
        const isOver = overStage === stage.key;
        const isExpanded = expanded.has(stage.key);
        const visible = isExpanded ? col : col.slice(0, CARD_CAP);
        const hidden = col.length - visible.length;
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
                {acvSum > 0 ? ` · $${(acvSum / 1000).toFixed(acvSum >= 10000 ? 0 : 1)}k` : ""}
              </span>
            </div>
            <div className="flex flex-1 flex-col gap-2 overflow-y-auto px-2 pb-2">
              {visible.map((d) => (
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
                />
              ))}
              {hidden > 0 ? (
                <button
                  onClick={() => toggleExpanded(stage.key)}
                  className="rounded-md border border-dashed py-2 text-[10.5px] text-[var(--text-dim)] transition-colors hover:border-[var(--accent)] hover:text-accent"
                  style={{ borderColor: "var(--accent-edge)" }}
                >
                  + show {hidden} more
                </button>
              ) : isExpanded && col.length > CARD_CAP ? (
                <button
                  onClick={() => toggleExpanded(stage.key)}
                  className="rounded-md border border-dashed py-2 text-[10.5px] text-[var(--text-faint)] transition-colors hover:border-[var(--accent)] hover:text-accent"
                  style={{ borderColor: "var(--accent-edge)" }}
                >
                  − show less
                </button>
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
