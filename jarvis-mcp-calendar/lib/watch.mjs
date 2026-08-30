/**
 * watch.mjs — change tracking across every calendar account.
 *
 * WHAT THIS IS FOR. A merged read answers "what is on my calendar?". It cannot
 * answer "what CHANGED?" — because nothing was ever kept to compare against.
 * This module keeps one snapshot per account and diffs the next read against it,
 * appending an immutable ledger of adds / removals / moves / edits.
 *
 * WHAT "LIVE" CAN AND CANNOT MEAN HERE — read this before promising real-time.
 *
 *   - An .ics feed has NO push mechanism. It is a file you re-download; there is
 *     no webhook, no subscription, no delta. Freshness is therefore bounded by
 *     how often the PUBLISHER regenerates the file, which is not ours to shorten.
 *     Google's public .ics even answers `cache-control: no-cache` with no ETag
 *     and no Last-Modified, so we cannot do a conditional GET either — every
 *     poll is a full download and a full diff.
 *   - Google Calendar and Microsoft Graph DO support push (events.watch /
 *     Graph subscriptions) and incremental sync (syncToken / delta). Both need
 *     the OAuth lane authorized, and push additionally needs a public HTTPS
 *     endpoint plus a renewal job, because those subscriptions expire.
 *
 * So this is a POLLER, deliberately. It is exact about what changed and honest
 * about when it noticed. `detected` is our observation time; it is never
 * presented as the time the change actually happened.
 *
 * WHERE STATE LIVES, AND WHY NOT IN THE REPO. Snapshots contain event titles,
 * locations and organizers across Kenneth's personal, school and business
 * calendars — Class A data by CLAUDE.md §8. The JARVIS repo auto-commits its
 * whole working tree on every turn (`.claude/hooks/auto-commit.ps1`, `git add -A`)
 * and `runtime/` is only partially gitignored, so a snapshot written there would
 * be committed into git history within one turn. State therefore lives beside the
 * OAuth tokens, OUTSIDE the repo, under %LOCALAPPDATA%. Same rule, same reason.
 *
 * THE SAFETY PROPERTY THAT MATTERS. An account that FAILED to read this pass is
 * skipped entirely — it produces no diff at all. Diffing a failed read against a
 * good snapshot would report every event on that calendar as deleted, which is
 * the change-tracking form of the bug this server already refuses elsewhere:
 * an unreadable calendar is not an empty calendar.
 */

import fs from "node:fs";
import path from "node:path";
import { expandEnvPath } from "./accounts.mjs";

const DEFAULT_DIR = "%LOCALAPPDATA%\jarvis\calendar-mcp\_watch";

export function watchDir() {
  return path.resolve(expandEnvPath(process.env.CALENDAR_WATCH_DIR || DEFAULT_DIR));
}

export function snapshotPath(accountId) {
  return path.join(watchDir(), `${accountId}.snapshot.json`);
}

export function ledgerPath() {
  return path.join(watchDir(), "changes.jsonl");
}

/** temp + rename. Never a torn snapshot, never a BOM. */
function writeJsonAtomic(file, data) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  const tmp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(tmp, JSON.stringify(data, null, 2) + "\n", { encoding: "utf8" });
  fs.renameSync(tmp, file);
}

function readJson(file, fallback = null) {
  try {
    return JSON.parse(fs.readFileSync(file, "utf8").replace(/^\uFEFF/, ""));
  } catch {
    return fallback;
  }
}

/**
 * The comparable core of an event. Deliberately NOT the whole object: provider
 * payloads carry volatile fields (etags, sequence numbers, generated html links)
 * that would make every poll look like a change.
 */
export function fingerprint(e) {
  return {
    id: e.id,
    title: e.title ?? null,
    start: e.start ?? null,
    end: e.end ?? null,
    all_day: !!e.all_day,
    location: e.location ?? null,
    status: e.status ?? null,
  };
}

/** The stable half of an ICS occurrence id (`UID#2026-09-01T13:00:00.000Z`). */
function uidOf(id) {
  const s = String(id ?? "");
  const cut = s.indexOf("#");
  return cut === -1 ? s : s.slice(0, cut);
}

const WATCHED_FIELDS = ["title", "start", "end", "all_day", "location", "status"];

/**
 * Diff two fingerprint lists. Returns {added, removed, changed}.
 *
 * The ICS wrinkle: `lib/ics.mjs` mints an occurrence id as `UID#<start>`, so
 * rescheduling an event changes its id and naively reads as a delete plus an
 * unrelated create. A removal and an addition that share a UID and a title are
 * therefore coalesced into one `changed` row with a `start` delta — which is
 * what actually happened, and what Kenneth needs to see.
 */
export function diffEvents(prevList, nextList) {
  const prev = new Map((prevList ?? []).map((e) => [e.id, e]));
  const next = new Map((nextList ?? []).map((e) => [e.id, e]));

  const added = [];
  const removed = [];
  const changed = [];

  for (const [id, e] of next) {
    const before = prev.get(id);
    if (!before) {
      added.push(e);
      continue;
    }
    const fields = WATCHED_FIELDS.filter((f) => (before[f] ?? null) !== (e[f] ?? null));
    if (fields.length) changed.push({ before, after: e, fields });
  }
  for (const [id, e] of prev) if (!next.has(id)) removed.push(e);

  // Coalesce the ICS reschedule pair.
  for (let i = removed.length - 1; i >= 0; i--) {
    const gone = removed[i];
    const j = added.findIndex((a) => uidOf(a.id) === uidOf(gone.id) && (a.title ?? null) === (gone.title ?? null));
    if (j === -1) continue;
    const back = added[j];
    const fields = WATCHED_FIELDS.filter((f) => (gone[f] ?? null) !== (back[f] ?? null));
    changed.push({ before: gone, after: back, fields: fields.length ? fields : ["start"] });
    removed.splice(i, 1);
    added.splice(j, 1);
  }

  return { added, removed, changed };
}

/**
 * Drop "additions" that are really just the read window moving.
 *
 * The poll window is relative to now (e.g. -7d .. +60d), so it slides every run.
 * Without this, a daily poll reports a fake `added` for every event that crossed
 * the far edge of the window since yesterday — on a busy calendar that is dozens
 * of phantom rows a day, and a change feed that cries wolf gets ignored, which
 * costs more than having no change feed at all.
 *
 * An event only counts as ADDED if it falls inside the window we ALREADY looked
 * at. Anything outside it was never observed, so its absence proves nothing.
 * The mirror case is handled the same way for removals.
 */
export function withinWindow(iso, window) {
  if (!window?.from || !window?.to) return true; // no prior window recorded: cannot judge, do not invent
  const t = String(iso ?? "");
  return t >= String(window.from).slice(0, t.length) && t <= String(window.to);
}

export function filterToWindow(diff, prevWindow) {
  return {
    added: diff.added.filter((e) => withinWindow(e.start, prevWindow)),
    removed: diff.removed,
    changed: diff.changed,
    window_entered: diff.added.filter((e) => !withinWindow(e.start, prevWindow)).length,
  };
}

export function loadSnapshot(accountId) {
  return readJson(snapshotPath(accountId), null);
}

export function saveSnapshot(accountId, { window, events }) {
  writeJsonAtomic(snapshotPath(accountId), {
    account: accountId,
    taken: new Date().toISOString(),
    window,
    events: events.map(fingerprint),
  });
}

export function appendLedger(rows) {
  if (!rows.length) return 0;
  const file = ledgerPath();
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.appendFileSync(file, rows.map((r) => JSON.stringify(r)).join("\n") + "\n", { encoding: "utf8" });
  return rows.length;
}

export function readLedger({ since = null, limit = 200 } = {}) {
  const file = ledgerPath();
  if (!fs.existsSync(file)) return [];
  const out = [];
  for (const line of fs.readFileSync(file, "utf8").split(/\r?\n/)) {
    if (!line.trim()) continue;
    try {
      const row = JSON.parse(line);
      if (since && String(row.detected ?? "") < since) continue;
      out.push(row);
    } catch {
      continue; // one bad row never loses the ledger
    }
  }
  return out.slice(-limit);
}

/**
 * Turn one account's diff into ledger rows. `detected` is when WE noticed, and
 * is labelled as such — a poller cannot know when the change was actually made.
 */
export function toRows(accountId, diff, detected = new Date().toISOString()) {
  const rows = [];
  const base = { account: accountId, detected };
  for (const e of diff.added) rows.push({ ...base, change: "added", event: e });
  for (const e of diff.removed) rows.push({ ...base, change: "removed", event: e });
  for (const c of diff.changed) {
    rows.push({ ...base, change: "changed", fields: c.fields, event: c.after, was: c.before });
  }
  return rows;
}
