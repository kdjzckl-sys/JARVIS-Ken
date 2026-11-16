import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { etToday, shiftDay } from "./day.mjs";
import { tallyCalls, emptyTally } from "./callTally.mjs";
import { isStageRow, shouldApplyLoggedStage } from "./stageReconcile.mjs";
import { segmentOf } from "./segment";
import { readIntentScores, withIntent } from "./intentScores";
import { etTimestamp, recordCall, recordTransition } from "./afferentStore";
import {
  PIPELINES,
  scoreOf,
  bandFor,
  dealIdFromTitle,
  coercePriority,
  type PipelineKey,
  type DealsFile,
  type Deal,
  type DealChannels,
  type Priority,
} from "@/config/pipelines";

/**
 * Server-side reader/writer for Lambo's interactive deal store. The UI's
 * pipeline board is a *co-writer* of `deals.json` alongside Lambo (the agent) —
 * this module is the only place the UI touches it, so the contract stays in one
 * spot. Two invariants hold the line against divergence:
 *
 *   1. `deals.json` is the live per-deal state (the Kanban cards).
 *   2. `log.csv` stays the append-only audit trail. On an Auctus stage move we
 *      append a `stage-change` row in Lambo's own event grammar, so Lambo can
 *      still recompute every funnel count from the log without ever trusting
 *      a number this UI wrote. D2D counts stay aggregate — a card move there
 *      patches `deals.json` only (the doors/convos rows are session-logged).
 */

const REL: Record<PipelineKey, { deals: string; log: string }> = {
  auctus: {
    deals: "areas/auctus/lambo/deals.json",
    log: "areas/auctus/lambo/log.csv",
  },
  internships: {
    deals: "areas/internships/lambo/deals.json",
    log: "areas/internships/lambo/log.csv",
  },
};

/**
 * "Today" for this store is the ET day, not the UTC one — a call placed at
 * 21:00 ET Friday is already Saturday in UTC, and it was being logged that way.
 * Full account of what that cost is in `lib/day.mjs`.
 *
 * Re-exported because the dial routes import `etToday` from here.
 */
function today(): string {
  return etToday();
}
export { etToday };

/** Position of a stage in its pipeline (sourced=0, contacted=1, …). -1 if unknown. */
function stageIndex(key: PipelineKey, stage: string): number {
  return PIPELINES[key].stages.findIndex((s) => s.key === stage);
}

// Per-pipeline cache so the log→stage reconcile only re-reads when the log moved.
const lastLogMtime: Record<string, number> = {};
const lastReconcile: Record<string, { moved: number }> = {};

// Same idea for the log→phone_verified reconcile (separate mtime cache).
const lastVerifyMtime: Record<string, number> = {};
const lastVerifyReconcile: Record<string, { applied: number }> = {};

// Same idea for the log→notes reconcile (separate mtime cache).
const lastNotesMtime: Record<string, number> = {};
const lastNotesReconcile: Record<string, { applied: number }> = {};

// Intent (0–50) implied by a deal's stage — how far it has actually moved.
// Sourced = untouched; each step down the funnel is more engagement. Lambo's
// baseline; Kenneth's slider edits override it (see the qual refresh guard).
const STAGE_INTENT: Record<string, number> = {
  sourced: 0,
  contacted: 12,
  replied: 28,
  meeting: 38,
  proposal: 45,
  won: 50,
  lost: 0,
  // D2D stages (harmless for Auctus):
  appointment: 30,
  followup: 22,
};

function dealsPath(key: PipelineKey): string {
  return path.join(getVaultPath(), REL[key].deals);
}

function emptyFile(key: PipelineKey): DealsFile {
  return { pipeline: key, updated: "", deals: [] };
}

/**
 * Coerce the outbound channel handles, dropping empties so an absent block stays
 * absent (JSON.stringify omits `undefined`). Keeps deals.json clean and gives
 * dyno only real handles to route on. Returns undefined when nothing is present.
 */
function normChannels(raw: unknown): DealChannels | undefined {
  if (!raw || typeof raw !== "object") return undefined;
  const r = raw as Record<string, unknown>;
  const c: DealChannels = {};
  for (const k of ["email", "phone", "linkedin", "twitter", "instagram", "referral"] as const) {
    const v = r[k];
    if (typeof v === "string" && v.trim()) c[k] = v.trim();
  }
  if (r.sms_consent === true) c.sms_consent = true;
  // dyno's verification flag — NOT a string handle, so it's not in the loop above.
  // It must survive the read/write round-trip: the auctus-pipeline gate counts
  // phone_verified leads, so dropping it here silently wipes dyno's work and the
  // goal can never reach its target.
  if (r.phone_verified === true) c.phone_verified = true;
  return Object.keys(c).length ? c : undefined;
}

/**
 * The note segment shapes the BMW ingest emits (joined by " · "): a Signal line,
 * a source line, a "signal DATE" line, a "BMW fit.." score line, or a Title-Case
 * "City, ST". A note made entirely of these is machine-generated and safe to
 * refresh; anything else means Kenneth typed something and we must NOT clobber it.
 */
const MACHINE_NOTE_SEG: RegExp[] = [
  /^Signal: /,
  /^src: /,
  /^signal \d{4}-\d{2}-\d{2}$/,
  /^BMW fit /,
  /^([A-Z0-9][\w.'&#/-]*)(\s+[A-Z0-9][\w.'&#/-]*)*,\s*[A-Z]{2}$/, // Title-Case "City, ST"
];

/** True when every segment of `s` is BMW-generated (or it's blank) — safe to refresh. */
function isMachineNote(s: string): boolean {
  const t = (s || "").trim();
  if (!t) return true;
  return t.split(" · ").every((seg) => {
    const x = seg.trim();
    return x === "" || MACHINE_NOTE_SEG.some((re) => re.test(x));
  });
}

/** A real, hand-typed note: non-empty and not purely BMW machine text. The thing
 * worth durably logging — machine notes self-heal from the CSV, hand notes don't. */
function isRealNote(s: string): boolean {
  return Boolean((s || "").trim()) && !isMachineNote(s);
}

/** Coerce a parsed deal to the current schema, recomputing score/band defensively. */
function normalizeDeal(raw: Partial<Deal>, key: PipelineKey): Deal {
  const cfg = PIPELINES[key];
  const checklist: Record<string, boolean> = {};
  for (const c of cfg.checklist) checklist[c.key] = Boolean(raw.qual?.checklist?.[c.key]);
  const fit = Number(raw.qual?.fit) || 0;
  const intent = Number(raw.qual?.intent) || 0;
  const score = scoreOf(fit, intent);
  const stamp = raw.updated || raw.created || "";
  return {
    id: raw.id || dealIdFromTitle(raw.title || ""),
    title: raw.title || "",
    subtitle: raw.subtitle || "",
    stage: cfg.stages.some((s) => s.key === raw.stage) ? (raw.stage as string) : cfg.stages[0].key,
    acv: raw.acv === null || raw.acv === undefined ? null : Number(raw.acv),
    next_action: raw.next_action || "",
    next_touch: raw.next_touch || "",
    source: raw.source || "",
    priority: coercePriority(raw.priority),
    qual: {
      fit,
      intent,
      score,
      band: bandFor(score),
      checklist,
      disqualified: Boolean(raw.qual?.disqualified),
      reason: raw.qual?.reason || "",
    },
    channels: normChannels(raw.channels),
    notes: raw.notes || "",
    // Kept only when it is a real 2-letter code; never invented.
    ...(typeof raw.hq_state === "string" && /^[A-Za-z]{2}$/.test(raw.hq_state.trim())
      ? { hq_state: raw.hq_state.trim().toUpperCase() }
      : {}),
    created: raw.created || stamp || "",
    updated: stamp || "",
  };
}

export async function readDeals(key: PipelineKey): Promise<DealsFile> {
  // A file that is PRESENT but unparseable is a torn/corrupt read, NOT an empty
  // pipeline — and the two must never be conflated. If we returned emptyFile for
  // a torn read, addSourcedDeals would see zero existing deals, treat all ~720
  // BMW leads as net-new, and rebuild the whole store at `sourced` with `created`
  // reset — wiping every contacted/proposal stage and note. That is exactly the
  // "pipeline reset" bug. So: absent file → empty (legit first run); present-but-
  // torn → retry a few times (a concurrent non-atomic write resolves in ms), and
  // if it STILL won't parse, THROW so the caller aborts instead of rebuilding.
  const p = dealsPath(key);
  let lastErr: unknown;
  for (let attempt = 0; attempt < 4; attempt++) {
    let text: string;
    try {
      text = await fs.readFile(p, "utf8");
    } catch {
      // Genuinely absent (ENOENT) or unreadable — surface an empty pipeline.
      return emptyFile(key);
    }
    // A zero-length file is a write caught mid-truncate, not an empty store —
    // treat it as a transient torn read and retry rather than rebuilding.
    if (text.length > 0) {
      // Strip a leading UTF-8 BOM before parsing. PowerShell writers (patch
      // scripts, agent-run ConvertTo-Json) prepend one, and JSON.parse THROWS on
      // it — the BOM guard `leads.ts` already applies to CSVs.
      const clean = text.charCodeAt(0) === 0xfeff ? text.slice(1) : text;
      try {
        const parsed = JSON.parse(clean) as Partial<DealsFile>;
        return {
          pipeline: key,
          updated: parsed.updated || "",
          deals: (parsed.deals || []).map((d) => normalizeDeal(d, key)),
        };
      } catch (e) {
        lastErr = e;
      }
    }
    // Torn/empty read — brief backoff, then retry (the writer finishes fast).
    await new Promise((r) => setTimeout(r, 25 * (attempt + 1)));
  }
  // Present but still unparseable after retries — a real corruption. THROW so
  // addSourcedDeals/ingest abort (they catch and keep the last good result)
  // rather than silently rebuilding the pipeline from the CSVs.
  throw new Error(
    `readDeals(${key}): ${p} present but unparseable after retries — refusing to rebuild. ${String(lastErr)}`,
  );
}

/** Normalized company key for joining log rows to deals — mirrors the board's
 * own `companyKey` (lowercase, strip punctuation, collapse whitespace). */
function companyKey(name: string): string {
  return name
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

/** Parse one CSV line into cells, honoring double-quoted cells with escaped `""`. */
function parseCsvLine(line: string): string[] {
  const cells: string[] = [];
  let cur = "";
  let inQuotes = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (inQuotes) {
      if (ch === '"') {
        if (line[i + 1] === '"') {
          cur += '"';
          i++;
        } else inQuotes = false;
      } else cur += ch;
    } else if (ch === '"') {
      inQuotes = true;
    } else if (ch === ",") {
      cells.push(cur);
      cur = "";
    } else cur += ch;
  }
  cells.push(cur);
  return cells;
}

interface Activity {
  count: number;
  last: string; // latest YYYY-MM-DD seen
}

/**
 * Explicit outreach events — a touch regardless of stage. This is the vocabulary
 * BMW should emit to `log.csv` when it sends/dials (one row per attempt). Matched
 * case-insensitively against the `event` column. Extend this set as BMW's logging
 * vocabulary firms up — it's the single place the touch definition lives.
 */
const OUTREACH_EVENTS = new Set([
  "contacted",
  "contact",
  "email",
  "email-sent",
  "call",
  "dial",
  "cold-call",
  "voicemail",
  "vm",
  "reply",
  "replied",
  "linkedin",
  "dm",
  "touch",
  "outreach",
  "followup",
  "follow-up",
  "sequence",
]);

/**
 * Stages whose arrival implies a contact actually happened. A `stage-change` row
 * into one of these counts as a touch — you can't reach "replied"/"meeting"
 * without an outreach attempt — so the metric is meaningful before BMW emits
 * explicit outreach rows. Moves into `sourced` (no contact) or `lost`
 * (administrative kill) deliberately do NOT count.
 */
const CONTACT_STAGES = new Set(["contacted", "replied", "meeting", "proposal", "won"]);

/**
 * Decide whether one log row is a real outreach touch. Counts explicit outreach
 * events, plus stage-changes into a contact-implying stage. Everything else
 * (priority flips, disqualify notes, moves into sourced/lost) is ignored — so the
 * touchpoint count reflects actual contact, not every audit row.
 */
function rowIsTouch(cells: string[]): boolean {
  const event = (cells[2] || "").trim().toLowerCase();
  if (OUTREACH_EVENTS.has(event)) return true;
  if (event === "stage-change") {
    const toStage = (cells[4] || "").trim().toLowerCase();
    return CONTACT_STAGES.has(toStage);
  }
  return false;
}

/**
 * Derive per-company outreach activity from Lambo's append-only `log.csv`:
 * `date,company,event,from_stage,to_stage,...`. Only real outreach rows count
 * (see `rowIsTouch`): `count` is the touch total and `last` is the most recent
 * touch date. Keyed by normalized company so it joins to a deal's title. Returns
 * an empty map if the log is absent — never fabricates activity. This is the
 * read-only KPI layer: Lambo (and BMW, when it logs outreach) append rows; the
 * board only counts them.
 */
async function readActivity(key: PipelineKey): Promise<Map<string, Activity>> {
  const map = new Map<string, Activity>();
  if (!PIPELINES[key].logsToCsv) return map;
  let text: string;
  try {
    text = await fs.readFile(path.join(getVaultPath(), REL[key].log), "utf8");
  } catch {
    return map; // no log yet
  }
  const lines = text.split(/\r?\n/);
  for (let i = 1; i < lines.length; i++) {
    // skip header (row 0) and blanks
    const line = lines[i];
    if (!line.trim()) continue;
    const cells = parseCsvLine(line);
    if (!rowIsTouch(cells)) continue;
    const date = (cells[0] || "").trim();
    const company = companyKey(cells[1] || "");
    if (!company) continue;
    const prev = map.get(company);
    if (prev) {
      prev.count++;
      if (date > prev.last) prev.last = date;
    } else {
      map.set(company, { count: 1, last: date });
    }
  }
  return map;
}

/** Overlay derived touchpoint/last-contacted KPIs onto a file's deals. */
function withActivity(file: DealsFile, activity: Map<string, Activity>): DealsFile {
  return {
    ...file,
    deals: file.deals.map((d) => {
      const a = activity.get(companyKey(d.title));
      return { ...d, touchpoints: a?.count ?? 0, last_contacted: a?.last ?? "" };
    }),
  };
}

/**
 * Overlay the derived ownership segment (Auctus only) — the same read-time,
 * never-persisted pattern as withActivity. Corporate-owned offices are flagged so
 * the board can hide them from the dial view; franchisee offices carry their brand.
 * A no-op for non-Auctus pipelines (segment stays undefined).
 */
function withSegment(file: DealsFile): DealsFile {
  if (file.pipeline !== "auctus") return file;
  return {
    ...file,
    deals: file.deals.map((d) => {
      const { segment, brand } = segmentOf(d);
      return { ...d, segment, brand };
    }),
  };
}

/**
 * Like `readDeals`, but enriches each deal with Lambo's log-derived KPIs
 * (`touchpoints`, `last_contacted`) for display. Use for the board's read path;
 * the write paths (move/upsert/priority) stay on the bare `readDeals` so these
 * derived fields are never persisted back into `deals.json`.
 */
export async function readDealsWithActivity(key: PipelineKey): Promise<DealsFile> {
  const [file, activity, intent] = await Promise.all([
    readDeals(key),
    readActivity(key),
    readIntentScores(),
  ]);
  return withIntent(withSegment(withActivity(file, activity)), intent);
}

/**
 * Restore each deal's stage from Lambo's append-only `log.csv` — the documented
 * source of truth for funnel history. `deals.json` can drift from the log: a
 * re-source (or a regenerated store) resets every lead to `sourced` while the
 * log still records that the lead was contacted / advanced. This replays the
 * LATEST logged stage per company and advances any deal sitting behind it.
 *
 * Recovery-only on the LADDER: it never regresses a deal the board pushed past
 * the log and never moves a deal the log doesn't mention. The two TERMINAL
 * stages are the exception, and deliberately so — see `stageReconcile.mjs`. A
 * logged `won`/`lost` is an outcome, not a rung, so the latest one wins in
 * either direction; otherwise `lost` (last in the stage array) reads as forward
 * progress and becomes a state no correction can ever undo. `correction` rows
 * replay alongside `stage-change` rows for the same reason.
 * Idempotent + mtime-cached on the log; writes only when a stage actually moved
 * (so a 24/7 board poll never churns the file once everything is in sync).
 */
export async function reconcileStagesFromLog(
  key: PipelineKey,
  force = false,
): Promise<{ moved: number }> {
  if (!PIPELINES[key].logsToCsv) return { moved: 0 };
  const abs = path.join(getVaultPath(), REL[key].log);
  let mt = 0;
  try {
    mt = (await fs.stat(abs)).mtimeMs;
  } catch {
    return { moved: 0 }; // no log yet — nothing to restore
  }
  if (!force && mt === (lastLogMtime[key] ?? -1)) return lastReconcile[key] ?? { moved: 0 };

  let text: string;
  try {
    text = await fs.readFile(abs, "utf8");
  } catch {
    return { moved: 0 };
  }

  // Latest logged stage per company. File order is chronological (append-only),
  // so ">=" lets a later same-date row win the day.
  const latest = new Map<string, { stage: string; date: string }>();
  const lines = text.split(/\r?\n/);
  for (let i = 1; i < lines.length; i++) {
    if (!lines[i].trim()) continue;
    const cells = parseCsvLine(lines[i]);
    if (!isStageRow(cells[2])) continue;
    const company = companyKey(cells[1] || "");
    const toStage = (cells[4] || "").trim().toLowerCase();
    const date = (cells[0] || "").trim();
    if (!company || stageIndex(key, toStage) < 0) continue;
    const prev = latest.get(company);
    if (!prev || date >= prev.date) latest.set(company, { stage: toStage, date });
  }

  const file = await readDeals(key);
  let moved = 0;
  for (const d of file.deals) {
    const logged = latest.get(companyKey(d.title));
    if (!logged) continue;
    if (shouldApplyLoggedStage(d.stage, logged.stage, (st) => stageIndex(key, st))) {
      // NO TRANSITION ROW HERE, DELIBERATELY. This is a replay of a move that
      // already happened and was already recorded; emitting a row would file the
      // same event twice and date it today. If a future change makes this path
      // write one, it must pass `actor: "reconciler"` so it lands as a proxy —
      // a script restoring state is not the world telling us anything.
      d.stage = logged.stage;
      if (logged.date > d.updated) d.updated = logged.date;
      moved++;
    }
  }
  if (moved > 0) await writeDeals(key, file);
  lastLogMtime[key] = mt;
  lastReconcile[key] = { moved };
  return { moved };
}

/**
 * Restore each deal's `channels.phone_verified` from the append-only `log.csv` —
 * the same durability pattern as `reconcileStagesFromLog`, for dyno's direct-dial
 * verification. `phone_verified` is the one piece of dyno's work that lives ONLY
 * in `deals.json` (BMW's CSVs never carry it), so any store rebuild — a BOM'd
 * write, a re-source, a corrupt file — used to wipe it permanently. Persisting it
 * as a `phone-verified` / `phone-unverified` event and replaying it here makes it
 * survive any rebuild, exactly like stage history.
 *
 * Log grammar (reuses the standard row `date,company,event,from,to,acv,src,note`):
 *   - `phone-verified`   → set channels.phone_verified = true. If the `to` cell
 *                          (cells[4]) holds a phone, it's the corrected direct
 *                          line — apply it too (verification often fixes the number).
 *   - `phone-unverified` → set channels.phone_verified = false (a confirmed
 *                          company main-line, killed from the verified count).
 * Latest event per company wins (file order is chronological). Idempotent +
 * mtime-cached; writes only when a flag/phone actually changed.
 */
export async function reconcilePhoneVerifiedFromLog(
  key: PipelineKey,
  force = false,
): Promise<{ applied: number }> {
  if (!PIPELINES[key].logsToCsv) return { applied: 0 };
  const abs = path.join(getVaultPath(), REL[key].log);
  let mt = 0;
  try {
    mt = (await fs.stat(abs)).mtimeMs;
  } catch {
    return { applied: 0 }; // no log yet — nothing to restore
  }
  if (!force && mt === (lastVerifyMtime[key] ?? -1)) return lastVerifyReconcile[key] ?? { applied: 0 };

  let text: string;
  try {
    text = await fs.readFile(abs, "utf8");
  } catch {
    return { applied: 0 };
  }

  // Latest verify decision per company (verified true/false + optional corrected phone).
  const latest = new Map<string, { verified: boolean; phone: string; date: string }>();
  const lines = text.split(/\r?\n/);
  for (let i = 1; i < lines.length; i++) {
    if (!lines[i].trim()) continue;
    const cells = parseCsvLine(lines[i]);
    const event = (cells[2] || "").trim().toLowerCase();
    if (event !== "phone-verified" && event !== "phone-unverified") continue;
    const company = companyKey(cells[1] || "");
    if (!company) continue;
    const date = (cells[0] || "").trim();
    const phone = (cells[4] || "").trim();
    const prev = latest.get(company);
    if (!prev || date >= prev.date)
      latest.set(company, { verified: event === "phone-verified", phone, date });
  }
  if (latest.size === 0) {
    lastVerifyMtime[key] = mt;
    lastVerifyReconcile[key] = { applied: 0 };
    return { applied: 0 };
  }

  const file = await readDeals(key);
  let applied = 0;
  for (const d of file.deals) {
    const decision = latest.get(companyKey(d.title));
    if (!decision) continue;
    const ch: DealChannels = { ...(d.channels ?? {}) };
    let changed = false;
    if (decision.verified) {
      if (ch.phone_verified !== true) {
        ch.phone_verified = true;
        changed = true;
      }
      if (decision.phone && ch.phone !== decision.phone) {
        ch.phone = decision.phone;
        changed = true;
      }
    } else if (ch.phone_verified === true) {
      delete ch.phone_verified;
      changed = true;
    }
    if (changed) {
      d.channels = Object.keys(ch).length ? ch : undefined;
      applied++;
    }
  }
  if (applied > 0) await writeDeals(key, file);
  lastVerifyMtime[key] = mt;
  lastVerifyReconcile[key] = { applied };
  return { applied };
}

export async function readAllDeals(): Promise<Record<PipelineKey, DealsFile>> {
  const [auctus, internships] = await Promise.all([
    readDealsWithActivity("auctus"),
    readDealsWithActivity("internships"),
  ]);
  return { auctus, internships };
}

async function writeDeals(key: PipelineKey, file: DealsFile): Promise<void> {
  file.pipeline = key;
  file.updated = today();
  // Atomic write: serialize to a temp file on the SAME directory, then rename
  // over the target. `fs.rename` is atomic on a single volume, so a concurrent
  // reader (the board poll, another agent) only ever sees the OLD file or the
  // NEW file in full — never a half-written one. A plain writeFile here was the
  // torn-read that let readDeals see a truncated file, throw, and (previously)
  // trigger a full rebuild-from-CSV that flattened every stage. Unique-enough
  // temp suffix via pid+counter (Date.now/random are unavailable in some runners).
  //
  // WINDOWS HAZARD: unlike POSIX, `fs.rename` over an open destination throws a
  // sharing violation (EPERM / EACCES / EBUSY) whenever ANOTHER process has the
  // target open — and on this box `deals.json` is under constant concurrent
  // access (the board polls every 6s and each poll runs ingest + reconciles that
  // open it, plus the goal-runner and agents write it too). A single failed
  // rename used to throw straight out of upsertDeal, 500 the save, orphan the
  // temp file, and silently drop the note the user just typed. So the rename now
  // RETRIES with backoff on those transient sharing violations, and cleans up its
  // temp on total failure instead of leaving an orphan behind.
  const target = dealsPath(key);
  const tmp = `${target}.tmp-${process.pid}-${writeSeq++}`;
  const body = JSON.stringify(file, null, 2) + "\n";
  await fs.writeFile(tmp, body, "utf8");
  try {
    await renameWithRetry(tmp, target);
  } catch (e) {
    await fs.unlink(tmp).catch(() => {}); // never leave an orphaned temp behind
    throw e;
  }
}
let writeSeq = 0;

// Windows sharing-violation codes: a concurrent open handle on the destination
// makes rename fail transiently until that handle closes. Retrying clears it.
const RENAME_RETRY_CODES = new Set(["EPERM", "EACCES", "EBUSY", "EEXIST", "ENOTEMPTY"]);

/** `fs.rename` with backoff on Windows sharing violations. Total wait ≈ 1.5s
 * across attempts — long enough to outlast a 6s-poll reader's brief open, short
 * enough not to stall the save. Re-throws the last error if it never clears. */
async function renameWithRetry(tmp: string, target: string): Promise<void> {
  let lastErr: unknown;
  for (let attempt = 0; attempt < 10; attempt++) {
    try {
      await fs.rename(tmp, target);
      return;
    } catch (e) {
      const code = (e as NodeJS.ErrnoException).code || "";
      if (!RENAME_RETRY_CODES.has(code)) throw e; // a real error, not contention
      lastErr = e;
      await new Promise((r) => setTimeout(r, 20 * (attempt + 1)));
    }
  }
  throw lastErr;
}

/** Quote a CSV cell if it contains a comma, quote, or newline. */
function csvCell(v: string | number | null): string {
  const s = v === null || v === undefined ? "" : String(v);
  return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}

/**
 * Append a stage-change event to Lambo's Auctus `log.csv`, matching its schema:
 * `date,company,event,from_stage,to_stage,acv,source,notes`. Ensures the file
 * ends in a newline before appending so rows never run together.
 */
async function appendStageChange(
  key: PipelineKey,
  deal: Deal,
  fromStage: string,
  toStage: string,
): Promise<void> {
  if (!PIPELINES[key].logsToCsv) return;
  const abs = path.join(getVaultPath(), REL[key].log);
  const row =
    [
      today(),
      csvCell(deal.title),
      "stage-change",
      fromStage,
      toStage,
      csvCell(deal.acv),
      csvCell(deal.source),
      csvCell(`via /pipeline board${deal.qual.disqualified ? " · disqualified" : ""}`),
    ].join(",") + "\n";
  let existing = "";
  try {
    existing = await fs.readFile(abs, "utf8");
  } catch {
    // No log yet — Lambo seeds the header on first run; we only append events.
  }
  const prefix = existing && !existing.endsWith("\n") ? "\n" : "";
  await fs.appendFile(abs, prefix + row, "utf8");
}

/**
 * Persist a deal's note to Lambo's append-only `log.csv` so it survives ANY
 * future store rebuild — the same durability contract stages and phone_verified
 * already have. A note lives ONLY in `deals.json`; BMW's CSVs carry the machine
 * analyst note but never Kenneth's hand edits, so a torn/corrupt read that
 * rebuilds the store used to wipe every hand note permanently. Logging each note
 * change (including a deliberate clear → empty, so "latest wins" respects it) and
 * replaying it in `reconcileNotesFromLog` makes the note recoverable.
 *
 * Row grammar reuses the standard 8 columns with event `note`; the full note
 * text rides in the notes column (col 7). Embedded newlines are flattened to
 * " · " first — the log is read line-by-line, so a literal newline inside a cell
 * would split the row and corrupt the parse (a latent hazard the single-line
 * stage/verify events never hit). The copy in `deals.json` keeps its original
 * form; only the logged/restored copy is single-line.
 */
async function appendNoteEvent(key: PipelineKey, deal: Deal, note: string): Promise<void> {
  if (!PIPELINES[key].logsToCsv) return;
  const abs = path.join(getVaultPath(), REL[key].log);
  const flat = note.replace(/\r?\n/g, " · ").trim();
  const row =
    [today(), csvCell(deal.title), "note", "", "", "", "", csvCell(flat)].join(",") + "\n";
  let existing = "";
  try {
    existing = await fs.readFile(abs, "utf8");
  } catch {
    // No log yet — Lambo seeds the header on first run; we only append events.
  }
  const prefix = existing && !existing.endsWith("\n") ? "\n" : "";
  await fs.appendFile(abs, prefix + row, "utf8");
}

/* ─────────────────────── speed-dial console: call events ─────────────────── */

/**
 * Count logged CALL attempts per company from the append-only log.
 *
 * Until the dial console shipped there were 1,019 log rows and ZERO call events
 * — the call lane was completely uninstrumented, so "how many times have we
 * tried this lead" had no answer and every cold list was effectively dialed
 * blind. This is the read side of fixing that. Keyed by normalized company so it
 * joins to a deal title, exactly like `readActivity`.
 */
export async function readCallAttempts(key: PipelineKey): Promise<Map<string, number>> {
  const map = new Map<string, number>();
  if (!PIPELINES[key].logsToCsv) return map;
  let text: string;
  try {
    text = await fs.readFile(path.join(getVaultPath(), REL[key].log), "utf8");
  } catch {
    return map;
  }
  const lines = text.split(/\r?\n/);
  for (let i = 1; i < lines.length; i++) {
    if (!lines[i].trim()) continue;
    const cells = parseCsvLine(lines[i]);
    if ((cells[2] || "").trim() !== "call") continue;
    const company = companyKey(cells[1] || "");
    if (!company) continue;
    map.set(company, (map.get(company) ?? 0) + 1);
  }
  return map;
}

/** Map a deal id -> its logged call-attempt count. */
export async function callAttemptsById(
  key: PipelineKey,
  deals: Deal[],
): Promise<Map<string, number>> {
  const byCompany = await readCallAttempts(key);
  const out = new Map<string, number>();
  for (const d of deals) out.set(d.id, byCompany.get(companyKey(d.title)) ?? 0);
  return out;
}

/**
 * Today's logged calls, tallied from the append-only log.
 *
 * WHY SERVER-SIDE AND NOT A COUNTER IN THE PAGE
 * --------------------------------------------
 * Both dial surfaces used to count the session in React state — the desk in
 * `stat`, the phone in `done` — which meant the number on screen was really
 * "calls logged by THIS TAB since it was opened". Log twelve at the desk, pick
 * up the phone, and the phone said zero. Reload the desk and it also said zero.
 * Neither was lying about what it measured; both were measuring the wrong thing.
 *
 * The log is the only thing that actually knows how the day went, and it is the
 * same file for every device. Counting from it makes "23 dials today" mean the
 * same on the handset, at the desk, and after a reload.
 *
 * `date` is already written in ET by `logCall`, matching `etToday()` and the
 * `t=HH:MM` stamp — the whole dial lane runs on one clock, deliberately.
 */
export type { CallTally } from "./callTally.mjs";

export async function todayCallTally(key: PipelineKey) {
  const date = etToday();
  if (!PIPELINES[key].logsToCsv) return emptyTally(date);
  let text: string;
  try {
    text = await fs.readFile(path.join(getVaultPath(), REL[key].log), "utf8");
  } catch {
    return emptyTally(date);
  }
  return tallyCalls(text, date);
}

export interface CallOutcome {
  dispositionKey: string;
  label: string;
  stage: string | null;
  followUpDays: number | null;
  disqualify?: boolean;
  badNumber?: boolean;
  /**
   * What the gatekeeper did, on a `gatekeeper` disposition only. Rides in the
   * note as `gk=<key>` (see GK_OUTCOMES in lib/dialer.ts for why this is the
   * highest-value field the dialer captures). Absent or "unknown" is fine — the
   * trainer falls back to reading the prose.
   */
  gkOutcome?: string;
}

/**
 * Record one completed call and apply its consequences in a single transaction:
 * append the `call` row to the log (the durable audit trail), then patch the
 * deal's stage / next_touch / disqualification / phone validity.
 *
 * The LOG APPEND HAPPENS FIRST and deliberately so. If the deals.json write then
 * fails, the call is still recorded and the state is recoverable by replay —
 * which is the direction this store already leans (stages, notes and
 * phone_verified are all reconstructable from the log). The reverse order would
 * let a crash silently lose the fact that Kenneth spoke to someone.
 */
export async function logCall(
  key: PipelineKey,
  id: string,
  outcome: CallOutcome,
  note: string,
): Promise<Deal | null> {
  const file = await readDeals(key);
  const deal = file.deals.find((d) => d.id === id);
  if (!deal) return null;

  const fromStage = deal.stage;
  /**
   * A dial disposition may ADVANCE a lead or end it, never walk it backwards.
   *
   * The dispositions were written for a cold list, where every lead sits at
   * sourced or contacted and "Conversation -> contacted" is a step forward.
   * Once the phone can browse past `contacted` and return a call, the same
   * keypress on a lead at `meeting` would rewrite it to `contacted` — silently
   * undoing real pipeline progress with one thumb tap, and the log would record
   * the demotion as if it were the outcome.
   *
   * Terminal outcomes (won/lost, i.e. "Not interested" and "Do not call") are
   * exempt: ending a deal is a legitimate move from ANY stage. Everything else
   * is clamped to forward-only.
   */
  const stageOrder = PIPELINES[key].stages;
  const idxOf = (k: string) => stageOrder.findIndex((s) => s.key === k);
  const proposed = outcome.stage && outcome.stage !== fromStage ? outcome.stage : "";
  const isTerminal = Boolean(proposed && stageOrder.find((s) => s.key === proposed)?.terminal);
  const wouldRegress =
    Boolean(proposed) && !isTerminal && idxOf(proposed) >= 0 && idxOf(proposed) < idxOf(fromStage);
  const toStage = wouldRegress ? "" : proposed;
  const flatNote = (note || "").replace(/\r?\n/g, " · ").trim();
  const detail = [outcome.label, flatNote].filter(Boolean).join(" — ");

  if (PIPELINES[key].logsToCsv) {
    const abs = path.join(getVaultPath(), REL[key].log);
    const row =
      [
        today(),
        csvCell(deal.title),
        "call",
        fromStage,
        toStage,
        csvCell(deal.acv),
        csvCell(deal.source),
        // `t=HH:MM` is the hour-of-day the call was placed, in ET. The log's
        // `date` column is date-only, and hour-of-day is the single most
        // actionable thing the learning layer can learn (published B2B data puts
        // the best and worst hours ~2x apart). Rather than widen the 8-column
        // schema every reader depends on, the time rides in the note where
        // bin/dial/learn.py parses it.
        // `gk=` sits immediately after `t=` so the whole structured prefix is
        // one fixed-shape run that bin/trainer/mine.py unpacks in a single
        // regex. Only emitted when it carries information — an "unknown" token
        // on every row would be noise in a file Kenneth also reads by eye.
        csvCell(
          `[${outcome.dispositionKey}] t=${etHourMinute()}` +
            (outcome.gkOutcome && outcome.gkOutcome !== "unknown"
              ? ` gk=${outcome.gkOutcome}`
              : "") +
            ` ${detail} · via /dial`,
        ),
      ].join(",") + "\n";
    let existing = "";
    try {
      existing = await fs.readFile(abs, "utf8");
    } catch {
      /* no log yet */
    }
    const prefix = existing && !existing.endsWith("\n") ? "\n" : "";
    await fs.appendFile(abs, prefix + row, "utf8");
  }

  if (toStage && PIPELINES[key].stages.some((s) => s.key === toStage)) {
    deal.stage = toStage;
  }
  deal.next_touch =
    outcome.followUpDays === null ? "" : shiftDay(today(), outcome.followUpDays);
  if (outcome.disqualify) {
    deal.qual.disqualified = true;
    deal.qual.reason = deal.qual.reason || "Do-not-call requested on a live call";
  }
  if (outcome.badNumber) {
    // Not a deletion: the number is marked unusable so bosch re-enriches it and
    // the queue stops burning slots on it. Destroying the value would erase the
    // evidence of what was tried.
    deal.channels = { ...(deal.channels || {}), phone_verified: false };
  }
  deal.updated = today();
  await writeDeals(key, file);

  /**
   * THE AFFERENT WRITE. Everything above this line is efferent bookkeeping —
   * what the pipeline now believes. These two rows are the only record of what
   * came BACK, typed at the moment it came back.
   *
   * 98 of the 99 rows in `areas/sales-trainer/ground-truth/calls.jsonl` were
   * recovered by regex out of prose Kenneth typed into a note field months
   * earlier (`bin/trainer/mine.py`). `os/AFFERENT.md` calls that the proof that
   * "the signal is being generated at dial time and thrown away at the point of
   * production." This is the point of production.
   *
   * Deliberately LAST and deliberately non-fatal. The CSV append and the
   * deals.json patch are what make a dial count; an unwritable observation store
   * must never cost a logged call, so both helpers swallow their own errors.
   */
  await recordCall({
    date: today(),
    company: deal.title,
    disposition: outcome.dispositionKey,
    gkOutcome: outcome.gkOutcome,
    hour: etHour(),
    cohort: deal.source,
    evidence: flatNote,
  });
  if (toStage) {
    await recordTransition({
      ts: etTimestamp(),
      date: today(),
      pipeline: key,
      dealId: deal.id,
      company: deal.title,
      fromStage,
      toStage,
      // Kenneth pressed the disposition key on a live call. The stage that
      // follows is a deterministic mapping, but its CAUSE is a human observing
      // reality, which is what `stage-advance-human` claims — not that a rule
      // fired. A later replay of this same move is a reconciler and files as a
      // proxy; see `transitionSource` in lib/afferent.mjs.
      actor: "kenneth",
      surface: "/dial",
      trigger: `call-disposition:${outcome.dispositionKey}`,
    });
  }
  return deal;
}

/** Hour of day (0-23) in America/New_York. */
function etHour(): number {
  return Number(etHourMinute().slice(0, 2));
}

/** HH:MM in America/New_York — the called party's clock, per the NJ/NY footprint. */
function etHourMinute(): string {
  const p = new Intl.DateTimeFormat("en-US", {
    timeZone: "America/New_York",
    hour: "2-digit",
    minute: "2-digit",
    hour12: false,
  }).formatToParts(new Date());
  const g = (t: string) => p.find((x) => x.type === t)?.value ?? "00";
  return `${g("hour")}:${g("minute")}`;
}

/**
 * Restore each deal's `notes` from the append-only `log.csv` — the durability
 * twin of `reconcileStagesFromLog` / `reconcilePhoneVerifiedFromLog`. Replays the
 * LATEST `note` event per company and applies it when the deal's current note is
 * empty OR still machine-generated (BMW's auto text) — never clobbering a real
 * hand note already sitting in the store. Because every note change is logged
 * (including a clear to empty), "latest wins" means a deliberate clear is honored
 * and a note lost to a rebuild is recovered. Forward-safe, idempotent, and
 * mtime-cached; writes only when a note actually changed.
 */
export async function reconcileNotesFromLog(
  key: PipelineKey,
  force = false,
): Promise<{ applied: number }> {
  if (!PIPELINES[key].logsToCsv) return { applied: 0 };
  const abs = path.join(getVaultPath(), REL[key].log);
  let mt = 0;
  try {
    mt = (await fs.stat(abs)).mtimeMs;
  } catch {
    return { applied: 0 }; // no log yet — nothing to restore
  }
  if (!force && mt === (lastNotesMtime[key] ?? -1)) return lastNotesReconcile[key] ?? { applied: 0 };

  let text: string;
  try {
    text = await fs.readFile(abs, "utf8");
  } catch {
    return { applied: 0 };
  }

  // Latest note per company (file order is chronological → last row wins).
  const latest = new Map<string, { note: string; date: string }>();
  const lines = text.split(/\r?\n/);
  for (let i = 1; i < lines.length; i++) {
    if (!lines[i].trim()) continue;
    const cells = parseCsvLine(lines[i]);
    if ((cells[2] || "").trim().toLowerCase() !== "note") continue;
    const company = companyKey(cells[1] || "");
    if (!company) continue;
    const date = (cells[0] || "").trim();
    const note = (cells[7] || "").trim();
    const prev = latest.get(company);
    if (!prev || date >= prev.date) latest.set(company, { note, date });
  }
  if (latest.size === 0) {
    lastNotesMtime[key] = mt;
    lastNotesReconcile[key] = { applied: 0 };
    return { applied: 0 };
  }

  const file = await readDeals(key);
  let applied = 0;
  for (const d of file.deals) {
    const logged = latest.get(companyKey(d.title));
    if (!logged) continue;
    // Only overwrite an empty or still-machine note — a real hand note present
    // in the store is authoritative (and was itself logged, so it already
    // matches the latest row). This is what keeps reconcile from clobbering a
    // note the board holds while still restoring one a rebuild dropped.
    const replaceable = !d.notes.trim() || isMachineNote(d.notes);
    if (replaceable && logged.note !== d.notes) {
      d.notes = logged.note;
      applied++;
    }
  }
  if (applied > 0) await writeDeals(key, file);
  lastNotesMtime[key] = mt;
  lastNotesReconcile[key] = { applied };
  return { applied };
}

/**
 * Move one deal to a new stage. Patches deals.json, appends the `stage-change`
 * row to log.csv (Auctus), and writes the TYPED transition row.
 *
 * `actor` / `surface` are the provenance of the move and default to the one
 * caller that exists — Kenneth dragging a card on the `/pipeline` board. An
 * agent, a script or a replay MUST pass its own name: `transitionSource` files
 * anything that is not a human as `stage-advance (pending)`, a proxy, and that
 * distinction is the entire reason the store is worth keeping. A funnel history
 * where a script promoting its own lead reads the same as a prospect agreeing to
 * a meeting is the bmw/dyno failure with different column names.
 */
export async function moveDeal(
  key: PipelineKey,
  id: string,
  toStage: string,
  provenance: { actor?: string; surface?: string; trigger?: string } = {},
): Promise<Deal | null> {
  const cfg = PIPELINES[key];
  if (!cfg.stages.some((s) => s.key === toStage)) return null;
  const file = await readDeals(key);
  const deal = file.deals.find((d) => d.id === id);
  if (!deal) return null;
  const fromStage = deal.stage;
  if (fromStage === toStage) return deal;
  deal.stage = toStage;
  deal.updated = today();
  await writeDeals(key, file);
  await appendStageChange(key, deal, fromStage, toStage);
  await recordTransition({
    ts: etTimestamp(),
    date: today(),
    pipeline: key,
    dealId: deal.id,
    company: deal.title,
    fromStage,
    toStage,
    actor: provenance.actor ?? "kenneth",
    surface: provenance.surface ?? "/pipeline",
    trigger: provenance.trigger ?? "manual-move",
  });
  return deal;
}

/** Demo seed cards — phased out automatically once real BMW leads land. */
const DEMO_IDS = new Set(["demo-acme-realty", "demo-borough-brokers", "demo-d2d-maple-st"]);

/**
 * Append new leads as `sourced` deals — the BMW → Lambo intake. Idempotent and
 * non-destructive: a company already in the store (by id) is skipped, never
 * overwritten, so a manual stage move / ACV / priority the board already holds
 * survives re-ingest. Once real leads land, the demo seed cards phase out.
 * Writes only when something actually changed.
 */
export async function addSourcedDeals(
  key: PipelineKey,
  incoming: Partial<Deal>[],
): Promise<{ added: number; skipped: number; total: number }> {
  const file = await readDeals(key);
  const byId = new Map(file.deals.map((d) => [d.id, d]));
  let added = 0;
  let skipped = 0;
  let enriched = 0;
  // Engaged leads (contacted+) whose note changed this ingest — logged AFTER the
  // write so even BMW's machine context on a contacted deal survives a rebuild
  // (or BMW later dropping the row). Sourced leads are skipped: their note just
  // re-derives from the CSV, so logging it would only bloat the audit trail.
  const notesToLog: Deal[] = [];
  for (const inc of incoming) {
    const norm = normalizeDeal(inc, key);
    if (!norm.id) {
      skipped++;
      continue;
    }
    const existing = byId.get(norm.id);
    if (existing) {
      // Keep the lead's BMW info connected to its deal at EVERY stage. This is
      // additive enrichment only — it never touches the stage / priority / ACV
      // the board or Lambo own, and every field is guarded against clobbering a
      // hand edit. So the contact, phone, and signal travel with the lead all the
      // way down the funnel, not just while it sits in the first two columns.
      let touched = false;
      // Channels: sync to BMW's current handles (phone/email/social/referral) —
      // add what it lacked AND correct stale ones (e.g. a company LinkedIn page
      // swapped for the DM's `/in/` profile). But NEVER let a BMW re-ingest wipe
      // dyno's verification: `phone_verified` (and `sms_consent`) are owned by
      // dyno/consent, not BMW, so they don't appear in `norm.channels`. Carry
      // them forward from the existing deal so refreshing BMW handles can't
      // silently clear a confirmed direct-dial or a logged SMS consent.
      if (norm.channels) {
        const merged: DealChannels = { ...norm.channels };
        if (existing.channels?.phone_verified === true) merged.phone_verified = true;
        if (existing.channels?.sms_consent === true) merged.sms_consent = true;
        if (JSON.stringify(merged) !== JSON.stringify(existing.channels)) {
          existing.channels = merged;
          touched = true;
        }
      }
      // Contact: extend a bare DM name with the title BMW carries ("Name · Title")
      // — but only when the new subtitle is the existing one plus more, so a
      // hand-edited contact is never overwritten.
      if (
        norm.subtitle &&
        norm.subtitle !== existing.subtitle &&
        norm.subtitle.startsWith(existing.subtitle)
      ) {
        existing.subtitle = norm.subtitle;
        touched = true;
      }
      // Notes: refresh BMW's signal/score context — but ONLY while the note is
      // still machine-generated. The instant Kenneth types a real note, this
      // guard stops touching it, so his notes are never clobbered by a re-ingest.
      if (norm.notes && norm.notes !== existing.notes && isMachineNote(existing.notes)) {
        existing.notes = norm.notes;
        touched = true;
        if (CONTACT_STAGES.has(existing.stage)) notesToLog.push(existing);
      }
      // Qualification: set Lambo's baseline — signal-aware Fit + BANT from BMW,
      // Intent from the deal's current stage — but ONLY while Kenneth hasn't
      // qualified it himself. "Untouched" = the machine default: not disqualified,
      // Intent still 0, and Need/Timeline/Budget all unchecked. Once he drags a
      // slider or checks a box, this leaves the deal alone.
      const q = existing.qual;
      const untouched =
        !q.disqualified && !q.intent && !q.checklist.need && !q.checklist.timeline && !q.checklist.budget;
      if (norm.qual && untouched) {
        const fit = norm.qual.fit;
        const intent = STAGE_INTENT[existing.stage] ?? 0;
        const score = scoreOf(fit, intent);
        const nextQual = {
          ...q,
          fit,
          intent,
          score,
          band: bandFor(score),
          checklist: { ...q.checklist, ...norm.qual.checklist },
        };
        if (JSON.stringify(nextQual) !== JSON.stringify(q)) {
          existing.qual = nextQual;
          touched = true;
        }
      }
      if (touched) enriched++;
      skipped++;
      continue;
    }
    byId.set(norm.id, norm);
    norm.created = norm.created || today();
    norm.updated = norm.updated || today();
    file.deals.push(norm);
    added++;
  }

  let changed = added > 0 || enriched > 0;
  if (added > 0) {
    const before = file.deals.length;
    file.deals = file.deals.filter((d) => !DEMO_IDS.has(d.id));
    if (file.deals.length !== before) changed = true;
  }
  if (changed) await writeDeals(key, file);
  // Durably record the refreshed notes for engaged leads (after the store write
  // so a failed append never blocks the ingest). Latest-wins in the log, so a
  // later hand edit via upsertDeal still supersedes this machine note.
  for (const d of notesToLog) {
    if (d.notes) await appendNoteEvent(key, d, d.notes);
  }
  return { added, skipped, total: file.deals.length };
}

/**
 * Set a deal's manual priority (Kenneth's R/Y/G override). Patches `deals.json`
 * only — priority is a work-order flag, not a funnel event, so it deliberately
 * does NOT append to `log.csv`. Bumps `updated` so the later-timestamp-wins
 * reconciliation lets a board edit beat a stale agent snapshot.
 */
export async function setPriority(
  key: PipelineKey,
  id: string,
  priority: Priority,
): Promise<Deal | null> {
  const file = await readDeals(key);
  const deal = file.deals.find((d) => d.id === id);
  if (!deal) return null;
  deal.priority = priority;
  deal.updated = today();
  await writeDeals(key, file);
  return deal;
}

/**
 * Create or update a deal. New deals (no matching id) are appended; existing
 * ones are merged. Recomputes score/band from fit+intent. If the stage changed,
 * logs the stage-change event too.
 */
export async function upsertDeal(key: PipelineKey, input: Partial<Deal>): Promise<Deal | null> {
  const file = await readDeals(key);
  const incoming = normalizeDeal(input, key);
  if (!incoming.title) return null;
  if (!incoming.id) incoming.id = dealIdFromTitle(incoming.title);
  incoming.updated = today();

  const idx = file.deals.findIndex((d) => d.id === incoming.id);
  let fromStage: string | null = null;
  let priorNote = "";
  if (idx === -1) {
    incoming.created = incoming.created || today();
    file.deals.push(incoming);
  } else {
    fromStage = file.deals[idx].stage;
    priorNote = file.deals[idx].notes || "";
    incoming.created = file.deals[idx].created || incoming.created;
    file.deals[idx] = incoming;
  }
  // Durably record a note change to the append-only log BEFORE the deals.json
  // write. The log append (fs.appendFile) is far more reliable than the store
  // write (fs.rename, which loses races on Windows — see writeDeals), so
  // logging first guarantees the note survives even if the store write is
  // dropped: reconcileNotesFromLog restores it into deals.json on the next read.
  // Log when the note actually changed AND either side is a real (hand-typed)
  // note — a clear of a hand note is logged too (empty text, "latest wins" honors
  // the clear). Pure machine-note churn from re-ingest isn't logged here (that
  // path is in addSourcedDeals, gated to engaged leads) so the log stays signal.
  if (incoming.notes !== priorNote && (isRealNote(incoming.notes) || isRealNote(priorNote))) {
    await appendNoteEvent(key, incoming, incoming.notes);
  }
  await writeDeals(key, file);
  if (fromStage !== null && fromStage !== incoming.stage) {
    await appendStageChange(key, incoming, fromStage, incoming.stage);
    // The editor drawer is a human surface, so this is `stage-advance-human` for
    // the same reason the board drag is. A NEW deal (fromStage === null) is an
    // intake, not a transition, and gets no row — a lead appearing at `sourced`
    // is something this repo did, not something that came back.
    await recordTransition({
      ts: etTimestamp(),
      date: today(),
      pipeline: key,
      dealId: incoming.id,
      company: incoming.title,
      fromStage,
      toStage: incoming.stage,
      actor: "kenneth",
      surface: "/pipeline",
      trigger: "deal-editor",
    });
  }
  return incoming;
}

export async function deleteDeal(key: PipelineKey, id: string): Promise<boolean> {
  const file = await readDeals(key);
  const before = file.deals.length;
  file.deals = file.deals.filter((d) => d.id !== id);
  if (file.deals.length === before) return false;
  await writeDeals(key, file);
  return true;
}

/**
 * Apply what a call note told JARVIS to do (lib/noteActions.mjs -> lib/noteActionsServer.ts).
 *
 * Kenneth 2026-11-16: "whenever I save the notes ... under certain instructions ... you should be
 * taking care of other things". Its own writer, rather than a second upsertDeal, for two reasons:
 *   - provenance: the transition is recorded as actor `jarvis` / surface `note-actions`, so the
 *     afferent store never reads a note-driven move as a drag Kenneth made by hand;
 *   - the same guards logCall uses: a stage only moves FORWARD, except a terminal move (Lost), which
 *     is legal from any stage, exactly the "Not interested" key's rule.
 *
 * `appendNote` adds his dial-console note (which logCall writes only to the CSV) to the deal under
 * his own date stamp, logged first like every hand note, so the email lane and the board both see it.
 */
export async function applyNotePatch(
  key: PipelineKey,
  id: string,
  patch: { stage?: string; next_touch?: string; phone_verified?: boolean; appendNote?: string },
  trigger: string,
): Promise<Deal | null> {
  const file = await readDeals(key);
  const deal = file.deals.find((d) => d.id === id);
  if (!deal) return null;
  const stages = PIPELINES[key].stages;
  const idxOf = (k: string) => stages.findIndex((s) => s.key === k);
  const fromStage = deal.stage;
  let toStage = "";
  if (patch.stage && patch.stage !== fromStage && idxOf(patch.stage) >= 0) {
    const terminal = Boolean(stages[idxOf(patch.stage)].terminal);
    if (terminal || idxOf(patch.stage) > idxOf(fromStage)) toStage = patch.stage;
  }
  if (toStage) deal.stage = toStage;
  if (patch.next_touch !== undefined) deal.next_touch = patch.next_touch;
  if (patch.phone_verified === false) deal.channels = { ...(deal.channels || {}), phone_verified: false };
  if (patch.appendNote && patch.appendNote.trim()) {
    deal.notes = deal.notes ? `${deal.notes.trimEnd()}\n\n${patch.appendNote.trim()}` : patch.appendNote.trim();
    await appendNoteEvent(key, deal, deal.notes);
  }
  deal.updated = today();
  await writeDeals(key, file);
  if (toStage) {
    await appendStageChange(key, deal, fromStage, toStage);
    await recordTransition({
      ts: etTimestamp(),
      date: today(),
      pipeline: key,
      dealId: deal.id,
      company: deal.title,
      fromStage,
      toStage,
      actor: "jarvis",
      surface: "note-actions",
      trigger: `note-instruction:${trigger}`,
    });
  }
  return deal;
}
