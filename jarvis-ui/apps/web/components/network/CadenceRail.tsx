"use client";

import { useMemo } from "react";
import type { ContactView } from "@/lib/network";
import { laneMeta } from "./lane";

/**
 * THE CADENCE RAIL — the signature element of the /network board.
 *
 * Every other view of this CRM is a list, and a list is the one shape that
 * cannot show the thing that actually governs this area: SEQUENCING. The rules
 * in `contacts/README.md` and `areas/network/state.md` are all statements about
 * spacing in time — the four SHU Alumni Board members deliberately spread across
 * ten weeks so a later draft can cite an earlier reply; one door per house; the
 * s-and-t ceiling of 4-8 weeks that makes a cold PM touch a one-shot asset. Read
 * as rows in a table, those are eight dates you have to subtract in your head.
 * Plotted on a shared time axis, the spread IS the picture.
 *
 * So: one horizontal time axis, a hard line at today, and one track per lane.
 * Left of the line is overdue and deliberately cramped — 21 days of runway
 * against 84 on the right — because being late should look like a squeeze, not
 * like more room. A track that clusters is a campaign; a track that spaces out
 * is a network. Kenneth can see which one he is running without reading a date.
 *
 * Colour is lane identity (already defined in `lane.ts` as cadence temperature),
 * except past the today line where everything goes coral: once you are late, the
 * lane you are late in matters less than the fact of it.
 */

/** Days of overdue runway rendered left of the today line. */
const PAST_DAYS = 21;
/** Days of staged runway rendered right of it — 12 weeks covers the board spread. */
const FUTURE_DAYS = 84;
const SPAN = PAST_DAYS + FUTURE_DAYS;

/** Local YYYY-MM-DD difference in whole days. Null when either side is unparseable. */
function dayDelta(from: string, to: string): number | null {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(from) || !/^\d{4}-\d{2}-\d{2}$/.test(to)) return null;
  const a = Date.UTC(+from.slice(0, 4), +from.slice(5, 7) - 1, +from.slice(8, 10));
  const b = Date.UTC(+to.slice(0, 4), +to.slice(5, 7) - 1, +to.slice(8, 10));
  return Math.round((b - a) / 86_400_000);
}

/** Position on the axis as a percentage, or null when the date is off-rail. */
function axisPercent(days: number): number {
  return ((days + PAST_DAYS) / SPAN) * 100;
}

const TODAY_PCT = axisPercent(0);

export interface RailMark {
  key: string;
  label: string;
  sub: string;
  /** Whole days from today. Negative = overdue. */
  days: number;
  color: string;
  /** Opens the contact drawer. Alumni rows have no drawer, so this is optional. */
  slug?: string;
  priority: string;
  blocked: boolean;
}

export interface RailTrack {
  id: string;
  label: string;
  color: string;
  /** The lane's own rule, shown as the track's caption. */
  rule: string;
  marks: RailMark[];
}

// ── track builders ────────────────────────────────────────────────────────

/** extro: one track per network lane, contacts plotted on next/planned touch. */
export function contactTracks(contacts: ContactView[], today: string): RailTrack[] {
  const byLane = new Map<string, ContactView[]>();
  for (const c of contacts) {
    const lane = c.lane || "unassigned";
    const list = byLane.get(lane);
    if (list) list.push(c);
    else byLane.set(lane, [c]);
  }

  const tracks: RailTrack[] = [];
  for (const [lane, list] of byLane) {
    const meta = laneMeta(lane);
    const marks: RailMark[] = [];
    for (const c of list) {
      const target = c.due.target;
      if (!target) continue;
      const days = dayDelta(today, target);
      if (days === null) continue;
      marks.push({
        key: c.slug,
        label: c.name,
        sub: `${c.firm || c.role || meta.label} · ${target}`,
        days,
        color: meta.color,
        slug: c.slug,
        priority: c.priority,
        blocked: Boolean(c.blockedBy),
      });
    }
    if (!marks.length) continue;
    const ceiling = list[0]?.cadence?.maxDays ?? null;
    tracks.push({
      id: lane,
      label: meta.label,
      color: meta.color,
      rule: ceiling ? `ceiling ${ceiling}d · ${meta.game}` : meta.game,
      marks: marks.sort((a, b) => a.days - b.days),
    });
  }
  // Busiest lane first — the one with the most scheduled work earns the top track.
  return tracks.sort((a, b) => b.marks.length - a.marks.length);
}

/**
 * THERE IS DELIBERATELY NO ALUMNI RAIL.
 *
 * The obvious symmetry — a rail for extro, a rail for pirate — is wrong here,
 * and the data says so. Every `next touch` cell in `alumni/pipeline.md` holds a
 * CONDITION rather than a date: "after Glory/Reddy reply", "fall first touch",
 * "Kenneth to send (Draft K)", "route via Stillman, not cold". Sixteen rows, no
 * parseable date among them.
 *
 * That is not missing data. extro schedules relationships on a calendar; pirate
 * advances one institutional ask through dependencies, and its rows are gated on
 * a reply, a send, or a term starting — none of which is a day. Plotting them on
 * a time axis would render an empty rail at best, and at worst would invite
 * someone to fill the column with invented dates so the picture looked complete.
 *
 * The pirate desk gets a stage funnel instead (`FunnelPanel`), which shows what
 * its data actually is: where each row is stuck, and on what.
 */

// ── component ─────────────────────────────────────────────────────────────

export function CadenceRail({
  tracks,
  onOpen,
  emptyNote,
}: {
  tracks: RailTrack[];
  onOpen?: (slug: string) => void;
  emptyNote: string;
}) {
  const offRail = useMemo(
    () =>
      tracks.reduce(
        (n, t) => n + t.marks.filter((m) => m.days < -PAST_DAYS || m.days > FUTURE_DAYS).length,
        0,
      ),
    [tracks],
  );

  if (!tracks.length) {
    return (
      <div
        className="rounded border border-dashed px-4 py-6 text-[12px] text-[var(--text-dim)]"
        style={{ borderColor: "var(--accent-edge)" }}
      >
        {emptyNote}
      </div>
    );
  }

  return (
    <div className="select-none">
      <Axis />

      <div className="mt-1 space-y-px">
        {tracks.map((track) => (
          <Track key={track.id} track={track} onOpen={onOpen} />
        ))}
      </div>

      <div className="mt-2 flex flex-wrap items-center gap-x-4 gap-y-1 font-mono text-[9.5px] text-[var(--text-faint)]">
        <span>
          <span style={{ color: "var(--urgent)" }}>■</span> overdue
        </span>
        <span>
          <span style={{ color: "var(--accent)" }}>■</span> due today
        </span>
        <span>ring = hard-blocked, never fires</span>
        {offRail > 0 && (
          <span>
            {offRail} beyond the {PAST_DAYS}d/{FUTURE_DAYS}d window, pinned to the edge
          </span>
        )}
      </div>
    </div>
  );
}

function Axis() {
  const ticks = [
    { days: -14, label: "-2w" },
    { days: 0, label: "today" },
    { days: 14, label: "+2w" },
    { days: 28, label: "+4w" },
    { days: 56, label: "+8w" },
    { days: 84, label: "+12w" },
  ];
  return (
    <div className="relative h-4 pl-[104px]">
      <div className="relative h-full">
        {ticks.map((t) => {
          const pct = axisPercent(t.days);
          const isToday = t.days === 0;
          return (
            <span
              key={t.label}
              className="absolute top-0 -translate-x-1/2 font-mono text-[9px] uppercase tracking-wide2 whitespace-nowrap"
              style={{
                left: `${pct}%`,
                color: isToday ? "var(--accent)" : "var(--text-faint)",
              }}
            >
              {t.label}
            </span>
          );
        })}
      </div>
    </div>
  );
}

function Track({ track, onOpen }: { track: RailTrack; onOpen?: (slug: string) => void }) {
  return (
    <div className="group flex items-stretch">
      <div className="w-[104px] shrink-0 pr-3 text-right">
        <div
          className="truncate text-[10.5px] font-medium uppercase tracking-wide2"
          style={{ color: track.color }}
          title={track.label}
        >
          {track.label}
        </div>
        <div className="truncate font-mono text-[8.5px] text-[var(--text-faint)]" title={track.rule}>
          {track.rule}
        </div>
      </div>

      <div
        className="relative h-11 flex-1 rounded-sm"
        style={{ background: "rgba(233,231,225,0.022)" }}
        role="group"
        aria-label={`${track.label} — ${track.marks.length} scheduled`}
      >
        {/* the lane's own hairline, so an empty stretch still reads as a track */}
        <div
          className="absolute inset-x-0 top-1/2 h-px -translate-y-1/2"
          style={{ background: "rgba(233,231,225,0.06)" }}
        />
        {/* overdue zone — tinted, so "late" is a place on the board, not a badge */}
        <div
          className="absolute inset-y-0 left-0"
          style={{
            width: `${TODAY_PCT}%`,
            background:
              "linear-gradient(90deg, rgba(212,105,74,0.13) 0%, rgba(212,105,74,0.05) 100%)",
          }}
        />
        {/* today */}
        <div
          className="absolute inset-y-0 w-px"
          style={{ left: `${TODAY_PCT}%`, background: "var(--accent)", opacity: 0.55 }}
        />

        {track.marks.map((m) => (
          <Mark key={m.key} mark={m} onOpen={onOpen} />
        ))}
      </div>
    </div>
  );
}

function Mark({ mark, onOpen }: { mark: RailMark; onOpen?: (slug: string) => void }) {
  const clamped = Math.max(-PAST_DAYS, Math.min(FUTURE_DAYS, mark.days));
  const pct = axisPercent(clamped);
  const overdue = mark.days < 0;
  const todayMark = mark.days === 0;
  const color = overdue ? "var(--urgent)" : todayMark ? "var(--accent)" : mark.color;
  const size = mark.priority === "high" ? 11 : mark.priority === "medium" ? 9 : 7;

  const when =
    mark.days === 0
      ? "due today"
      : overdue
        ? `${-mark.days}d overdue`
        : `in ${mark.days}d`;
  const label = `${mark.label} — ${when}. ${mark.sub}${mark.blocked ? ". Hard-blocked." : ""}`;

  const interactive = Boolean(mark.slug && onOpen);

  return (
    <button
      type="button"
      disabled={!interactive}
      onClick={() => mark.slug && onOpen?.(mark.slug)}
      title={label}
      aria-label={label}
      className="absolute top-1/2 -translate-x-1/2 -translate-y-1/2 rounded-full transition-transform duration-150 enabled:hover:scale-150 enabled:cursor-pointer disabled:cursor-default"
      style={{
        left: `${pct}%`,
        width: size,
        height: size,
        background: mark.blocked ? "transparent" : color,
        border: `1.5px solid ${color}`,
        boxShadow: overdue || todayMark ? `0 0 8px ${color}` : "none",
      }}
    />
  );
}
