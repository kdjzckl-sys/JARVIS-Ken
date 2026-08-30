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
 * @param {{deals: Array<object>}} file
 * @param {{stages: Array<{key: string, terminal?: boolean}>}} config
 * @param {string} today  YYYY-MM-DD in ET — see lib/day.mjs. Passed in, never
 *                        read from the clock here, so this stays pure and the
 *                        overdue count can't drift onto a UTC day boundary.
 */
export function pipelineStats(file, config, today) {
  const terminal = new Set(config.stages.filter((s) => s.terminal).map((s) => s.key));
  const deals = file?.deals || [];

  const open = deals.filter((d) => !terminal.has(d.stage) && !d.qual?.disqualified);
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
