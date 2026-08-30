/**
 * The phone dialer's on-screen counts — pure, so they can be tested.
 *
 * WHY THIS IS NOT INLINE ARITHMETIC ANY MORE
 * ------------------------------------------
 * The header line was `queue.length - Object.keys(done).length`, which mixes two
 * different scopes and goes wrong in four separate ways:
 *
 *  1. STAGE SWITCH. `done` accumulates across the whole session; `queue` holds
 *     only the active stage. Log three in the 699-row work order, tap
 *     "Meeting 1", and the header reads "-2 left".
 *
 *  2. DOUBLE SUBTRACTION. Logging a call moves the revision token, so the queue
 *     refetches. Dispositions that move a lead OUT of the view (meeting booked,
 *     not interested, do-not-call, bad number) mean the reloaded queue is
 *     already one shorter — and `done` then subtracts the same lead again.
 *     No-answer and voicemail keep the lead in `contacted`, so they stayed
 *     correct: the count drifted only for some outcomes, which is exactly why
 *     it reads as "off" rather than as obviously broken.
 *
 *  3. SEARCH. The list renders the filtered rows while the header kept quoting
 *     the unfiltered queue — "699 left" above three visible rows.
 *
 *  4. COLD FLASH. The stage chips come from a poll that has not ticked on first
 *     paint, so "Work order" rendered 0 for a moment before jumping to 699.
 *
 * The fix is one idea: every number describes THE VIEW THE USER IS LOOKING AT.
 */

/**
 * @param {object} a
 * @param {Array<{id: string}>} a.queue     rows the active stage view holds
 * @param {Array<{id: string}>} a.filtered  rows after the search box
 * @param {Record<string, string>} a.done   id -> disposition label, this device
 * @param {string} a.query                  current search text
 * @param {Array<{cold: boolean, count: number}>} a.stageRows  polled chip counts
 * @param {number} a.totalEligible          cold total seeded by the queue fetch
 */
export function viewCounts({
  queue = [],
  filtered = [],
  done = {},
  query = "",
  stageRows = [],
  totalEligible = 0,
}) {
  // Only rows PRESENT in the view count as logged here. A lead that left the
  // view when its disposition moved it is already gone from `queue`, so
  // counting it again is the double subtraction in (2).
  const loggedInView = queue.reduce((n, t) => (done[t.id] ? n + 1 : n), 0);
  const viewTotal = queue.length;
  const remaining = Math.max(0, viewTotal - loggedInView);

  const searching = query.trim().length > 0;
  const shown = filtered.length;

  // Before the first poll returns there are no chips to sum, but the queue
  // fetch already told us the cold total — use it rather than render a 0.
  const polledCold = stageRows.filter((s) => s.cold).reduce((n, s) => n + s.count, 0);
  const coldTotal = stageRows.length > 0 ? polledCold : totalEligible;

  return { remaining, loggedInView, viewTotal, searching, shown, coldTotal };
}
