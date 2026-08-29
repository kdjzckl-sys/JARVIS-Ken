/** The four networks the CRM README defines. */
export type Lane = "s-and-t" | "auctus" | "alt-ego" | "college";

/** How a draft is delivered. `unspecified` when the file doesn't say — never guessed. */
export type DraftChannel = "linkedin" | "email" | "x" | "dm" | "unspecified";

/** Kenneth's call on a draft. `null` clears a prior decision. */
export type DecisionValue = "yes" | "no" | "hold";

export interface CadenceRule {
  /** Human-readable ceiling, e.g. "4-8 weeks, never faster". */
  label: string;
  /** The lane's game, from the README table. */
  game: string;
  minDays: number;
  /**
   * Gone-quiet threshold in days, or **null** when the lane has no elapsed-time
   * cadence at all (`work`, `personal`, `fund`). Nullable in the parser since
   * 2026-07-30; this declaration said `number` until 2026-08-10, so every
   * `ceiling === null` branch in the UI was type-checked against a type that
   * claimed it could not happen.
   */
  maxDays: number | null;
}

export const LANES: readonly Lane[];
export const CADENCE: Record<Lane, CadenceRule>;
export function cadenceFor(lane: string): CadenceRule;

export function stripInlineMd(s: string): string;
/** Remove bidi overrides, isolates, zero-width chars and stray BOMs (Trojan Source). */
export function stripUnicodeControls(s: string): string;
export function daysBetween(from: string, to: string): number | null;
export function parseTables(text: string): { header: string[]; rows: string[][] }[];
export function parseFrontmatter(text: string): { data: Record<string, unknown>; body: string };
export function parseSections(body: string): { heading: string; title: string; lines: string[] }[];

/** The evidence vocabulary. `role`/`firm` are generic; the rest required research. */
export type EvidenceKind =
  | "role"
  | "firm"
  | "move"
  | "work"
  | "event"
  | "tie"
  | "interest"
  | "unspecified";

export const EVIDENCE_KINDS: readonly Exclude<EvidenceKind, "unspecified">[];
export const GENERIC_EVIDENCE_KINDS: readonly EvidenceKind[];
export const SPECIFIC_EVIDENCE_KINDS: readonly EvidenceKind[];
/** The fund lane demotes `tie` — every invitee is an alum by definition. */
export const ALUMNI_SPECIFIC_EVIDENCE_KINDS: readonly EvidenceKind[];
export function specificKindsFor(lane?: string): readonly EvidenceKind[];
export const MIN_EVIDENCE_ITEMS: number;
export const SLOP_OPENER_CHARS: number;
/** How far a blockquote may sit from a draft's stated character count and still be read as that message. */
export const STATED_COUNT_TOLERANCE: number;
/** Matches a `## Draft` heading that retires its own variant. Draft scope, never contact scope. */
export const RETIREMENT_MARKER: RegExp;

/** One `- kind — fact — source (retrieved date)` bullet, valid or not. */
export interface EvidenceItem {
  kind: EvidenceKind;
  /** The researched fact, inline markdown flattened. */
  fact: string;
  /** A URL, or `touchpoint:YYYY-MM-DD`. Anything else fails validation. */
  source: string;
  retrieved: string;
  valid: boolean;
  /** Why this item did not validate. Empty when it did. */
  problems: string[];
}

/** A template tell found in a draft body. */
export interface SlopPattern {
  id: string;
  label: string;
  re: RegExp;
  /** Checked against the first SLOP_OPENER_CHARS only. */
  openerOnly?: boolean;
}

/** The editable slop list — one exported constant, by design. */
export const SLOP_PATTERNS: readonly SlopPattern[];

export interface SlopHit {
  id: string;
  label: string;
  /** The matched text, so the board can show what tripped it. */
  excerpt: string;
}

/**
 * Whether a draft may be queued. `ok:false` blocks the queue server-side in
 * `recordDecision` — this is not advisory styling.
 */
export interface DraftQuality {
  evidence: EvidenceItem[];
  validCount: number;
  kinds: EvidenceKind[];
  specificKinds: EvidenceKind[];
  evidenceOk: boolean;
  slop: SlopHit[];
  /** The body references something specific to this person (not just their name). */
  grounded: boolean;
  groundedBy: string[];
  ok: boolean;
  /** Human-readable refusal reasons — the same strings the API returns. */
  reasons: string[];
}

/** Why a draft may not be queued, or null when it may. */
export interface ResearchRefusal {
  code: "unresearched" | "unassessed";
  /** An instruction, not a status — e.g. "unresearched — send back to extro". */
  headline: string;
  reasons: string[];
}

/** The single queue gate, shared by the API and the board. */
export function researchRefusal(draft: { quality?: DraftQuality }): ResearchRefusal | null;

export function parseEvidence(lines: string[]): EvidenceItem[];
/** `lane: "fund"` applies the alumni evidence threshold. */
export interface Grounding {
  name?: string;
  firm?: string;
  seat?: string;
  role?: string;
  lane?: string;
}

export function assessDraftQuality(
  draft: {
    body?: string;
    evidence?: EvidenceItem[];
    bodyAmbiguous?: boolean;
    channel?: string;
    retired?: boolean;
    label?: string;
  },
  grounding?: Grounding,
): DraftQuality;

/** A `## Draft` in `alumni/pipeline.md`, joined to its `## Pipeline` row. */
export interface AlumniDraft extends Draft {
  /** null when the heading names nobody in the pipeline table — never guessed. */
  row: AlumniRow | null;
}

export function parseAlumniDrafts(text: string, rows?: AlumniRow[]): AlumniDraft[];
export function alumniNameKey(s: string): string;
/** Which of the five gate keys are unresolved. Shared by both lanes. */
export function unresolvedGateFields(gate: Partial<GateFields>): string[];

export interface Draft {
  /** Ordinal within the file — this is `draft_index` in decisions.json. */
  index: number;
  /** The `## Draft …` heading text. */
  label: string;
  channel: DraftChannel;
  /** The declaration named several channels and chose none — blocks the queue. */
  channelAmbiguous: boolean;
  /** The file's own `**Channel:**` prose, verbatim. */
  channelNote: string;
  subject: string;
  /** The message, unwrapped from the source's 78-column hard wrap. */
  body: string;
  /** Characters actually parsed — the authoritative count. */
  chars: number;
  /** Characters the file claims, or null. Disagreement is surfaced, not hidden. */
  statedChars: number | null;
  /** Channel limit the file names (e.g. 300 for a LinkedIn note), or null. */
  limit: number | null;
  sendDate: string;
  /**
   * The heading retires this variant ("VARIANT A — RETIRED. DO NOT SEND").
   * Blocks THIS draft from the queue and nothing else — a superseded sibling
   * never blocks the contact.
   */
  retired: boolean;
  /** The parsed `**Evidence:**` bullets, malformed ones included. */
  evidence: EvidenceItem[];
  /** The research gate. `quality.ok === false` means this draft cannot queue. */
  quality: DraftQuality;
}

export interface GateFields {
  fullName: string;
  firm: string;
  seat: string;
  whyThem: string;
  sourceUrl: string;
}

export interface Contact {
  slug: string;
  name: string;
  lane: string;
  role: string;
  firm: string;
  howMet: string;
  status: string;
  sourced: string;
  firstTouch: string;
  plannedFirstTouch: string;
  lastTouch: string;
  nextTouch: string;
  priority: string;
  pirateOverlap: boolean;
  /** Set when the file hard-blocks outreach behind another contact's thread. */
  blockedBy: string;
  sourceUrls: string[];
  gate: GateFields;
  /** Gate keys with no value — drives the CONFIRM-IDENTITY badge. */
  gateMissing: string[];
  gateComplete: boolean;
  /** False => no approve action exists, in the UI or the API. */
  canApprove: boolean;
  drafts: Draft[];
  touchpoints: { date: string; text: string }[];
  cadence: CadenceRule;
  prose: {
    whyMatters: string;
    cadence: string;
    followUp: string;
    notes: string;
    staging: string;
    overlap: string;
    hardRule: string;
  };
}

export interface DueState {
  target: string;
  daysToTarget: number | null;
  ageDays: number | null;
  /** null when the lane has no elapsed-time cadence — no meter, never quiet. */
  ceiling: number | null;
  untouched: boolean;
  scheduled: boolean;
  quiet: boolean;
  overdueDays: number;
  due: boolean;
}

export interface AlumniRow {
  name: string;
  firm: string;
  seat: string;
  shuTie: string;
  status: string;
  lastTouch: string;
  nextTouch: string;
  source: string;
  verified: boolean;
}

export interface UnverifiedRow {
  name: string;
  known: string;
  missing: string;
  source: string;
}

export interface EventRoster {
  events: { title: string; date: string }[];
  /** What the file says it needs to stop being empty. */
  needs: string[];
}

export interface RunState {
  lastRun: {
    date: string;
    time: string;
    sourced: number;
    drafted: number;
    slug: string;
  } | null;
  lastEntryDate: string;
  draftsToday: number;
  reportedDraftCount: number | null;
  markers: { date: string; count: number }[];
}

export interface GoalGate {
  people: number;
  contacts: number;
  alumni: number;
  minPeople: number;
  draftsToday: number;
  minDrafts: number;
  peopleOk: boolean;
  draftsOk: boolean;
  pass: boolean;
}

export function parseContact(slug: string, text: string): Contact;
export function parseDrafts(
  sections: { heading: string; title: string; lines: string[] }[],
  grounding?: Grounding,
): Draft[];
export function dueState(contact: Contact, today: string): DueState;
export function parseAlumniPipeline(text: string): AlumniRow[];
export function parseAlumniUnverified(text: string): UnverifiedRow[];
export function parseEvents(text: string): EventRoster;
export function parseRunState(text: string, today: string): RunState;
export function goalGate(
  contactCount: number,
  verifiedAlumniCount: number,
  draftsToday: number,
  minPeople?: number,
  minDrafts?: number,
): GoalGate;
export function slugFromFilename(filename: string): string | null;
export function isSafeSlug(slug: unknown): boolean;
/** The decisions.json key: `"<slug>:<draft_index>"`. */
export function decisionKey(slug: string, draftIndex: number): string;
/** Inverse of `decisionKey`; null for anything malformed. */
export function parseDecisionKey(key: unknown): { slug: string; draftIndex: number } | null;
