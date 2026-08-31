/**
 * The pipeline METRICS — one definition, quoted by the board and by the handset.
 *
 * WHY THIS FILE EXISTS
 * --------------------
 * `/pipeline` computed these inline and `/dial/phone` showed none of them, so
 * the phone could not answer the simplest question you ask mid-block: "where
 * does the pipeline actually stand right now." Copying the arithmetic onto the
 * phone would have put a second definition of "open" in the codebase, and the
 * dial lane has already been bitten twice by exactly that — two clocks in one
 * timestamp, and two per-tab counters both calling themselves "today".
 *
 * THE TRAP THIS FILE HAS TO NOT FALL INTO
 * ---------------------------------------
 * These numbers count the WHOLE BOOK. The dial queue counts what can be dialed
 * RIGHT NOW, which is a strict, much smaller subset (needs a phone, not DNC,
 * not disqualified, not enterprise, not corporate, not a dead number, shared
 * switchboards collapsed). Both are true; they answer different questions.
 * board.md already showed how this goes wrong — it reports 754 sourced, which
 * counts leads with no phone at all, against a dial view that opens 451.
 *
 * So every consumer must LABEL them apart. `open` is the pipeline; `dialable`
 * is the work order. Printing them side by side unlabelled is how you get a
 * screen that looks like it is contradicting itself.
 */

/**
 * Per-stage TOTALS — the board's column counts, computed once so the handset
 * can quote the same figure the column header shows.
 *
 * The rule matches the board exactly: every deal in the stage, corporate-owned
 * offices excluded (the board hides them by default — Auctus does not sell to a
 * branch that does not choose its own software), disqualified leads INCLUDED
 * because the board still renders those cards, just sunk to the bottom.
 *
 * This is the pipeline number. It is NOT the dialable number — 302 Sourced
 * leads have no phone at all and are bosch's queue, not a call list. Both get
 * shown, side by side, on both surfaces; neither is allowed to stand alone and
 * be mistaken for the other.
 *
 * @param {Array<object>} deals
 * @param {{stages: Array<{key: string}>}} config
 * @param {{includeCorporate?: boolean}} [opts]
 * @returns {Record<string, number>} stage key -> total
 */
export function stageTotals(deals, config, opts = {}) {
  const out = {};
  for (const s of config.stages) out[s.key] = 0;
  for (const d of deals || []) {
    if (!opts.includeCorporate && d.segment === "corporate") continue;
    if (d.stage in out) out[d.stage] += 1;
  }
  return out;
}

/**
 * @param {{deals: Array<object>}} file
 * @param {{stages: Array<{key: string, terminal?: boolean}>}} config
 * @param {string} today  YYYY-MM-DD in ET — see lib/day.mjs. Passed in, never
 *                        read from the clock here, so this stays pure and the
 *                        overdue count can't drift onto a UTC day boundary.
 */
export function pipelineStats(file, config, today) {
  const terminal = new Set(config.stages.filter((s) => s.terminal).map((s) => s.key));
  const deals = file?.deals || [];

  // Corporate is excluded here too, so `open` reconciles with the column counts
  // the board actually renders. Without it the handset said 995 open against a
  // board showing 978 cards, and the 31 hidden corporate offices were the whole
  // difference — a number nobody could account for from either screen.
  const open = deals.filter(
    (d) => !terminal.has(d.stage) && !d.qual?.disqualified && d.segment !== "corporate",
  );
  const hot = open.filter((d) => d.qual?.band === "hot").length;
  const warm = open.filter((d) => d.qual?.band === "warm").length;
  // A past next_touch is the strongest "do this now" signal the pipeline has,
  // and it is the number most worth carrying to the handset: these are the
  // callbacks that are already late.
  const overdue = open.filter((d) => d.next_touch && d.next_touch < today).length;
  const dueToday = open.filter((d) => d.next_touch === today).length;
  const flagged = open.filter((d) => d.priority === "red" || d.priority === "green").length;
  const pipelineAcv = open.reduce((s, d) => s + (d.acv || 0), 0);

  return {
    open: open.length,
    hot,
    warm,
    overdue,
    dueToday,
    flagged,
    pipelineAcv,
    total: deals.length,
  };
}

/**
 * AGGREGATE money, formatted ONE way.
 *
 * The same $1,285,000 of open pipeline was reading as `$1.3M` on the handset
 * and `$1285k` in three separate places on the board — four formatters, one
 * number. That is the identical failure this lane keeps producing (two clocks
 * in one timestamp, two "today" counters, two comparators): not a wrong value,
 * just a second definition of how to say it, so the two screens look like they
 * are quoting different figures when they are quoting the same one.
 *
 * `$1285k` is also simply worse to read — past four digits of thousands the
 * unit stops carrying its weight, which is why the phone had already switched
 * to M and the board had not.
 *
 * Deliberately NOT used for a single deal's ACV: a card shows the exact figure
 * (`$25,000`) because a specific number is the point there. This is for sums.
 *
 * @param {number} n
 * @returns {string}
 */
export function fmtMoney(n) {
  if (!n || Number.isNaN(n)) return "$0";
  if (n >= 1_000_000) return `$${(n / 1_000_000).toFixed(1)}M`;
  if (n >= 1000) return `$${Math.round(n / 1000)}k`;
  return `$${Math.round(n)}`;
}
