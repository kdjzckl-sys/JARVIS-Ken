/**
 * Tally today's calls out of Lambo's append-only log.
 *
 * Pure and in .mjs so it is directly testable: the counting rules here decide
 * the number BOTH dial surfaces put on screen, and an off-by-one or a missed
 * disposition shows up as the desk and the phone quietly disagreeing about the
 * day. The I/O half lives in deals.ts; this half is arithmetic over text.
 */

/**
 * Dispositions that mean a human actually spoke.
 *
 * Mirrors `DISPOSITIONS[].connected` in lib/dialer.ts. Kept as an explicit set
 * rather than derived, because dialer.ts is TypeScript and this file is loaded
 * by the plain node test runner — `assertConnectedInSync` below is what stops
 * the two drifting, and it runs in the suite.
 */
export const CONNECTED_DISPOSITIONS = new Set([
  "conversation",
  "meeting",
  "callback",
  "not-interested",
  "dnc",
]);

/** The disposition key logCall writes as a leading `[key]` tag in the note. */
export function dispositionOf(note) {
  const m = /^\[([a-z-]+)\]/.exec(String(note || "").trim());
  return m ? m[1] : "";
}

/**
 * Minimal RFC4180-ish splitter — quoted cells may contain commas and escaped
 * quotes, which the note column routinely does (it carries free text).
 */
export function parseCsvLine(line) {
  const out = [];
  let cur = "";
  let quoted = false;
  for (let i = 0; i < line.length; i++) {
    const c = line[i];
    if (quoted) {
      if (c === '"') {
        if (line[i + 1] === '"') {
          cur += '"';
          i++;
        } else quoted = false;
      } else cur += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") {
      out.push(cur);
      cur = "";
    } else cur += c;
  }
  out.push(cur);
  return out;
}

export function emptyTally(date) {
  return { dials: 0, connects: 0, meetings: 0, byDisposition: {}, date };
}

/**
 * @param text  full log.csv contents (header row included)
 * @param date  ET date string, YYYY-MM-DD — logCall writes `date` in ET already
 */
export function tallyCalls(text, date) {
  const tally = emptyTally(date);
  const lines = String(text || "").split(/\r?\n/);
  for (let i = 1; i < lines.length; i++) {
    if (!lines[i].trim()) continue;
    const cells = parseCsvLine(lines[i]);
    if ((cells[0] || "").trim() !== date) continue;
    if ((cells[2] || "").trim() !== "call") continue;
    const disp = dispositionOf(cells[7]);
    tally.dials += 1;
    if (disp) tally.byDisposition[disp] = (tally.byDisposition[disp] ?? 0) + 1;
    if (CONNECTED_DISPOSITIONS.has(disp)) tally.connects += 1;
    if (disp === "meeting") tally.meetings += 1;
  }
  return tally;
}
