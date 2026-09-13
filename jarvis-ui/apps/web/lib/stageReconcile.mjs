/**
 * The stage-reconcile RULE — which logged stage is allowed to overwrite the
 * stage sitting in `deals.json`.
 *
 * WHY THIS FILE EXISTS
 * --------------------
 * `reconcileStagesFromLog` replays Lambo's append-only `log.csv` onto the store
 * so a rebuild can't erase funnel history. It was written "forward-only": apply
 * the logged stage when its index is greater than the current one. That is the
 * right instinct for the LADDER (sourced -> contacted -> ... -> won) and exactly
 * wrong for the two TERMINAL stages, because `lost` happens to sit at the end of
 * the same array:
 *
 *   sourced(0) contacted(1) replied(2) meeting(3) proposal(4) won(5) lost(6)
 *
 * Two defects follow from ordering an outcome inside a progress rank:
 *
 *   1. `lost` became an ABSORBING state. A logged `lost -> won` correction has
 *      index 5, which is not > 6, so it was silently skipped. No log row could
 *      ever reopen a deal the board had closed-lost.
 *   2. `won -> lost` read as forward PROGRESS, so a stale `lost` row was
 *      re-asserted on every reconcile — and the reconcile runs on every GET of
 *      /api/lambo/deals, i.e. every time the board is opened.
 *
 * Measured cost: Stanton Company REALTORS (Auctus's only closed-won deal,
 * $3,000, closed 2026-08-24) was flipped back to `lost` FOUR times. Each manual
 * correction was logged and none could stick, so the store read 0 won while the
 * Chairman's daily brief — which reads the log — reported 1 won. Every
 * close-rate, cohort feedback number, and Keel cost-to-serve denominator ran off
 * a book that said the one real client was lost.
 *
 * THE RULE
 * --------
 * Separate the outcome from the ladder:
 *   - A logged TERMINAL stage (won/lost) is an OUTCOME. The latest one wins on
 *     recency, in either direction. The log is the source of truth for how a
 *     deal closed, and closed deals reopen.
 *   - A logged MID-FUNNEL stage stays forward-only recovery, and never drags a
 *     closed deal back onto the ladder.
 *
 * Corrections count. A row typed `correction` carries the same
 * `from,to` grammar as `stage-change` and exists precisely to undo a bad move —
 * reading only `stage-change` meant every correction was written to the log and
 * applied to nothing.
 */

/** Stages that record an OUTCOME rather than a rung on the ladder. */
export const TERMINAL_STAGES = new Set(["won", "lost"]);

/** Log events that carry a `from,to` stage move worth replaying. */
export const STAGE_LOG_EVENTS = new Set(["stage-change", "correction"]);

/** True when a log row's event column represents a stage move. */
export function isStageRow(event) {
  return STAGE_LOG_EVENTS.has(String(event ?? "").trim().toLowerCase());
}

/**
 * Decide whether `loggedStage` should overwrite `currentStage`.
 *
 * @param {string} currentStage  the stage in `deals.json`
 * @param {string} loggedStage   the latest stage logged for that company
 * @param {(stage: string) => number} indexOf  stage -> ladder index, <0 if unknown
 * @returns {boolean}
 */
export function shouldApplyLoggedStage(currentStage, loggedStage, indexOf) {
  const cur = String(currentStage ?? "").trim().toLowerCase();
  const log = String(loggedStage ?? "").trim().toLowerCase();
  if (!log || log === cur) return false;
  if (indexOf(log) < 0) return false;

  // An outcome is not a rung. The latest logged close wins in either direction,
  // which is what lets a correction reopen a deal closed by mistake.
  if (TERMINAL_STAGES.has(log)) return true;

  // Never drag a closed deal back onto the ladder from an older mid-funnel row.
  if (TERMINAL_STAGES.has(cur)) return false;

  // Ladder moves stay forward-only recovery.
  return indexOf(log) > indexOf(cur);
}
