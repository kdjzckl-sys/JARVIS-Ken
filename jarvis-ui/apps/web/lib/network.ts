import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { emptyCareer, readCareer, type CareerView } from "./career";
import type { ContactHaystack } from "./career-parse.mjs";
import {
  LANES,
  cadenceFor,
  decisionKey,
  dueState,
  goalGate,
  isSafeSlug,
  parseDecisionKey,
  parseAlumniDrafts,
  parseAlumniPipeline,
  parseAlumniUnverified,
  parseContact,
  parseEvents,
  parseFrontmatter,
  parseRunState,
  researchRefusal,
  slugFromFilename,
  unresolvedGateFields,
  type AlumniRow,
  type Contact,
  type DecisionValue,
  type DueState,
  type EventRoster,
  type GoalGate,
  type RunState,
  type UnverifiedRow,
} from "./network-parse.mjs";
import {
  CRM_IDS,
  classifyContact,
  isCrmId,
  parseOverrides,
  resolveCrm,
  type CrmAssignment,
  type CrmClassification,
  type CrmId,
  type CrmOverridesFile,
  type CrmSource,
} from "./network-crm.mjs";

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
  // hunter's files are read through lib/career.ts, which owns their paths. They
  // are named nowhere in this module on purpose: this file's whole doctrine is
  // "one writer per file", and career/ has no writer at all.
  decisions: "areas/network/decisions.json",
  draftQueue: "areas/network/draft-queue.jsonl",
  // Which of the four CRMs Kenneth has put a contact in, when the classifier's
  // answer is wrong or empty. UI is the only writer — see lib/network-crm.mjs.
  crmOverrides: "areas/network/crm-overrides.json",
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

// ── crm-overrides.json ────────────────────────────────────────────────────

/**
 * Read the CRM override sidecar. Same doctrine as `readDecisions`: ABSENT is an
 * empty store, PRESENT-BUT-UNUSABLE THROWS (bad syntax, wrong shape, or any
 * record that fails validation — see `parseOverrides`). A torn read is retried;
 * a shape error is deterministic and is not.
 */
export async function readCrmOverrides(): Promise<CrmOverridesFile> {
  const p = abs(REL.crmOverrides);
  let lastErr: unknown;
  for (let attempt = 0; attempt < 4; attempt++) {
    let text: string;
    try {
      text = await fs.readFile(p, "utf8");
    } catch {
      return { updated: "", overrides: {} };
    }
    if (text.length > 0) {
      try {
        return parseOverrides(text);
      } catch (e) {
        lastErr = e;
        if (!(e instanceof SyntaxError)) break;
      }
    }
    await new Promise((r) => setTimeout(r, 25 * (attempt + 1)));
  }
  throw new Error(
    `readCrmOverrides: ${p} is present but unusable — refusing to reset it to {}. ` +
      `${lastErr instanceof Error ? lastErr.message : String(lastErr)}`,
  );
}

async function writeCrmOverrides(file: CrmOverridesFile): Promise<void> {
  const target = abs(REL.crmOverrides);
  await fs.mkdir(path.dirname(target), { recursive: true });
  const tmp = `${target}.tmp-${process.pid}-${writeSeq++}`;
  await fs.writeFile(tmp, JSON.stringify(file, null, 2) + "\n", "utf8");
  try {
    await renameWithRetry(tmp, target);
  } catch (e) {
    await fs.unlink(tmp).catch(() => {});
    throw e;
  }
}

/** The fund lane is the Hall Street Fund ask — S&T by definition, not by rule. */
const FUND_CRM: CrmAssignment = {
  primary: "st",
  secondary: [],
  source: "lane",
  reason: "Hall Street Fund invitee (pirate, alumni/pipeline.md) — always S&T",
  classifier: "st",
  classifierReason: "Hall Street Fund invitee",
};

// ── read model ────────────────────────────────────────────────────────────

export interface ContactView extends Contact {
  /**
   * Which of the four CRMs this contact sits in. `primary: null` = unclassified,
   * shown in the Unclassified view for Kenneth to assign. Derived on every read
   * from the file's own fields plus `crm-overrides.json`; never written to the
   * contact file.
   */
  crm: CrmAssignment;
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

/**
 * Build the fund lane's decision targets from `alumni/pipeline.md`.
 *
 * WHY THESE ARE `ContactView`s. The gate, the worklist and the approval card all
 * operate on a person who has drafts awaiting a verdict, and that is exactly
 * what a fund invitee is. Giving the fund lane its own parallel shape would mean
 * a second copy of the gate logic and the board rendering two contracts — which
 * is the very split that let pirate's drafts go unenforced in the first place.
 * So one shape, and every field maps to something the file actually says or is
 * honestly empty. Nothing here is invented:
 *
 *   lane      "fund"  — the discriminator; these never appear in the extro roster
 *   role/firm the pipeline row's seat and firm
 *   whyThem   the row's SHU tie, which is why this person is in the lane
 *   nextTouch ""      — the fund lane's next steps are CONDITIONS, not dates
 *                       (see FundView), so it carries no touch date and can
 *                       never come "due" on elapsed time
 */
function buildFundTargets(pipelineText: string, rows: AlumniRow[]): ContactView[] {
  const drafts = parseAlumniDrafts(pipelineText, rows);

  // Group by invitee so one person's first touch and follow-up sit on one
  // target with per-draft verdicts, exactly as a contact's two drafts do.
  const groups = new Map<string, { row: AlumniRow | null; drafts: typeof drafts }>();
  let unmatched = 0;
  for (const d of drafts) {
    // A draft with no row is its own target: two unidentified drafts are not
    // evidence they are for the same person, and merging them would invent one.
    const key = d.row ? `row:${d.row.name}` : `unmatched:${unmatched++}`;
    const g = groups.get(key);
    if (g) g.drafts.push(d);
    else groups.set(key, { row: d.row, drafts: [d] });
  }

  const out: ContactView[] = [];
  for (const { row, drafts: list } of groups.values()) {
    const base = row ? slugifyName(row.name) : "";
    const slug = `fund-${base || `unidentified-${out.length}`}`;

    const gate = {
      fullName: row?.name ?? "",
      firm: row?.firm ?? "",
      seat: row?.seat ?? "",
      whyThem: row?.shuTie ?? "",
      sourceUrl: row?.source ?? "",
    };
    const gateMissing = unresolvedGateFields(gate);
    // A draft that could not be joined to a row has no confirmed recipient at
    // all. That is a harder failure than an incomplete row, and it blocks every
    // verdict rather than merely the queue.
    const blockedBy = row
      ? ""
      : "no matching row in the ## Pipeline table — recipient unconfirmed";

    // Per-target draft indices, so a verdict on the follow-up cannot overwrite
    // the verdict on the first touch. Same file-order caveat as contacts: if
    // pirate inserts a draft above an existing one, stored indices shift.
    const indexed = list.map((d, i) => ({ ...d, index: i }));

    out.push({
      slug,
      name: row?.name ?? "unidentified invitee",
      lane: "fund",
      role: row?.seat ?? "",
      firm: row?.firm ?? "",
      howMet: "",
      status: row?.status ?? "",
      sourced: "",
      firstTouch: "",
      plannedFirstTouch: "",
      lastTouch: row?.lastTouch ?? "",
      nextTouch: "",
      priority: "",
      pirateOverlap: false,
      blockedBy,
      sourceUrls: row?.source ? [row.source] : [],
      gate,
      gateMissing,
      gateComplete: gateMissing.length === 0,
      canApprove: gateMissing.length === 0 && !blockedBy,
      drafts: indexed,
      touchpoints: [],
      cadence: cadenceFor("fund"),
      prose: {
        whyMatters: "",
        cadence: "",
        followUp: "",
        notes: row?.nextTouch ? `Pipeline next step: ${row.nextTouch}` : "",
        staging: "",
        overlap: "",
        hardRule: "",
      },
      due: {
        target: "",
        daysToTarget: null,
        ageDays: null,
        ceiling: null,
        untouched: !row?.lastTouch,
        scheduled: false,
        quiet: false,
        overdueDays: 0,
        due: false,
      },
      decisions: {},
      undecidedDrafts: [],
      crm: FUND_CRM,
    } as ContactView);
  }
  return out;
}

/** A pipeline name as a slug the write path will accept. */
function slugifyName(name: string): string {
  return String(name)
    .toLowerCase()
    .replace(/['’]\d{2}\b/g, " ")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 70);
}

export interface NetworkSnapshot {
  today: string;
  contacts: ContactView[];
  /**
   * The fund lane's decision targets, parsed from `alumni/pipeline.md`. Kept
   * separate from `contacts` so the extro roster and its counts stay contacts —
   * but they share `awaiting` and the same gate.
   */
  fundTargets: ContactView[];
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
  /**
   * hunter's career board, read from `areas/career/`.
   *
   * WHY IT RIDES ON THE NETWORK SNAPSHOT. hunter is not a networking agent, but
   * its most valuable output for this surface is a relationship fact: for five
   * consecutive passes it has grepped all 85 contact files against every
   * employer it sourced and written the answer — almost always "**None in
   * CRM**" — into a role file nobody opens. Those are Kenneth's most qualified
   * networking targets, each with a fit score and a deadline already attached,
   * and they were invisible to the board that exists to decide who he contacts.
   *
   * It is also where hunter's BARS live: contacts it deliberately refused to
   * spend (`aaron-price` blocked_by, `joseph-sellitto` hard-gated,
   * `david-silber` employer-class-only). Those warnings were written so a future
   * pass would not burn the relationship, and the extro roster is exactly where
   * that warning has to appear to do its job.
   */
  career: CareerView;
  /**
   * The multi-CRM roll-up. Counts are over CONTACT FILES only (fund invitees are
   * always S&T and are counted separately by the fund desk).
   *
   * `errors` is deliberately NOT the snapshot's `errors`: a corrupt override file
   * must refuse override writes, but it has nothing to do with decisions.json and
   * must not freeze verdicts. While it stands, assignments fall back to the
   * classifier and the board says so.
   */
  crm: {
    counts: Record<CrmId | "unclassified", number>;
    sources: Record<CrmSource, number>;
    overridesUpdated: string;
    overrideCount: number;
    /** Override keys naming no contact file (renamed or removed). Kept, never pruned. */
    orphanOverrides: string[];
    errors: string[];
  };
  /** Hard errors (e.g. a corrupt decisions.json). Surfaced, never swallowed. */
  errors: string[];
}

/**
 * Read every contact file once, returning both the parsed contact and its RAW
 * TEXT.
 *
 * The raw text is not waste. hunter answers "do I already know anyone at this
 * employer?" by grepping these files whole, and the career board on this same
 * page answers it too — from this array, so the two cannot drift. Re-reading 85
 * files in a second pass every 20-second poll to get the same bytes would be the
 * only alternative.
 */
async function readContacts(): Promise<{
  contacts: Contact[];
  haystacks: ContactHaystack[];
  classes: Map<string, CrmClassification>;
}> {
  const dir = abs(REL.contactsDir);
  const classes = new Map<string, CrmClassification>();
  let names: string[];
  try {
    names = await fs.readdir(dir);
  } catch {
    return { contacts: [], haystacks: [], classes };
  }
  const contacts: Contact[] = [];
  const haystacks: ContactHaystack[] = [];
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
    const parsed = parseContact(slug, text);
    contacts.push(parsed);
    haystacks.push({ slug, name: parsed.name, text });
    // The classifier reads the raw frontmatter (for `crm:`, `crm_secondary:`,
    // `campaign:`) — fields the parsed Contact does not carry.
    const { data } = parseFrontmatter(text);
    classes.set(
      slug,
      classifyContact({ lane: String(data.network ?? ""), role: parsed.role, firm: parsed.firm, data }),
    );
  }
  return { contacts, haystacks, classes };
}

/**
 * Build the whole `/network` read model from the markdown, overlaying only the
 * decisions this UI owns. Never fabricates: an absent file reads as absent and
 * an empty roster renders as empty.
 */
/**
 * Which of a contact's drafts still need Kenneth's verdict.
 *
 * A RETIRED draft is not one of them. These files keep superseded variants in
 * place for the diff and mark them in the heading ("VARIANT A — RETIRED. DO NOT
 * SEND"); asking for a verdict on a message that must never go out is not work,
 * it is a row that can never be cleared. The worklist's whole promise is that it
 * can be worked to zero, so anything that cannot be actioned stays out of it.
 * The draft is still visible on the contact and still refused by the queue gate
 * — it just does not queue for a decision it does not need.
 */
function undecidedDraftIndexes(
  drafts: readonly { index: number; retired?: boolean }[],
  decisions: Record<number, DecisionRecord>,
): number[] {
  return drafts.filter((d) => !decisions[d.index] && !d.retired).map((d) => d.index);
}

export async function readNetwork(): Promise<NetworkSnapshot> {
  const day = today();
  const errors: string[] = [];

  const [roster, pipelineText, unverifiedText, eventsText, extroText, pirateText] =
    await Promise.all([
      readContacts(),
      readTextOrEmpty(REL.alumniPipeline),
      readTextOrEmpty(REL.alumniUnverified),
      readTextOrEmpty(REL.alumniEvents),
      readTextOrEmpty(REL.extroState),
      readTextOrEmpty(REL.pirateState),
    ]);
  const { contacts, haystacks, classes } = roster;

  // CRM overrides. Unreadable -> classifier-only assignments, a visible error in
  // `crm.errors`, and the override write path refuses. Never a silent {}.
  const crmErrors: string[] = [];
  let overridesFile: CrmOverridesFile = { updated: "", overrides: {} };
  try {
    overridesFile = await readCrmOverrides();
  } catch (e) {
    crmErrors.push(
      `${e instanceof Error ? e.message : String(e)} — showing the classifier's assignments; reassigning is disabled until the file is fixed.`,
    );
  }

  // hunter's board is read AFTER the contacts, because the coverage sweep needs
  // their text. A failure here degrades the career panes to empty and leaves the
  // CRM untouched — hunter's files are not load-bearing for extro or pirate, and
  // an unreadable role file must not blank the board Kenneth works from.
  //
  // Its errors land in `career.errors`, NOT in the snapshot's `errors`, and that
  // is a decision rather than an oversight: `recordDecision` refuses every write
  // while `snapshot.errors` is non-empty. That refusal exists to protect
  // decisions.json from being written over a store we could not read. A typo in
  // a role file has nothing to do with that store, and letting it freeze extro's
  // verdicts would give hunter a veto over a lane it does not own.
  let career = emptyCareer();
  try {
    career = await readCareer(day, haystacks);
  } catch (e) {
    career.errors.push(
      `career board unreadable: ${e instanceof Error ? e.message : String(e)}`,
    );
  }

  let decisionsFile = emptyDecisions();
  try {
    decisionsFile = await readDecisions();
  } catch (e) {
    // A corrupt store is a hard error the UI must show — it is NOT an empty set
    // of decisions, and treating it as one would let the next write erase it.
    errors.push(String(e instanceof Error ? e.message : e));
  }

  const alumni = parseAlumniPipeline(pipelineText);
  const fundTargetsRaw = buildFundTargets(pipelineText, alumni);

  /**
   * Fan the flat "<slug>:<index>" store out onto one target. Shared by both
   * lanes so a fund verdict and a contact verdict are stored, read and cleared
   * by identical code.
   */
  const overlay = (c: ContactView): ContactView => {
    const decisions: Record<number, DecisionRecord> = {};
    for (const d of c.drafts) {
      const rec = decisionsFile.decisions[decisionKey(c.slug, d.index)];
      if (rec) decisions[d.index] = rec;
    }
    return { ...c, decisions, undecidedDrafts: undecidedDraftIndexes(c.drafts, decisions) };
  };

  const views: ContactView[] = contacts.map((c) => {
    // Fan the flat "<slug>:<index>" store out into a per-contact, per-draft map
    // so the UI never has to build a key to read one.
    const decisions: Record<number, DecisionRecord> = {};
    for (const d of c.drafts) {
      const rec = decisionsFile.decisions[decisionKey(c.slug, d.index)];
      if (rec) decisions[d.index] = rec;
    }
    const cls = classes.get(c.slug) ?? classifyContact({ lane: c.lane, role: c.role, firm: c.firm });
    return {
      ...c,
      due: dueState(c, day),
      decisions,
      undecidedDrafts: undecidedDraftIndexes(c.drafts, decisions),
      crm: resolveCrm(cls, overridesFile.overrides[c.slug]),
    };
  });

  const crmCounts = Object.fromEntries(
    [...CRM_IDS, "unclassified"].map((k) => [k, 0]),
  ) as Record<CrmId | "unclassified", number>;
  const crmSources: Record<CrmSource, number> = { override: 0, field: 0, lane: 0, content: 0, none: 0 };
  for (const v of views) {
    crmCounts[v.crm.primary ?? "unclassified"]++;
    crmSources[v.crm.source]++;
  }
  const slugSet = new Set(views.map((v) => v.slug));
  const orphanOverrides = Object.keys(overridesFile.overrides).filter((s) => !slugSet.has(s));

  const fundTargets = fundTargetsRaw.map(overlay);

  /**
   * One slug namespace across both lanes, checked rather than assumed.
   *
   * `recordDecision` resolves an incoming slug against contacts and then fund
   * targets, and `decisions.json` keys on it. If a contact file were ever named
   * `fund-joseph-a-belfatto.md`, one verdict would silently read as the other's.
   * The `fund-` prefix makes that require deliberate effort, and this makes it
   * impossible to miss: a collision is a hard error, which the write path
   * already refuses to run through.
   */
  const contactSlugs = new Set(views.map((c) => c.slug));
  const collisions = fundTargets.filter((f) => contactSlugs.has(f.slug)).map((f) => f.slug);
  if (collisions.length) {
    errors.push(
      `slug collision between a contact file and a fund invitee: ${collisions.join(", ")}. ` +
        `Rename the contact file — decisions.json cannot tell the two apart.`,
    );
  }

  const unverifiedRows = parseAlumniUnverified(unverifiedText);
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

  // BOTH LANES. A fund invitation waiting on a verdict is work in exactly the
  // sense a contact draft is, and the board only tells one story about the
  // contract if both arrive through the same list.
  const awaiting: { contact: ContactView; draftIndex: number }[] = [];
  for (const c of [...views, ...fundTargets]) {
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
    fundTargets,
    lanes,
    dueNow,
    awaiting,
    alumni,
    unverified: unverifiedRows,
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
    career,
    crm: {
      counts: crmCounts,
      sources: crmSources,
      overridesUpdated: overridesFile.updated,
      overrideCount: Object.keys(overridesFile.overrides).length,
      orphanOverrides,
      errors: crmErrors,
    },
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
 *
 * The RESEARCH gate sits alongside it and blocks `yes` only: a draft with no
 * sourced evidence, with only generic evidence, or carrying a template opener
 * cannot be queued at all. See the comment at the check itself.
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

  // BOTH LANES resolve here. A fund invitee from `alumni/pipeline.md` is a
  // decision target on exactly the same terms as a contact file — same identity
  // gate, same research gate, same queue refusal. Before 2026-08-10 this looked
  // up `snapshot.contacts` alone, so pirate's drafts had no `quality` object and
  // this function enforced nothing on them: the fail-closed guarantee covered
  // one desk while the board presented both as governed by one contract.
  const contact =
    snapshot.contacts.find((c) => c.slug === slug) ??
    snapshot.fundTargets.find((c) => c.slug === slug);
  if (!contact) {
    return {
      ok: false,
      status: 404,
      error: `no contact "${slug}" in areas/network/contacts/ and no fund invitee by that slug in areas/network/alumni/pipeline.md`,
    };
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

  /**
   * THE RESEARCH GATE. Enforced here, server-side, for the same reason the
   * approve gate is: the client is not the control.
   *
   * A draft may only be QUEUED when it carries real, sourced research evidence
   * and its body is free of template openers (`assessDraftQuality` in
   * network-parse.mjs). Kenneth's complaint was that the messages read generic;
   * the structural answer is that a generic message cannot physically reach the
   * outbound queue, not that the board renders it in a different colour.
   *
   * Deliberately scoped to `yes` only. `no`, `hold` and `null` stay open,
   * because "send this back to extro" IS a decision Kenneth has to be able to
   * record — blocking every verdict would leave an unresearched draft sitting in
   * the awaiting list forever with no way to clear it. The refusal names the
   * reasons verbatim so the board and the API tell the same story.
   */
  const refusal = decision === "yes" ? researchRefusal(draft) : null;
  if (refusal) {
    return {
      ok: false,
      status: 422,
      error: `${slug} draft ${draftIndex} is ${refusal.headline}. ${refusal.reasons.join("; ")}`,
    };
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

/**
 * Put a contact in a CRM (or take an override back off it).
 *
 * Writes ONLY `crm-overrides.json`. The contact file is extro's and is never
 * touched — extro will write `crm:` into it on its next touch of that contact,
 * and the override keeps winning until Kenneth clears it.
 *
 *   crm: CrmId           -> assign as primary
 *   crm: "unclassified"  -> hold unclassified on purpose (stored as `crm: null`)
 *   clear: true          -> delete the override; the classifier answers again
 *
 * No message, no queue, no send. Fund invitees are not reassignable: they are
 * the Hall Street Fund ask and are S&T by definition.
 */
export async function setCrmOverride(input: {
  slug: string;
  crm?: unknown;
  secondary?: unknown;
  clear?: unknown;
  note?: unknown;
}): Promise<RecordResult> {
  const slug = String(input.slug ?? "");
  if (!isSafeSlug(slug)) return { ok: false, status: 400, error: "invalid slug" };

  const clear = input.clear === true;
  const crmRaw = input.crm;
  if (!clear && !(isCrmId(crmRaw) || crmRaw === "unclassified")) {
    return {
      ok: false,
      status: 400,
      error: `crm must be one of ${CRM_IDS.join(" | ")} | unclassified, or clear: true`,
    };
  }
  let secondary: CrmId[] | undefined;
  if (input.secondary !== undefined) {
    if (!Array.isArray(input.secondary) || !input.secondary.every(isCrmId)) {
      return { ok: false, status: 400, error: `secondary must be an array of ${CRM_IDS.join(" | ")}` };
    }
    secondary = [...new Set(input.secondary as CrmId[])];
  }

  const snapshot = await readNetwork();
  // Never write over a store we could not read.
  if (snapshot.crm.errors.length) {
    return { ok: false, status: 409, error: snapshot.crm.errors[0] };
  }
  if (!snapshot.contacts.some((c) => c.slug === slug)) {
    return {
      ok: false,
      status: 404,
      error: `no contact "${slug}" in areas/network/contacts/ (fund invitees are S&T by definition and are not reassignable)`,
    };
  }

  const file = await readCrmOverrides();
  if (clear) {
    delete file.overrides[slug];
  } else {
    const crm = crmRaw === "unclassified" ? null : (crmRaw as CrmId);
    const prior = file.overrides[slug];
    const sec = (secondary ?? prior?.secondary)?.filter((s) => s !== crm);
    file.overrides[slug] = {
      crm,
      ...(sec && sec.length ? { secondary: sec } : {}),
      set_at: today(),
      note: String(input.note ?? prior?.note ?? "").slice(0, 500),
    };
  }
  file.updated = localIso();
  await writeCrmOverrides(file);
  return { ok: true, status: 200, snapshot: await readNetwork() };
}
