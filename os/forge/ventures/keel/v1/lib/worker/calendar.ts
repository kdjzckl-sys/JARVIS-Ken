import type { CalendarEvent } from "../connectors/types";
import { zonedParts, zonedToUtc } from "../time";

// Calendar moves are computed by code, not by a model: a model never chooses a time. Keel only
// sees the user's own calendar, so a proposed slot is "free for you", and the drafted note asks
// the attendees rather than claiming they are free.
//
// Only real commitments count (ultron P2-3). Anyone can drop an invite on the calendar, so an
// unanswered (needsAction) or declined invite is ignored entirely: it can't trigger a move, and
// it doesn't block a slot. A blocker must be organized by the user or accepted; a tentative event
// can't trigger a move either, but the slot finder still keeps clear of it.

const STEP_MS = 30 * 60_000;
const DAY_START_HOUR = 9;
const DAY_END_HOUR = 17;

export interface Conflict {
  organized: CalendarEvent;
  other: CalendarEvent;
  proposed: { start: Date; end: Date };
  dayEvents: CalendarEvent[];
}

function overlaps(a: { start: Date; end: Date }, b: { start: Date; end: Date }): boolean {
  return a.start.getTime() < b.end.getTime() && b.start.getTime() < a.end.getTime();
}

function sameLocalDay(a: Date, b: Date, tz: string): boolean {
  const pa = zonedParts(a, tz);
  const pb = zonedParts(b, tz);
  return pa.year === pb.year && pa.month === pb.month && pa.day === pb.day;
}

/** First free slot of the same length, later the same day, between 09:00 and 17:00 local. */
export function proposeSlot(moving: CalendarEvent, blocker: CalendarEvent, dayEvents: CalendarEvent[], tz: string) {
  const duration = moving.end.getTime() - moving.start.getTime();
  const p = zonedParts(moving.start, tz);
  const dayEnd = zonedToUtc(p.year, p.month, p.day, DAY_END_HOUR, 0, tz).getTime();
  const dayStart = zonedToUtc(p.year, p.month, p.day, DAY_START_HOUR, 0, tz).getTime();
  const from = Math.max(blocker.end.getTime(), moving.start.getTime(), dayStart);
  let t = Math.ceil(from / STEP_MS) * STEP_MS;
  for (; t + duration <= dayEnd; t += STEP_MS) {
    const slot = { start: new Date(t), end: new Date(t + duration) };
    if (!dayEvents.some((e) => e.externalId !== moving.externalId && overlaps(slot, e))) return slot;
  }
  return null;
}

/** Organized by the user, or accepted. The only events that can force a move. */
export function isCommitment(e: CalendarEvent): boolean {
  return e.selfResponse !== "declined" && (e.organizerSelf || e.selfResponse === "accepted");
}

/** Events the slot finder keeps clear of: commitments plus tentative holds. */
function holdsTime(e: CalendarEvent): boolean {
  return isCommitment(e) || e.selfResponse === "tentative";
}

export function findConflicts(events: CalendarEvent[], tz: string): Conflict[] {
  const sorted = events.filter(holdsTime).sort((a, b) => a.start.getTime() - b.start.getTime());
  const out: Conflict[] = [];
  const seen = new Set<string>();
  for (const moving of sorted) {
    if (!moving.organizerSelf || !isCommitment(moving) || seen.has(moving.externalId)) continue;
    const other = sorted.find((e) => e.externalId !== moving.externalId && isCommitment(e) && overlaps(moving, e));
    if (!other) continue;
    const dayEvents = sorted.filter((e) => sameLocalDay(e.start, moving.start, tz));
    const proposed = proposeSlot(moving, other, dayEvents, tz);
    if (!proposed) continue;
    seen.add(moving.externalId);
    out.push({ organized: moving, other, proposed, dayEvents });
  }
  return out;
}
