"use client";

import type { ContactView } from "@/lib/network";
import type { AlumniRow } from "@/lib/network-parse.mjs";
import { Chip, Panel } from "./Primitives";
import { laneMeta, nameKey } from "./lane";

/**
 * BOTH DESKS LIVE — the people who sit in extro and pirate at once.
 *
 * CRM-SPEC hard constraint 6: the split between the two CRMs is by ASK, not by
 * person. extro owns the 1:1 career relationship; pirate owns the institutional
 * Hall Street Fund invitation. Firing one inside the other's radius turns a
 * relationship into a pipeline, and the person can tell.
 *
 * The two asks are NOT commensurable, and this panel refuses to pretend they
 * are. extro's side is a date. pirate's side is a condition — "after Glory/Reddy
 * reply", "fall first touch" — because that is literally what `pipeline.md`
 * records. So they are set side by side in their own units rather than
 * subtracted into a fake "days apart" number, which would require inventing a
 * date for the pirate ask.
 *
 * What IS computable is when the extro touch lands, and whether pirate's ask is
 * already drafted and waiting to go. Both true at once is the live collision,
 * and that is the only thing flagged.
 */

/** Inside this window an extro touch is close enough to collide with a fund ask. */
const COLLISION_WINDOW_DAYS = 21;

function daysUntil(today: string, target: string): number | null {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(today) || !/^\d{4}-\d{2}-\d{2}$/.test(target)) return null;
  const a = Date.UTC(+today.slice(0, 4), +today.slice(5, 7) - 1, +today.slice(8, 10));
  const b = Date.UTC(+target.slice(0, 4), +target.slice(5, 7) - 1, +target.slice(8, 10));
  return Math.round((b - a) / 86_400_000);
}

interface OverlapRow {
  contact: ContactView;
  alumni: AlumniRow;
  days: number | null;
  /** pirate has a draft written and waiting on a manual send. */
  fundAskArmed: boolean;
  live: boolean;
}

export function OverlapPanel({
  contacts,
  alumni,
  today,
  onOpen,
}: {
  contacts: ContactView[];
  alumni: AlumniRow[];
  today: string;
  onOpen: (slug: string) => void;
}) {
  const byName = new Map(alumni.map((a) => [nameKey(a.name), a]));

  const rows: OverlapRow[] = [];
  for (const c of contacts) {
    if (!c.pirateOverlap) continue;
    const row = byName.get(nameKey(c.name));
    // No matching pipeline row means the overlap flag is stale, not that a
    // second ask exists. Nothing is asserted about a person we can't join.
    if (!row) continue;
    const days = c.due.target ? daysUntil(today, c.due.target) : null;
    const fundAskArmed = row.status === "drafted" || row.status === "sent";
    rows.push({
      contact: c,
      alumni: row,
      days,
      fundAskArmed,
      live: days !== null && days <= COLLISION_WINDOW_DAYS && fundAskArmed,
    });
  }

  if (rows.length === 0) return null;

  // Soonest extro touch first; undated last. The live collisions float to the
  // top by construction, since they are the ones inside the window.
  rows.sort((a, b) => (a.days ?? 9999) - (b.days ?? 9999));
  const liveCount = rows.filter((r) => r.live).length;

  return (
    <Panel
      title="Both desks live"
      count={String(rows.length)}
      rule="one person, two asks — extro owns the 1:1, pirate owns the fund invitation"
      right={
        liveCount > 0 ? (
          <Chip tone="urgent">
            {liveCount} inside {COLLISION_WINDOW_DAYS}d of each other
          </Chip>
        ) : null
      }
    >
      <div className="space-y-1.5">
        {rows.map((r) => (
          <Row key={r.contact.slug} row={r} onOpen={onOpen} />
        ))}
      </div>

      <p className="mt-3 max-w-[80ch] text-[10.5px] leading-snug text-[var(--text-faint)]">
        The fund side is a condition, not a date — that is what{" "}
        <span className="font-mono">pipeline.md</span> records, so it is shown as written rather
        than converted into a day. A row is flagged when the 1:1 touch is close AND the fund draft
        is already written: that is the pair that goes out together by accident.
      </p>
    </Panel>
  );
}

function Row({ row, onOpen }: { row: OverlapRow; onOpen: (slug: string) => void }) {
  const { contact: c, alumni: a, days, live } = row;
  const meta = laneMeta(c.lane);

  const when =
    days === null
      ? "no date set"
      : days === 0
        ? "today"
        : days < 0
          ? `${-days}d overdue`
          : `in ${days}d`;

  return (
    <button
      type="button"
      onClick={() => onOpen(c.slug)}
      className="w-full rounded p-2.5 text-left transition-colors hover:bg-[rgba(232,179,74,0.05)]"
      style={{
        background: "var(--bg-raised)",
        border: `1px solid ${live ? "var(--urgent)" : "transparent"}`,
        borderLeft: `2px solid ${live ? "var(--urgent)" : "var(--accent-edge)"}`,
      }}
    >
      <div className="flex flex-wrap items-baseline justify-between gap-2">
        <span className="text-[12.5px] font-medium text-[var(--text)]">{c.name}</span>
        {live && <Chip tone="urgent">both asks armed</Chip>}
      </div>

      <div className="mt-1.5 grid gap-1.5 sm:grid-cols-2">
        <Ask
          owner="extro"
          ownerColor="var(--accent)"
          what={`1:1 · ${meta.label}`}
          detail={c.due.target ? `${c.due.target} — ${when}` : "no touch date set"}
          alarm={days !== null && days <= COLLISION_WINDOW_DAYS}
        />
        <Ask
          owner="pirate"
          ownerColor="var(--accent-2)"
          what={`fund ask · ${a.status}`}
          detail={a.nextTouch || "no next step recorded"}
          alarm={row.fundAskArmed}
        />
      </div>
    </button>
  );
}

function Ask({
  owner,
  ownerColor,
  what,
  detail,
  alarm,
}: {
  owner: string;
  ownerColor: string;
  what: string;
  detail: string;
  alarm: boolean;
}) {
  return (
    <div className="min-w-0 rounded px-2 py-1.5" style={{ background: "rgba(0,0,0,0.22)" }}>
      <div className="flex items-baseline gap-2">
        <span
          className="text-[9.5px] font-medium uppercase tracking-wide2"
          style={{ color: ownerColor }}
        >
          {owner}
        </span>
        <span className="truncate text-[10px] text-[var(--text-faint)]">{what}</span>
      </div>
      <div
        className="mt-0.5 truncate text-[11px]"
        style={{ color: alarm ? "var(--text)" : "var(--text-dim)" }}
        title={detail}
      >
        {detail}
      </div>
    </div>
  );
}
