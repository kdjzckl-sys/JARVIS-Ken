// @ts-check
/**
 * Pure outbound-window logic — the single tested source of truth shared by the
 * UI (OutboundPanel), the API (lib/outbound.ts), and, by contract, the `dyno`
 * router agent.
 *
 * THE ONE RULE: outbound only ever touches leads in the FIRST TWO pipeline
 * stages (stage index 0 and 1). A lead at stage[2]+ is already in an active
 * sequence or human-owned, so re-routing it would double-touch. Everything here
 * enforces that rule in one place. No imports — runs under `node --test`.
 */

/** The channel agents dyno fans verified leads out to, in display order. */
export const OUTBOUND_CHANNELS = /** @type {const} */ (["cruise", "apex", "spark", "lambo"]);

/**
 * The stage keys that form the outbound window: the first two columns of a
 * pipeline, in order. Reads from the pipeline's own stage list so a column
 * rename keeps working.
 * @param {{ key: string }[]=} stages
 * @returns {string[]}
 */
export function outboundWindowStages(stages) {
  return (stages || []).slice(0, 2).map((s) => s.key);
}

/**
 * Filter a deal list to the outbound window — leads in stage[0] or stage[1].
 * This IS dyno's work-queue contract: a lead at stage[2]+ is never returned.
 * @template {{ stage: string }} T
 * @param {T[]=} deals
 * @param {string[]=} windowStageKeys
 * @returns {T[]}
 */
export function leadsInOutboundWindow(deals, windowStageKeys) {
  const inWindow = new Set(windowStageKeys || []);
  return (deals || []).filter((d) => d && inWindow.has(d.stage));
}
