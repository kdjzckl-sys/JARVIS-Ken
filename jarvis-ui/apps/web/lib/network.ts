import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import {
  LANES,
  cadenceFor,
  decisionKey,
  dueState,
  goalGate,
  isSafeSlug,
  parseDecisionKey,
  parseAlumniPipeline,
  parseAlumniUnverified,
  parseContact,
  parseEvents,
  parseRunState,
  slugFromFilename,
  type AlumniRow,
  type Contact,
  type DecisionValue,
  type DueState,
  type EventRoster,
  type GoalGate,
  type RunState,
  type UnverifiedRow,
} from "./network-parse.mjs";

/**
 * Server-side reader/writer for the network CRM (`areas/network/`).
 *
 * THE INVERSION THAT DEFINES THIS MODULE (areas/network/CRM-SPEC.md): the
 * markdown files are the source of truth and this UI NEVER writes to them.
 * extro rewrites `contacts/<slug>.md` on every daily pass and pirate rewrites
 * `alumni/*.md`; a UI write into either would collide with an agent pass, and a
 * duplicate JSON mirror of their content would silently drift from it — the same
 * failure class as the deals.json BOM wipe and the writeDeals rename drop.
 *
 * So the writer half of this module touches exactly two files, and nothing else:
 *
 *   decisions.json     — Kenneth's call per contact. UI is the only writer.
 *   draft-queue.jsonl  — append-only outbound queue. UI appends, the CDP Gmail
 *                        flow consumes. Appending is the ONLY outbound action
 *                        this surface can take; nothing here ever sends.
 *
 * One writer per file means no cross-process lock is needed (unlike deals.ts).
 * The atomic temp+rename with the Windows sharing-violation retry is still
 * ported, because the board polls this file while the daemon holds handles open.
 */

const REL = {
  contactsDir: "areas/network/contacts",
  alumniPipeline: "areas/network/alumni/pipeline.md",
  alumniEvents: "areas/network/alumni/events.md",
  alumniUnverified: "areas/network/alumni/unverified.md",
  extroState: "areas/network/extro/state.md",
  pirateState: "areas/network/pirate/state.md",
  decisions: "areas/network/decisions.json",
  draftQueue: "areas/network/draft-queue.jsonl",
} as const;

function abs(rel: string): string {
  return path.join(getVaultPath(), rel);
}

/** Local calendar date (YYYY-MM-DD). Computed once per read so the whole
 *  snapshot — due dates, gate, run health — agrees on what "today" is. */
export function today(): string {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

async function readTextOrEmpty(rel: string): Promise<string> {
  try {
    return await fs.readFile(abs(rel), "utf8");
  } catch {
    return "";
  }
}

// ── decisions.json ────────────────────────────────────────────────────────

export interface DecisionKpi {
  sent_at: string | null;
  replied_at: string | null;
  call_booked_at: string | null;
}

export interface DecisionRecord {
  decision: DecisionValue;
  decided_at: string;
  note: string;
  kpi: DecisionKpi;
}

export interface DecisionsFile {
  updated: string;
  /**
   * Keyed `"<slug>:<draft_index>"` — one verdict PER DRAFT, not per contact.
   * Emily Wood has two drafts; a contact-keyed store could hold only one of her
   * verdicts, so recording the second would erase the first.
   *
   * `draft_index` is deliberately absent from the record body: it is already in
   * the key, and two copies of the same fact can disagree.
   */
  decisions: Record<string, DecisionRecord>;
}

function emptyDecisions(): DecisionsFile {
  return { updated: "", decisions: {} };
}

function normalizeDecision(raw: unknown): DecisionRecord | null {
  if (!raw || typeof raw !== "object") return null;
  const r = raw as Record<string, unknown>;
  const d = r.decision;
  if (d !== "yes" && d !== "no" && d !== "hold") return null;
  const kpi = (r.kpi || {}) as Record<string, unknown>;
  const stamp = (v: unknown) => (typeof v === "string" && v ? v : null);
  return {
    decision: d,
    decided_at: typeof r.decided_at === "string" ? r.decided_at : "",
    note: typeof r.note === "string" ? r.note : "",
    kpi: {
      // KPI is sent / replied / call_booked ONLY. There is no open-tracking here
      // and there never will be (CRM-SPEC hard constraint 2): no pixel
      // infrastructure exists, and a fabricated "opened" number is worse than
      // no number at all.
      sent_at: stamp(kpi.sent_at),
      replied_at: stamp(kpi.replied_at),
      call_booked_at: stamp(kpi.call_booked_at),
    },
  };
}

/**
 * Read `decisions.json`.
 *
 * ABSENT is an empty store (legitimate first run). PRESENT-BUT-UNUSABLE THROWS —
 * whether it is unparseable JSON, the wrong SHAPE, or carries a record this
 * version cannot read. It is never silently coerced to `{}`. Returning empty for
 * a bad read is exactly how `deals.json` lost its verified phone numbers: the
 * next write persists the empty object over real data. The caller surfaces the
 * throw as a hard error in the UI, and the write path refuses to run at all
 * while it stands. A zero-length file is treated as a write caught mid-truncate
 * and retried, not as an empty store.
 */
export async function readDecisions(): Promise<DecisionsFile> {
  const p = abs(REL.decisions);
  let lastErr: unknown;
  for (let attempt = 0; attempt < 4; attempt++) {
    let text: string;
    try {
      text = await fs.readFile(p, "utf8");
    } catch {
      return emptyDecisions();
    }
    if (text.length > 0) {
      // Strip a leading UTF-8 BOM before parsing — PowerShell writers prepend
      // one and JSON.parse throws on it. Never write one back.
      const cleanText = text.charCodeAt(0) === 0xfeff ? text.slice(1) : text;
      try {
        // SHAPE, NOT JUST SYNTAX. `JSON.parse` succeeding is not evidence the
        // data is what we expect. Every check below exists because the previous
        // version only caught syntax errors: a valid-JSON file of the wrong
        // shape (`decisions` missing, an array, a string) read as EMPTY with no
        // error, and because recordDecision writes the object it just read, one
        // legitimate click then persisted the erasure. Reproduced: a file
        // holding a real verdict lost it to a single unrelated click.
        const parsed: unknown = JSON.parse(cleanText);
        const isPlain = (v: unknown): v is Record<string, unknown> =>
          Boolean(v) && typeof v === "object" && !Array.isArray(v);

        if (!isPlain(parsed)) {
          throw new Error("root is not a JSON object");
        }
        const rawDecisions = parsed.decisions;
        if (rawDecisions !== undefined && !isPlain(rawDecisions)) {
          throw new Error(
            `.decisions is present but is a ${Array.isArray(rawDecisions) ? "array" : typeof rawDecisions}, not an object`,
          );
        }
        if (rawDecisions === undefined && Object.keys(parsed).length > 0) {
          throw new Error(
            "no .decisions key — wrong shape, refusing to treat a populated file as empty",
          );
        }

        const out = emptyDecisions();
        out.updated = typeof parsed.updated === "string" ? parsed.updated : "";
        const unreadable: string[] = [];
        for (const [key, rec] of Object.entries(rawDecisions ?? {})) {
          const parsedKey = parseDecisionKey(key);
          const norm = normalizeDecision(rec);
          if (norm && parsedKey) out.decisions[key] = norm;
          else unreadable.push(key);
        }
        // Dropping an unreadable record on READ is fine. Silently PERSISTING
        // that drop is not — that is how deals.json lost its verified phone
        // numbers. This includes the superseded contact-keyed shape: CRM-SPEC
        // says such a record is "dropped on read", and without this throw the
        // next write deleted it from disk instead.
        if (unreadable.length) {
          throw new Error(
            `${unreadable.length} record(s) are not keyed "<safe-slug>:<0-99>" or failed validation ` +
              `(${unreadable.slice(0, 5).map((k) => JSON.stringify(k)).join(", ")}` +
              `${unreadable.length > 5 ? ", …" : ""}) — refusing to write over them. ` +
              `Fix or archive the file by hand.`,
          );
        }
        return out;
      } catch (e) {
        lastErr = e;
        // A shape error is deterministic — retrying re-reads the same bytes and
        // wastes ~150ms before failing anyway. Only a torn/partial read is worth
        // a retry, and that surfaces as a SyntaxError from JSON.parse.
        if (!(e instanceof SyntaxError)) break;
      }
    }
    await new Promise((r) => setTimeout(r, 25 * (attempt + 1)));
  }
  throw new Error(
    `readDecisions: ${p} is present but unusable — refusing to reset it to {}. ` +
      `${lastErr instanceof Error ? lastErr.message : String(lastErr)}`,
  );
}

let writeSeq = 0;
const RENAME_RETRY_CODES = new Set(["EPERM", "EACCES", "EBUSY", "EEXIST", "ENOTEMPTY"]);

/** `fs.rename` with backoff on Windows sharing violations — a concurrent open
 *  handle on the destination makes rename fail transiently until it closes.
 *  Ported from the writeDeals rename-drop fix; without it a save silently 500s
 *  and the decision is lost. */
async function renameWithRetry(tmp: string, target: string): Promise<void> {
  let lastErr: unknown;
  for (let attempt = 0; attempt < 10; attempt++) {
    try {
      await fs.rename(tmp, target);
      return;
    } catch (e) {
      const code = (e as NodeJS.ErrnoException).code || "";
      if (!RENAME_RETRY_CODES.has(code)) throw e;
      lastErr = e;
      await new Promise((r) => setTimeout(r, 20 * (attempt + 1)));
    }
  }
  throw lastErr;
}

/** Atomic write: serialize to a temp file in the same directory, then rename
 *  over the target so a concurrent reader sees the old file or the new one in
 *  full, never a half-written one. Cleans up its temp on failure. */
async function writeDecisions(file: DecisionsFile): Promise<void> {
  const target = abs(REL.decisions);
  await fs.mkdir(path.dirname(target), { recursive: true });
  const tmp = `${target}.tmp-${process.pid}-${writeSeq++}`;
  const body = JSON.stringify(file, null, 2) + "\n";
  await fs.writeFile(tmp, body, "utf8");
  try {
    await renameWithRetry(tmp, target);
  } catch (e) {
    await fs.unlink(tmp).catch(() => {});
    throw e;
  }
}

// ── draft-queue.jsonl ─────────────────────────────────────────────────────

export interface QueueEntry {
  ts: string;
  slug: string;
  channel: string;
  subject: string;
  body: string;
  source: "ui";
}

/** Local ISO-8601 with offset, e.g. 2026-07-29T11:04:00-04:00. */
function localIso(): string {
  const d = new Date();
  const p = (n: number) => String(n).padStart(2, "0");
  const off = -d.getTimezoneOffset();
  const sign = off >= 0 ? "+" : "-";
  return (
    `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}` +
    `T${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())}` +
    `${sign}${p(Math.floor(Math.abs(off) / 60))}:${p(Math.abs(off) % 60)}`
  );
}

/**
 * Append exactly one line to `draft-queue.jsonl`.
 *
 * Append-only by construction — this is the only write to the file and it never
 * reads, rewrites, or truncates it, so a torn read cannot lose queued drafts.
 * The newline prefix guards against a previous writer that ended without one.
 *
 * A queued line is a DRAFT REQUEST, not a send. The CDP Gmail flow turns it into
 * an unsent Gmail draft in `kenneth.lionel73@`; Kenneth sends every message by
 * hand, and LinkedIn is never automated at all.
 */
async function appendDraftQueue(entry: QueueEntry): Promise<void> {
  const target = abs(REL.draftQueue);
  await fs.mkdir(path.dirname(target), { recursive: true });
  let existing = "";
  try {
    existing = await fs.readFile(target, "utf8");
  } catch {
    // No queue yet — the first append creates it.
  }
  const prefix = existing && !existing.endsWith("\n") ? "\n" : "";
  await fs.appendFile(target, prefix + JSON.stringify(entry) + "\n", "utf8");
}

// ── read model ────────────────────────────────────────────────────────────

export interface ContactView extends Contact {
  due: DueState;
  /**
   * Verdicts for THIS contact, keyed by draft index. A contact with two drafts
   * can hold two independent decisions; deciding one never disturbs the other.
   */
  decisions: Record<number, DecisionRecord>;
  /** Draft indexes with no decision recorded. */
  undecidedDrafts: number[];
}

export interface LaneView {
  lane: string;
  cadence: ReturnType<typeof cadenceFor>;
  contacts: ContactView[];
}

export interface NetworkSnapshot {
  today: string;
  contacts: ContactView[];
  lanes: LaneView[];
  dueNow: ContactView[];
  awaiting: { contact: ContactView; draftIndex: number }[];
  alumni: AlumniRow[];
  unverified: UnverifiedRow[];
  events: EventRoster;
  runs: {
    extro: RunState & { parsedDrafts: number | null; mismatch: boolean };
    pirate: RunState & { parsedDrafts: number | null; mismatch: boolean };
  };
  gate: GoalGate;
  decisionsUpdated: string;
  /** Hard errors (e.g. a corrupt decisions.json). Surfaced, never swallowed. */
  errors: string[];
}

async function readContacts(): Promise<Contact[]> {
  const dir = abs(REL.contactsDir);
  let names: string[];
  try {
    names = await fs.readdir(dir);
  } catch {
    return [];
  }
  const out: Contact[] = [];
  for (const name of names.sort()) {
    if (!name.toLowerCase().endsWith(".md")) continue;
    // README.md is the CRM index, not a person. The shipped gate script globs
    // *.md and therefore counts it as a contact; this does not.
    const slug = slugFromFilename(name);
    if (!slug) continue;
    let text: string;
    try {
      text = await fs.readFile(path.join(dir, name), "utf8");
    } catch {
      continue;
    }
    out.push(parseContact(slug, text));
  }
  return out;
}

/**
 * Build the whole `/network` read model from the markdown, overlaying only the
 * decisions this UI owns. Never fabricates: an absent file reads as absent and
 * an empty roster renders as empty.
 */
export async function readNetwork(): Promise<NetworkSnapshot> {
  const day = today();
  const errors: string[] = [];

  const [contacts, pipelineText, unverifiedText, eventsText, extroText, pirateText] =
    await Promise.all([
      readContacts(),
      readTextOrEmpty(REL.alumniPipeline),
      readTextOrEmpty(REL.alumniUnverified),
      readTextOrEmpty(REL.alumniEvents),
      readTextOrEmpty(REL.extroState),
      readTextOrEmpty(REL.pirateState),
    ]);

  let decisionsFile = emptyDecisions();
  try {
    decisionsFile = await readDecisions();
  } catch (e) {
    // A corrupt store is a hard error the UI must show — it is NOT an empty set
    // of decisions, and treating it as one would let the next write erase it.
    errors.push(String(e instanceof Error ? e.message : e));
  }

  const views: ContactView[] = contacts.map((c) => {
    // Fan the flat "<slug>:<index>" store out into a per-contact, per-draft map
    // so the UI never has to build a key to read one.
    const decisions: Record<number, DecisionRecord> = {};
    for (const d of c.drafts) {
      const rec = decisionsFile.decisions[decisionKey(c.slug, d.index)];
      if (rec) decisions[d.index] = rec;
    }
    const undecided = c.drafts.filter((d) => !decisions[d.index]).map((d) => d.index);
    return { ...c, due: dueState(c, day), decisions, undecidedDrafts: undecided };
  });

  const alumni = parseAlumniPipeline(pipelineText);
  const unverified = parseAlumniUnverified(unverifiedText);
  const events = parseEvents(eventsText);

  const extroRun = parseRunState(extroText, day);
  const pirateRun = parseRunState(pirateText, day);

  // Parsed-vs-reported draft counts. extro's drafts live in the contact files,
  // so they are countable and the two numbers must agree. pirate's drafts live
  // in its run brief, NOT in alumni/*.md — there is nothing in the CRM to count,
  // so its parsed count is null and no mismatch is claimed. Reporting 0-vs-4
  // there would be a fabricated discrepancy.
  const extroParsed = contacts.reduce((n, c) => n + c.drafts.length, 0);
  const extroReported = extroRun.lastRun ? extroRun.lastRun.drafted : extroRun.reportedDraftCount;

  const verifiedAlumni = alumni.filter((a) => a.verified).length;

  const dueNow = views
    .filter((c) => c.due.due)
    .sort((a, b) => (b.due.overdueDays || 0) - (a.due.overdueDays || 0));

  const awaiting: { contact: ContactView; draftIndex: number }[] = [];
  for (const c of views) {
    for (const idx of c.undecidedDrafts) awaiting.push({ contact: c, draftIndex: idx });
  }

  const lanes: LaneView[] = LANES.map((lane) => ({
    lane,
    cadence: cadenceFor(lane),
    contacts: views.filter((c) => c.lane === lane),
  }));
  // Any lane value the files carry that the README doesn't define — surfaced
  // rather than dropped, so a typo'd lane can't make a contact disappear.
  const known = new Set<string>(LANES);
  const orphans = views.filter((c) => !known.has(c.lane));
  if (orphans.length) {
    lanes.push({ lane: "unassigned", cadence: cadenceFor(""), contacts: orphans });
  }

  return {
    today: day,
    contacts: views,
    lanes,
    dueNow,
    awaiting,
    alumni,
    unverified,
    events,
    runs: {
      extro: {
        ...extroRun,
        parsedDrafts: extroParsed,
        mismatch: extroReported !== null && extroReported !== extroParsed,
      },
      pirate: { ...pirateRun, parsedDrafts: null, mismatch: false },
    },
    gate: goalGate(contacts.length, verifiedAlumni, extroRun.draftsToday + pirateRun.draftsToday),
    decisionsUpdated: decisionsFile.updated,
    errors,
  };
}

// ── write model ───────────────────────────────────────────────────────────

export type DecisionInput = DecisionValue | null;

export interface RecordResult {
  ok: boolean;
  status: number;
  error?: string;
  queued?: boolean;
  snapshot?: NetworkSnapshot;
}

/**
 * Record Kenneth's call on one draft, and — on `yes` only — queue that draft.
 *
 * The security-load-bearing property of this function: THE MESSAGE BODY IS
 * DERIVED FROM THE PARSED MARKDOWN, NEVER FROM THE REQUEST. The caller supplies
 * a slug, a draft index and a verdict; it cannot supply text. Because
 * `draft-queue.jsonl` is consumed by a flow that drafts into Kenneth's Gmail, a
 * client-supplied body would make this endpoint an injection path straight into
 * his outbound mail. It isn't one — the only content that can reach the queue is
 * content extro already wrote to disk.
 *
 * The approve gate is enforced here, server-side, not merely hidden in the UI:
 * a contact with an unresolved gate field (identity unconfirmed) or a
 * `blocked_by` hard rule is refused outright, for every verdict. Fail closed.
 */
export async function recordDecision(
  slug: string,
  draftIndex: number,
  decision: DecisionInput,
  note: string,
): Promise<RecordResult> {
  if (!isSafeSlug(slug)) {
    return { ok: false, status: 400, error: "invalid slug" };
  }
  if (decision !== null && decision !== "yes" && decision !== "no" && decision !== "hold") {
    return { ok: false, status: 400, error: "decision must be yes | no | hold | null" };
  }
  if (!Number.isInteger(draftIndex) || draftIndex < 0 || draftIndex > 99) {
    return { ok: false, status: 400, error: "invalid draft index" };
  }

  const snapshot = await readNetwork();
  // Never write on top of a store we could not read — that is how a corrupt
  // file becomes a wiped file.
  if (snapshot.errors.length) {
    return { ok: false, status: 409, error: snapshot.errors[0] };
  }

  const contact = snapshot.contacts.find((c) => c.slug === slug);
  if (!contact) {
    return { ok: false, status: 404, error: `no contact "${slug}" in areas/network/contacts/` };
  }
  if (!contact.canApprove) {
    const reason = contact.blockedBy
      ? `hard-blocked by ${contact.blockedBy} — the file's own rule bars this touch`
      : `unresolved gate field(s): ${contact.gateMissing.join(", ")} — identity unconfirmed`;
    return { ok: false, status: 403, error: `${slug} is not approvable: ${reason}` };
  }
  const draft = contact.drafts.find((d) => d.index === draftIndex);
  if (!draft) {
    return { ok: false, status: 404, error: `no draft ${draftIndex} for ${slug}` };
  }

  // Per-draft key: writing a verdict for draft 1 leaves draft 0's record alone.
  const key = decisionKey(slug, draftIndex);
  const file = await readDecisions();
  if (decision === null) {
    delete file.decisions[key];
  } else {
    const prior = file.decisions[key];
    file.decisions[key] = {
      decision,
      decided_at: today(),
      note: String(note || "").slice(0, 2000),
      // KPI stamps are carried forward, never invented here. sent/replied/
      // call_booked are the only three that exist — no open-tracking.
      kpi: prior?.kpi ?? { sent_at: null, replied_at: null, call_booked_at: null },
    };
  }
  file.updated = localIso();
  await writeDecisions(file);

  let queued = false;
  if (decision === "yes") {
    await appendDraftQueue({
      ts: localIso(),
      slug,
      channel: draft.channel,
      subject: draft.subject,
      body: draft.body,
      source: "ui",
    });
    queued = true;
  }

  return { ok: true, status: 200, queued, snapshot: await readNetwork() };
}
