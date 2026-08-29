// @ts-check
/**
 * The cockpit's day clock.
 *
 * WHY THIS EXISTS
 * ---------------
 * "Today" was `new Date().toISOString().slice(0, 10)` in eleven places, which is
 * the UTC day, not Kenneth's. Those disagree for the last four or five hours of
 * every single day (20:00 ET onward on EDT, 19:00 on EST) — a window narrow
 * enough that nothing looks broken in the morning, and squarely on top of the
 * evening block when the overnight loops and the dial console are actually
 * running.
 *
 * What that cost, measured rather than guessed:
 *
 *   - The dial console logged its first real call as `2026-08-29 … t=21:00` —
 *     a Saturday date carrying a Friday-evening ET hour, from one write. The
 *     day-of-week learner was quietly filing Friday dials into Saturday.
 *   - `getUsage()` filtered `runtime/agent-usage.log` with `startsWith(today)`,
 *     but that log stamps LOCAL time. Every evening from 20:00 ET the filter
 *     asked for a date no line carried, so the AI-OPS panel reported
 *     `totalCost: 0, totalRuns: 0` — measured at $151.54 across 75 runs while
 *     the panel showed nothing. The one number that decides whether to throttle
 *     the fleet read zero exactly when the fleet was spending.
 *
 * WHY ET AND NOT THE BOX'S LOCAL TIME
 * -----------------------------------
 * `getFullYear()/getMonth()/getDate()` would also read 2026-08-28 here, because
 * this box happens to be set to Eastern. That is correct by accident, and it
 * stops being correct the moment the code runs anywhere else — a client
 * component in a browser, a scheduled task under a different profile, a VM. ET
 * is named explicitly for the same reason the dial console's calling window
 * names it: the pipeline is NJ/NY by the standing footprint gate, Kenneth is in
 * NJ/NY, so ET *is* the day being talked about. It is an assertion, not an
 * inheritance — and it is the one line to change if that ever stops holding.
 *
 * WHAT DOES NOT BELONG HERE
 * -------------------------
 * True instants stay UTC and must not be routed through this: a vCard `REV`,
 * an ISO timestamp on the session bus, anything another system parses as a
 * moment. This module is only for the calendar DAY a human would name.
 */

/** The IANA zone every "day" in this app is reckoned in. See the note above. */
export const DAY_ZONE = "America/New_York";

const DAY_FMT = new Intl.DateTimeFormat("en-CA", {
  timeZone: DAY_ZONE,
  year: "numeric",
  month: "2-digit",
  day: "2-digit",
});

/**
 * `YYYY-MM-DD` for the given instant on the ET wall clock (default: now).
 *
 * en-CA is not decoration — its short date format IS ISO-8601, so the parts come
 * back already zero-padded and in the right order. The parts are still read by
 * `type` rather than string-split, because a locale is free to add a literal.
 */
export function etDay(at = new Date()) {
  const p = DAY_FMT.formatToParts(at);
  const g = (t) => p.find((x) => x.type === t)?.value ?? "";
  return `${g("year")}-${g("month")}-${g("day")}`;
}

/** `YYYY-MM-DD` for today, ET. */
export function etToday() {
  return etDay();
}

/**
 * `YYYY-MM-DD` for `days` before today, ET — for "gone quiet since" cutoffs.
 *
 * Deliberately subtracts on the DAY STRING rather than on the instant. Going
 * back 7 × 86_400_000 ms crosses a DST boundary twice a year and lands an hour
 * off, which flips the date whenever the source instant is near midnight. Whole
 * days are calendar arithmetic, so do calendar arithmetic.
 */
export function etDaysAgo(days) {
  return shiftDay(etToday(), -days);
}

/**
 * `YYYY-MM-DD`, `days` from an existing `YYYY-MM-DD`.
 *
 * Anchored at UTC noon so that adding whole days can never be pulled across a
 * date boundary by a DST shift — the operation is on the calendar, and the
 * anchor keeps it there. Returns the input unchanged if it is not a date.
 */
export function shiftDay(iso, days) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(iso)) return iso;
  const d = new Date(`${iso}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() + days);
  return d.toISOString().slice(0, 10);
}
