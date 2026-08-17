/** ROLE-SPEC's six lanes plus its catch-all. */
export type RoleLane =
  | "ai"
  | "pe-vc"
  | "s-and-t"
  | "sales"
  | "corp-dev"
  | "founder-edge"
  | "fit-other";

export const ROLE_LANES: readonly RoleLane[];
export const LIVE_STATUSES: readonly string[];
export const PACKET_BAR: number;
export const BAR_PATTERNS: readonly RegExp[];
export const PATH_PATTERNS: readonly RegExp[];

/** A contact hunter named in a role's `## Referral path` section. */
export interface ReferralContact {
  slug: string;
  /**
   * True unless the prose affirmatively establishes a way in. FAILS CLOSED — a
   * name in a referral section is context until proven to be a door. A barred
   * contact is a WARNING hunter wrote so a future pass would not burn them; the
   * board must never render one as an opportunity.
   */
  barred: boolean;
  /** The referral prose the mention sits in, flattened, capped at 400 chars. */
  note: string;
}

export interface Role {
  slug: string;
  employer: string;
  role: string;
  lane: string;
  status: string;
  term: string;
  classYears: string;
  eligible: string;
  location: string;
  opens: string;
  closes: string;
  /** `closes` only when it is a real YYYY-MM-DD; "" for rolling or unstated. */
  closesDate: string;
  rolling: boolean;
  dateConfidence: string;
  score: number | null;
  scoreNote: string;
  applyUrl: string;
  sourceUrls: string[];
  leadUrls: string[];
  crmLink: string;
  packet: string;
  sourced: string;
  applied: string;
  revisit: string;
  referralText: string;
  referralContacts: ReferralContact[];
  /** hunter wrote "None in CRM" verbatim. Quoted, not inferred. */
  referralNone: boolean;
  /** Computed against today, never read from prose. Null when rolling/unstated. */
  daysToClose: number | null;
  /** `open` or `unverified` — a role Kenneth could still act on. */
  live: boolean;
  /** ROLE-SPEC five-field gate holes, re-checked on read. */
  gateMissing: string[];
  gateComplete: boolean;
}

export interface HunterRun {
  lastRun: {
    date: string;
    time: string;
    sourced: number;
    packets: number;
    /** Null only if a run line omits it. 0 on every pass to date — that IS the finding. */
    submitted: number | null;
    slug: string;
  } | null;
  lastEntryDate: string;
  packetsToday: number;
  reportedPacketCount: number | null;
  ranToday: boolean;
}

export interface QueueItem {
  n: number;
  employer: string;
  role: string;
  clock: string;
  closesDate: string;
  daysToClose: number | null;
  heading: string;
}

export interface ApplyQueue {
  owner: string;
  updated: string;
  cap: number;
  items: QueueItem[];
  reportedLiveItems: number | null;
  /** Frontmatter's `live_items` disagrees with the parsed heading count. */
  mismatch: boolean;
  overCap: boolean;
}

/** A contact file that mentions an employer, by substring. A hint, not a path. */
export interface ContactMention {
  slug: string;
  name: string;
}

export interface CoverageGap {
  slug: string;
  employer: string;
  role: string;
  lane: string;
  score: number | null;
  status: string;
  closes: string;
  daysToClose: number | null;
  rolling: boolean;
  mentions: ContactMention[];
  barred: ReferralContact[];
}

/** One role hunter named a contact on, from the contact's side. */
export interface ReferralHit {
  /** The ROLE's slug, not the contact's. */
  slug: string;
  employer: string;
  role: string;
  score: number | null;
  status: string;
  barred: boolean;
  note: string;
}

/** Raw contact text, the same input hunter greps. */
export interface ContactHaystack {
  slug: string;
  name: string;
  text: string;
}

export function isBarred(text: string): boolean;
export function hasPathSignal(text: string): boolean;
/** The section's own topic sentence saying no path exists ("None in CRM"). */
export function declaresNoPath(sectionText: string): boolean;
/** Fail-closed: barred unless the prose affirmatively describes a way in. */
export function barredVerdict(chunk: string, sectionDeclaresNone: boolean): boolean;
export function parseReferralContacts(sectionText: string): ReferralContact[];
export function parseRole(slug: string, text: string, today: string): Role;
export function parseHunterRun(text: string, today: string): HunterRun;
export function parseApplyQueue(text: string, today: string): ApplyQueue;
export function employerKeys(employer: string): string[];
export function contactsMentioning(
  employer: string,
  haystacks: ContactHaystack[],
): ContactMention[];
export function coverageGaps(
  roles: Role[],
  haystacks: ContactHaystack[],
  today: string,
): CoverageGap[];
export function referralIndex(roles: Role[]): Record<string, ReferralHit[]>;
export function boardSplit(roles: Role[]): Record<string, number>;
