/**
 * The lead ORDER — one comparator, used by the pipeline board and by both dial
 * surfaces.
 *
 * WHY THIS FILE EXISTS
 * --------------------
 * The board (`/pipeline`) and the call order (`/dial`, `/dial/phone`) each had
 * their own hand-written sort, and they disagreed about which lead comes next.
 * That is worse than it sounds, because the board is where Kenneth THINKS about
 * the pipeline and the dial console is where he ACTS on it — so the ranking he
 * curated on one screen was not the ranking he worked on the other.
 *
 * The specific defect this closes: `buildQueue` never read `deal.priority`.
 * The auto-priority engine's own contract, written in config/pipelines.ts, is
 * "his R/Y/G priority still wins the sort outright; the work-rank only orders
 * WITHIN a priority tier." That held on the board. On the dial queue — the
 * surface that literally decides which number gets called next — a lead flagged
 * RED sorted exactly like an unflagged one. The override existed and did
 * nothing where it mattered most.
 *
 * Same lesson as lib/dialFacts.ts: the fix is not to copy the missing clause
 * into the other comparator. That is the same bug with a longer half-life, and
 * the next ranking signal lands on one screen again. There is ONE comparator.
 * Add a tier here and every surface re-ranks, or none does.
 *
 * WHY THE SURFACES CAN STILL DIFFER, LEGITIMATELY
 * ----------------------------------------------
 * Two inputs are surface-specific, and both are passed IN rather than computed
 * here, so the difference is explicit instead of accidental:
 *
 *   - `attempts`  the dial lane knows how many times a lead has been called;
 *                 the board does not fetch the log. The board passes 0 for
 *                 everything, which makes that tier a no-op there — board order
 *                 is byte-identical to what it was before this file existed.
 *   - `hasPhone`  the board holds leads with no number and sinks them; by the
 *                 time a lead reaches the dial queue it necessarily has one, so
 *                 that tier is a no-op on the dial side.
 *
 * Everything else is shared, which means that today — with attempts at zero on
 * all but one lead — the two screens genuinely produce the same order.
 */

import { focusRank } from "./market.mjs";

/** Manual R/Y/G rank. Mirrors `priorityRank` in config/pipelines.ts. */
export const PRIORITY_RANK = { green: 0, yellow: 1, red: 3 };
/** null/unset sits in the middle tier, ordered by band/score within it. */
export const PRIORITY_UNSET = 2;

export function priorityRankOf(p) {
  return PRIORITY_RANK[p] ?? PRIORITY_UNSET;
}

/**
 * Stages where the qualification score leads the sort. Early funnel is where
 * "how good is this lead" is the whole question; past `contacted` the deal has
 * its own momentum and the work-rank speaks for it.
 */
export const QUAL_LED_STAGES = new Set(["sourced", "contacted"]);

/**
 * Compare two leads for work order. Lower sorts first.
 *
 * Tiers, in order, each one a real question:
 *   1. disqualified        -> dead, never above a live lead
 *   1a. focus market       -> Kenneth 2026-11-16: "make the CA leads are at the
 *                             top of the speed dial and in the pipeline".
 *                             FOCUS_STATES in lib/market.mjs. Sits above his
 *                             R/Y/G on purpose (he named the market, so it is
 *                             his call, not a computed one); R/Y/G and every
 *                             tier below still order WITHIN the CA block.
 *   1b. open today        -> Kenneth 2026-11-14: "all the leads in the pipeline
 *                             where the business is open today put them at the
 *                             top of the list". open-now > opens-later >
 *                             likely-open (unverified) > unknown > closed today,
 *                             from lib/openToday.mjs. Optional: a caller that
 *                             passes no `openRankOf` (or a stale-day file, which
 *                             the server reader empties) gets every lead as
 *                             "unknown", a no-op, and the old order exactly.
 *                             R/Y/G and everything below still order WITHIN it.
 *   2. manual priority     -> Kenneth's R/Y/G. Beats every computed signal,
 *                             because it is the one input the machine did not
 *                             produce. This is the tier the dial queue was
 *                             missing entirely.
 *   3. has a phone         -> can't dial it, can't work it (board-only in
 *                             practice; every dial row has a number)
 *   4. fewest attempts     -> a lead dialed 3 times without contact is worth
 *                             less than an equally-ranked one never tried.
 *                             Deliberately BELOW priority: a lead he flagged
 *                             RED and called once must not sink beneath 600
 *                             untouched cold leads.
 *   5. qualification score -> at sourced/contacted only
 *   6. work-rank           -> the live autoPriorityScore engine
 *   7. next_touch, title   -> stable, so the order does not shuffle on reload
 *
 * @param {object} a  lead-like: {qual, priority, stage, next_touch, title}
 * @param {object} b  same shape
 * @param {object} ctx
 * @param {(d: any) => boolean} ctx.hasPhone
 * @param {(d: any) => number}  ctx.attemptsOf
 * @param {(d: any) => number}  ctx.rankOf     work-rank (autoPriorityScore)
 * @param {(d: any) => number}  [ctx.openRankOf] open-today rank, lower first
 */
export function compareLeads(a, b, ctx) {
  const { hasPhone, attemptsOf, rankOf, openRankOf, focusOf } = ctx;

  const da = a.qual?.disqualified ? 1 : 0;
  const db = b.qual?.disqualified ? 1 : 0;
  if (da !== db) return da - db;

  // 1a. Focus market. Computed HERE from the lead itself (lib/market.mjs), not
  // passed in, so no surface can forget it.
  const fm = (focusOf ? focusOf(a) : focusRank(a)) - (focusOf ? focusOf(b) : focusRank(b));
  if (fm !== 0) return fm;

  if (openRankOf) {
    const od = openRankOf(a) - openRankOf(b);
    if (od !== 0) return od;
  }

  const pr = priorityRankOf(a.priority) - priorityRankOf(b.priority);
  if (pr !== 0) return pr;

  const ph = (hasPhone(a) ? 0 : 1) - (hasPhone(b) ? 0 : 1);
  if (ph !== 0) return ph;

  const at = attemptsOf(a) - attemptsOf(b);
  if (at !== 0) return at;

  // Qual leads only where both leads are early-funnel. Comparing a sourced
  // lead's score against a proposal's would be comparing two different things.
  if (QUAL_LED_STAGES.has(a.stage) && QUAL_LED_STAGES.has(b.stage)) {
    const qd = (b.qual?.score || 0) - (a.qual?.score || 0);
    if (qd !== 0) return qd;
  }

  const rb = rankOf(b) - rankOf(a);
  if (rb !== 0) return rb;

  const ta = a.next_touch || "9999-99-99";
  const tb = b.next_touch || "9999-99-99";
  const td = ta.localeCompare(tb);
  if (td !== 0) return td;

  return (a.title || "").localeCompare(b.title || "");
}

/** Cache a per-lead input for the length of one sort. Keyed by object identity. */
function once(fn) {
  const seen = new Map();
  return (lead) => {
    if (seen.has(lead)) return seen.get(lead);
    const v = fn(lead);
    seen.set(lead, v);
    return v;
  };
}

/**
 * Sort a copy. Never mutates the caller's array.
 *
 * The comparator runs ~n·log n times and calls each input twice per run, and
 * `rankOf` is the expensive one (21 regexes over a lead's notes). Unwrapped, a
 * 1,271-lead column made 13,800 rank calls per sort; computing each input once
 * per lead makes it ~1,500 for the identical order (measured 2026-11-12:
 * 132 ms -> 25 ms on the full book, order unchanged). Same comparator, same
 * inputs, so the board and the dial queue still agree by construction.
 */
export function sortLeads(leads, ctx) {
  const memo = {
    hasPhone: once(ctx.hasPhone),
    attemptsOf: once(ctx.attemptsOf),
    rankOf: once(ctx.rankOf),
    openRankOf: ctx.openRankOf ? once(ctx.openRankOf) : undefined,
    focusOf: once(ctx.focusOf || focusRank),
  };
  return [...leads].sort((a, b) => compareLeads(a, b, memo));
}
