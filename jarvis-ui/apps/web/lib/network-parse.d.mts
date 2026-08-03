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
  /** Gone-quiet threshold in days. */
  maxDays: number;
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

export interface Draft {
  /** Ordinal within the file — this is `draft_index` in decisions.json. */
  index: number;
  /** The `## Draft …` heading text. */
  label: string;
  channel: DraftChannel;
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
  ceiling: number;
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
